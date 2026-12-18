# techbox

Small, self-contained labs I use to try out infrastructure and AI tooling. Each folder runs on its own with Docker Compose.

| Lab | What it shows |
|---|---|
| [`ai/mcp/mcp-server-with-ollama-openwebui`](ai/mcp/mcp-server-with-ollama-openwebui) | A local LLM stack: Ollama + Open WebUI, a small MCP-style tool server, and a bridge that exposes the tools over HTTP, with an optional nginx TLS front end |
| [`playingWithDocker/nodeMonitoring`](playingWithDocker/nodeMonitoring) | Host monitoring with Prometheus, node_exporter and Grafana |

Secrets and certificates are never committed. Generate them locally as each lab's README shows.
