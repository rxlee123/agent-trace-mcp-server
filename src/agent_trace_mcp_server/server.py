"""Dependency-free stdio MCP server."""
import json, sys
from . import __version__
from . import tools as impl

PROTOCOLS = ('2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05')

TOOL_NAMES = ["parse_otlp_trace", "detect_trace_anomalies", "compute_span_waterfall", "diff_agent_traces"]
TOOLS = [
    {"name":"parse_otlp_trace","description":"Parse OTLP JSON or JSONL spans into normalized trees, duration, errors, tokens, costs and critical path.","inputSchema":{"type":"object","properties":{"trace":{"description":"OTLP JSON object, span array, or JSONL string containing spans.","type":["object","array","string"]}},"required":["trace"],"additionalProperties":False},"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}},
    {"name":"detect_trace_anomalies","description":"Flag retry loops, orphans, tail-latency outliers, duplicate tool calls and error cascades.","inputSchema":{"type":"object","properties":{"trace":{"description":"OTLP JSON object, span array, or JSONL string containing spans.","type":["object","array","string"]},"tail_factor":{"description":"Duration-to-median ratio above which a span is an outlier.","type":"number","default":3.0}},"required":["trace"],"additionalProperties":False},"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}},
    {"name":"compute_span_waterfall","description":"Return span depth, offset, duration and self-time waterfall rows.","inputSchema":{"type":"object","properties":{"trace":{"description":"OTLP JSON object, span array, or JSONL string containing spans.","type":["object","array","string"]}},"required":["trace"],"additionalProperties":False},"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}},
    {"name":"diff_agent_traces","description":"Compare baseline and candidate trace runs with regression gates.","inputSchema":{"type":"object","properties":{"baseline":{"description":"Baseline trace input.","type":["object","array","string"]},"candidate":{"description":"Candidate trace input.","type":["object","array","string"]},"max_latency_regression_pct":{"description":"Maximum allowed critical-path increase percentage.","type":"number","default":20},"max_span_growth_pct":{"description":"Maximum allowed span-count increase percentage.","type":"number","default":30},"max_new_errors":{"description":"Maximum allowed increase in error spans.","type":"integer","default":0},"max_tool_repeats":{"description":"Maximum allowed retry-loop repetitions.","type":"integer","default":3}},"required":["baseline","candidate"],"additionalProperties":False},"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}},
]

def call(name,args):
    if name not in TOOL_NAMES: raise KeyError(name)
    return getattr(impl,name)(**args)

def handle(req):
    method=req.get("method"); ident=req.get("id")
    if method in ("notifications/initialized","notifications/cancelled") or ident is None: return None
    if method == 'initialize':
        requested = (req.get('params') or {}).get('protocolVersion')
        result = {
            'protocolVersion': requested if requested in PROTOCOLS else PROTOCOLS[0],
            'capabilities': {'tools': {'listChanged': False}},
            'serverInfo': {'name': 'agent-trace-mcp-server', 'version': __version__},
        }
    elif method == "ping": result={}
    elif method == "tools/list": result={"tools":TOOLS}
    elif method == "tools/call":
        p = req.get('params') or {}
        if p.get('name') not in TOOL_NAMES:
            return {'jsonrpc': '2.0', 'id': ident, 'error': {'code': -32602, 'message': 'Unknown tool'}}
        try:
            val = call(p['name'], p.get('arguments', {}))
            failed = False
        except Exception as exc:
            val = {'error': str(exc)}
            failed = True
        result = {
            'content': [{'type': 'text', 'text': json.dumps(val, sort_keys=True)}],
            'structuredContent': val,
            'isError': failed,
        }
    else: return {"jsonrpc":"2.0","id":ident,"error":{"code":-32601,"message":"Method not found"}}
    return {"jsonrpc":"2.0","id":ident,"result":result}

def main():
    for line in sys.stdin:
        try:
            req=json.loads(line)
            if not isinstance(req,dict): raise ValueError()
        except (json.JSONDecodeError,ValueError):
            print(json.dumps({"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Parse error"}}),flush=True); continue
        try: res=handle(req)
        except Exception: res={"jsonrpc":"2.0","id":req.get("id"),"error":{"code":-32603,"message":"Internal error"}}
        if res is not None: print(json.dumps(res,separators=(",",":")),flush=True)

if __name__ == "__main__": main()
