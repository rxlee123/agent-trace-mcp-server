"""Discovery metadata and synthetic inputs for the stdio tools."""


def _example_trace(duration_ms, failed):
    trace_id = '4bf92f3577b34da6a3ce929d0e0e4736' if failed else '0123456789abcdef0123456789abcdef'
    root = '00f067aa0ba902b7'

    def span(span_id, name, start, end):
        return {
            'traceId': trace_id, 'spanId': span_id, 'name': name,
            'startTimeUnixNano': str(1735689600000000000 + start * 1000000),
            'endTimeUnixNano': str(1735689600000000000 + end * 1000000),
        }

    spans = [
        span(root, 'agent.run', 0, duration_ms),
        dict(span('00f067aa0ba902b8', 'chat', 5, 35), parentSpanId=root,
             attributes=[{'key': 'gen_ai.usage.input_tokens', 'value': {'intValue': '128'}}]),
        dict(span('00f067aa0ba902b9', 'search', 40, 60), parentSpanId=root,
             status={'code': 2 if failed else 1}),
    ]
    return {'resourceSpans': [{'scopeSpans': [{'spans': spans}]}]}


_RUN = _example_trace(160, True)
_FORMATS = 'Supply an OTLP JSON object, span array or JSONL span string.'


def _trace(description, example=_RUN):
    return {'type': ['object', 'array', 'string'], 'description': f'{description} {_FORMATS}',
            'examples': [example]}


def _limit(description, default, kind='number'):
    return {'type': kind, 'description': description, 'default': default, 'examples': [default]}


def _tool(name, description, properties, required=('trace',)):
    return {
        'name': name, 'description': description,
        'inputSchema': {
            'type': 'object', 'properties': properties, 'required': list(required),
            'additionalProperties': False,
        },
        'annotations': {'readOnlyHint': True, 'destructiveHint': False,
                        'idempotentHint': True, 'openWorldHint': False},
    }


TOOLS = [
    _tool('parse_otlp_trace',
          'Inspect one agent run to understand nesting and usage. Returns a roots tree, flat spans, '
          'span_count, error_spans, total_duration_ms, token_sum, cost_sum and critical_path IDs '
          'with critical_path_ms. Use compute_span_waterfall for per-span self time.',
          {'trace': _trace('One run with span IDs, parent links, timestamps and optional usage attributes.')}),
    _tool('detect_trace_anomalies',
          'Triage failures or slow spans in one run. Returns anomaly_count and anomalies for latency '
          'outliers, errors, cascades, orphans, duplicate calls and retry loops. Use parse_otlp_trace '
          'to inspect unusual token usage or diff_agent_traces for two-run CI gates.',
          {'trace': _trace('Run to scan for repeated names, missing parents, errors and slow spans.'),
           'tail_factor': _limit('Flag durations strictly above this multiple of the positive median '
                                 'duration. Lower values flag more spans (default 3.0).', 3.0)}),
    _tool('compute_span_waterfall',
          'Build a timeline for one run. Returns span_count and rows in tree order with siblings '
          'sorted by start time, depth, offset_ms, duration_ms, self_time_ms and error. For a path '
          'span’s share, divide duration_ms by critical_path_ms from parse_otlp_trace when positive.',
          {'trace': _trace('Run to time, including the spans array returned by parse_otlp_trace.')}),
    _tool('diff_agent_traces',
          'Gate a candidate run against a baseline in CI. Returns passed, per-gate checks, critical '
          'path times, span counts, percentage changes, new_errors and tool_repeats. Each gate fails '
          'only above its limit. Use detect_trace_anomalies for individual flags within one run.',
          {'baseline': _trace('Reference run used as the denominator for percentage changes.',
                              _example_trace(100, False)),
           'candidate': _trace('New run of the same workload to check against the reference.'),
           'max_latency_regression_pct': _limit('Maximum critical-path increase over baseline in percent '
                                                '(20 means 20%).', 20),
           'max_span_growth_pct': _limit('Maximum span-count increase over baseline in percent '
                                         '(30 means 30%).', 30),
           'max_new_errors': _limit('Maximum additional error spans over baseline, as a count (0 allows none).',
                                    0, 'integer'),
           'max_tool_repeats': _limit('Maximum total candidate calls across names seen at least three '
                                      'times. Counts every occurrence, including the first.', 3, 'integer')},
          ('baseline', 'candidate')),
]
