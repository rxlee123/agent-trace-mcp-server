# Install agent-trace-mcp-server

Offline agent trace analysis: OTLP parsing, anomaly detection, waterfalls, regression gates. The local stdio server requires no API keys.

## Run with Docker

With Docker running and access to GHCR, start the server with the following command.

```bash
docker run -i --rm ghcr.io/rxlee123/agent-trace-mcp-server:1.0.3
```

For an MCP client, skip the manual start. Merge the entry into your existing settings and restart the client. The client launches Docker and sends JSON-RPC over stdio.

## Claude Desktop, Cursor and Cline

Use `claude_desktop_config.json` for Claude Desktop, `.cursor/mcp.json` for Cursor or `cline_mcp_settings.json` for Cline.

```json
{
  "mcpServers": {
    "agent-trace": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "ghcr.io/rxlee123/agent-trace-mcp-server:1.0.3"
      ]
    }
  }
}
```

## VS Code

Save the server in `.vscode/mcp.json` and start it from the MCP server list.

```json
{
  "servers": {
    "agent-trace": {
      "type": "stdio",
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "ghcr.io/rxlee123/agent-trace-mcp-server:1.0.3"
      ]
    }
  }
}
```

## Run from source

From the repository root with Python 3.10+ in a virtual environment, run the following commands.

```bash
python -m pip install .
python -m agent_trace_mcp_server.server
```

## Verify discovery

The client's tool list should include `parse_otlp_trace`, `detect_trace_anomalies`, `compute_span_waterfall`, `diff_agent_traces`.
