import unittest

from agent_trace_mcp_server.server import TOOLS, call


class DiscoveryExamples(unittest.TestCase):
    def test_trace_examples(self):
        results = {}
        for tool in TOOLS:
            props = tool['inputSchema']['properties']
            args = {key: prop['examples'][0] for key, prop in props.items()}
            results[tool['name']] = call(tool['name'], args)

        parsed = results['parse_otlp_trace']
        self.assertEqual(parsed['token_sum'], 128)
        self.assertEqual(len(parsed['roots'][0]['children']), 2)
        self.assertEqual(results['compute_span_waterfall'],
                         call('compute_span_waterfall', {'trace': parsed['spans']}))
        flags = results['detect_trace_anomalies']['anomalies']
        self.assertEqual({flag['type'] for flag in flags}, {'error', 'tail_latency_outlier'})
        checks = results['diff_agent_traces']['checks']
        self.assertEqual({key for key, ok in checks.items() if not ok},
                         {'latency_regression', 'new_errors'})
