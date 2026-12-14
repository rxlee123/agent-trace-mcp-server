# Agent Trace MCP Server
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
<img src="assets/logo-400.png" alt="Agent Trace MCP Server logo" width="96" height="96">
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
**Official MCP Registry:** `io.github.rxlee123/agent-trace-mcp-server`
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
MIT-licensed, zero-dependency Python 3.10+ stdio MCP server for offline OTLP/agent telemetry analysis. Accepts OTLP JSON, a span array, or JSONL. Use `PYTHONPATH=src python -m agent_trace_mcp_server.server` or Docker.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Glama listing
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
[![rxlee123/agent-trace-mcp-server MCP server](https://glama.ai/mcp/servers/rxlee123/agent-trace-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/rxlee123/agent-trace-mcp-server)
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Deploy or inspect the server from its Glama listing, or try it without installing anything in the [MCP Inspector](https://glama.ai/mcp/inspector).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Tools
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- `parse_otlp_trace`: normalized span tree, wall duration, errors, tokens/cost, and longest critical path.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- `detect_trace_anomalies`: orphan spans, retry/duplicate calls, tail latency and error cascades.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- `compute_span_waterfall`: parent-child depth, offset, duration, self-time rows for CI/viewer export.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
- `diff_agent_traces`: compare baseline/candidate latency, span growth, new errors and tool loops against gates.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
For trace waterfall visualization see [Agent Trace Waterfall](https://rxlee123.github.io/tools/agent-trace-waterfall.html); core project: [agent-trace-core](https://github.com/rxlee123/agent-trace-core). For offline flamegraphs and trace comparisons, get the [AgentTrace Pro Kit — $19](https://rxlee3.gumroad.com/l/bnngl). The [7-in-1 All-Access Suite — $49](https://rxlee3.gumroad.com/l/memccg) includes AgentTrace, PromptDiff and everything in the [5-in-1 Suite — $39](https://rxlee3.gumroad.com/l/qklfjg).
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
To inspect an OTLP JSON export without an MCP client, run [`otel_agent_trace_audit.py`](https://gist.github.com/rxlee123/be57248c9ad90f9885aee3e291ab5961) locally with Python 3.10+ and the standard library.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Run
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```sh
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
PYTHONPATH=src python -m agent_trace_mcp_server.server
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
python -m unittest discover -s tests -v
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Docker: `docker run --rm -i ghcr.io/rxlee123/agent-trace-mcp-server:1.0.4`.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
To launch this image from your client, select `agent-trace` in the [MCP Multi-Client Config Generator](https://rxlee123.github.io/tools/mcp-client-config-generator.html) and copy the generated JSON.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
OTLP timestamps in `startTimeUnixNano`/`endTimeUnixNano` are converted to ms. Trace object schemas support `spans[]` and standard `resourceSpans[].scopeSpans[].spans[]`.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
## Try the tools over stdio
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
The sample run has a slow root span and a failed search. The CI comparison returns `passed: false` because latency and errors exceed their limits. A value equal to a limit passes.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
For token investigations, inspect `token_sum` and `spans[].tokens` from `parse_otlp_trace`. The anomaly detector does not apply token thresholds. To compute a critical-path span’s share, match its waterfall ID against `critical_path` and divide its duration by `critical_path_ms` when positive. This path sums nested durations and can exceed wall time.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
Run these [sample requests](examples/calls.jsonl) from the repository root. Each line contains a complete `tools/call` with arguments you can reuse after initialization.
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.

Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```sh
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
PYTHONPATH=src python -m agent_trace_mcp_server.server < examples/calls.jsonl
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
```
Use [`agent_slo_burn_rate.py`](https://gist.github.com/rxlee123/6ae0f78da9bf10afd88d95822bcaa450) to check how quickly an agent is consuming its SLO error budget.
