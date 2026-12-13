FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/rxlee123/agent-trace-mcp-server" \
      io.modelcontextprotocol.server.name="io.github.rxlee123/agent-trace-mcp-server"
RUN adduser --disabled-login --gecos "" mcp
WORKDIR /app
COPY src ./src
ENV PYTHONPATH=/app/src PYTHONDONTWRITEBYTECODE=1
RUN chown -R mcp:mcp /app
USER mcp
ENTRYPOINT ["python", "-m", "agent_trace_mcp_server.server"]
