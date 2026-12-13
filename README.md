# Agent Trace MCP Server

<img src="assets/logo-400.png" alt="Agent Trace MCP Server logo" width="96" height="96">

MIT-licensed, zero-dependency Python 3.10+ stdio MCP server for offline OTLP/agent telemetry analysis. Accepts OTLP JSON, a span array, or JSONL. Use `PYTHONPATH=src python -m agent_trace_mcp_server.server` or Docker.

## Glama listing

[![rxlee123/agent-trace-mcp-server MCP server](https://glama.ai/mcp/servers/rxlee123/agent-trace-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/rxlee123/agent-trace-mcp-server)

Deploy or inspect the server from its Glama listing, or try it without installing anything in the [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools

- `parse_otlp_trace`: normalized span tree, wall duration, errors, tokens/cost, and longest critical path.
- `detect_trace_anomalies`: orphan spans, retry/duplicate calls, tail latency and error cascades.
- `compute_span_waterfall`: parent-child depth, offset, duration, self-time rows for CI/viewer export.
- `diff_agent_traces`: compare baseline/candidate latency, span growth, new errors and tool loops against gates.

For trace waterfall visualization see [Agent Trace Waterfall](https://rxlee123.github.io/tools/agent-trace-waterfall.html); core project: [agent-trace-core](https://github.com/rxlee123/agent-trace-core). The [5-in-1 Suite is $39](https://rxlee3.gumroad.com/l/qklfjg).

## Run

```sh
PYTHONPATH=src python -m agent_trace_mcp_server.server
python -m unittest discover -s tests -v
```

Docker: `docker run --rm -i ghcr.io/rxlee123/agent-trace-mcp-server:1.0.3`.

OTLP timestamps in `startTimeUnixNano`/`endTimeUnixNano` are converted to ms. Trace object schemas support `spans[]` and standard `resourceSpans[].scopeSpans[].spans[]`.
