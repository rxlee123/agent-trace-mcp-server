"""Dependency-free stdio MCP server."""
import json, sys
from . import __version__
from . import tools as impl

TOOL_NAMES = ["parse_otlp_trace", "detect_trace_anomalies", "compute_span_waterfall", "diff_agent_traces"]
TOOLS = [{"name": n, "description": d, "inputSchema": {"type":"object", "properties": {"trace":{"description":"OTLP JSON object, span array, or JSONL string"}}, "required":["trace"] if n != "diff_agent_traces" else ["baseline","candidate"]}} for n,d in [
("parse_otlp_trace","Parse OTLP JSON or JSONL spans into normalized trees, duration, errors, tokens, costs and critical path."),
("detect_trace_anomalies","Flag retry loops, orphans, tail-latency outliers, duplicate tool calls and error cascades."),
("compute_span_waterfall","Return span depth, offset, duration and self-time waterfall rows."),
("diff_agent_traces","Compare baseline and candidate trace runs with regression gates.")]]

def call(name,args):
    if name not in TOOL_NAMES: raise KeyError(name)
    return getattr(impl,name)(**args)

def handle(req):
    method=req.get("method"); ident=req.get("id")
    if method in ("notifications/initialized","notifications/cancelled") or ident is None: return None
    if method == "initialize": result={"protocolVersion":"2025-06-18","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"agent-trace-mcp-server","version":__version__}}
    elif method == "ping": result={}
    elif method == "tools/list": result={"tools":TOOLS}
    elif method == "tools/call":
        p=req.get("params",{})
        try:
            val=call(p.get("name",""),p.get("arguments",{}))
            result={"content":[{"type":"text","text":json.dumps(val,sort_keys=True)}],"structuredContent":val,"isError":False}
        except (KeyError,TypeError,ValueError) as e: result={"content":[{"type":"text","text":str(e)}],"isError":True}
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
