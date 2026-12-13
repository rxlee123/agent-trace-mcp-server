import json, os, subprocess, sys, unittest
from agent_trace_mcp_server.tools import parse_otlp_trace, detect_trace_anomalies, compute_span_waterfall, diff_agent_traces

TRACE=[{"span_id":"a","name":"root","start_ms":0,"end_ms":100},{"span_id":"b","parent_span_id":"a","name":"tool","start_ms":10,"end_ms":40,"error":True},{"span_id":"c","parent_span_id":"a","name":"tool","start_ms":50,"end_ms":70}]
class ToolTests(unittest.TestCase):
 def test_parse_and_otlp(self):
  x=parse_otlp_trace(TRACE); self.assertEqual(x['span_count'],3); self.assertEqual(x['error_spans'],1); self.assertEqual(x['critical_path_ms'],130)
  otlp={'resourceSpans':[{'scopeSpans':[{'spans':[{'spanId':'x','name':'x','startTimeUnixNano':'1000000','endTimeUnixNano':'2000000'}]}]}]}
  self.assertEqual(parse_otlp_trace(otlp)['spans'][0]['duration_ms'],1)
 def test_jsonl(self): self.assertEqual(parse_otlp_trace('\n'.join(map(json.dumps,TRACE)))['span_count'],3)
 def test_anomalies(self):
  x=detect_trace_anomalies(TRACE+[dict(TRACE[1],span_id='d',parent_span_id='absent')]); kinds={a['type'] for a in x['anomalies']}; self.assertIn('orphaned_span',kinds); self.assertIn('duplicate_tool_invocation',kinds); self.assertIn('retry_loop',kinds)
 def test_waterfall(self):
  x=compute_span_waterfall(TRACE); self.assertEqual(x['rows'][0]['self_time_ms'],50); self.assertEqual(x['rows'][1]['depth'],1)
 def test_diff_fail(self):
  x=diff_agent_traces(TRACE,TRACE+[dict(TRACE[1],span_id='d')],max_span_growth_pct=10); self.assertFalse(x['passed'])
 def test_stdio_full(self):
  calls=[{'jsonrpc':'2.0','id':1,'method':'initialize'}, {'jsonrpc':'2.0','id':2,'method':'tools/list'}]
  args=[{'trace':TRACE},{'trace':TRACE},{'trace':TRACE},{'baseline':TRACE,'candidate':TRACE}]
  calls += [{'jsonrpc':'2.0','id':i+3,'method':'tools/call','params':{'name':n,'arguments':a}} for i,(n,a) in enumerate(zip(['parse_otlp_trace','detect_trace_anomalies','compute_span_waterfall','diff_agent_traces'],args))]
  calls.insert(0,'not-json')
  p=subprocess.run([sys.executable,'-m','agent_trace_mcp_server.server'],input='\n'.join(json.dumps(x) if isinstance(x,dict) else x for x in calls)+'\n',text=True,capture_output=True,env={**os.environ,'PYTHONPATH':'src'},cwd=os.path.dirname(os.path.dirname(__file__)))
  out=[json.loads(x) for x in p.stdout.splitlines()]; self.assertEqual(len(out),7); self.assertEqual(out[0]['error']['code'],-32700); self.assertIn('serverInfo',out[1]['result']); self.assertEqual(len(out[2]['result']['tools']),4)
  init = out[1]['result']
  self.assertIs(init['capabilities']['tools']['listChanged'], False)
  self.assertEqual(init['serverInfo']['version'], '1.0.3')
  for reply in out[3:]:
   result = reply['result']
   self.assertIs(result['isError'], False)
   self.assertIsInstance(result['structuredContent'], dict)
   self.assertEqual(result['structuredContent'], json.loads(result['content'][0]['text']))

if __name__=='__main__': unittest.main()
