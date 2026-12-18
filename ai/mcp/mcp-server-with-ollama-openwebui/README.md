# MCP tools with Ollama and Open WebUI

A fully local setup for giving a self-hosted LLM access to tools.

```mermaid
flowchart LR
    U[Browser] -->|HTTPS| N[nginx<br/>optional TLS]
    N --> W[Open WebUI :8080]
    N -->|/tool| B[mcp-bridge :9000]
    W --> O[Ollama :11434]
    B -->|list / call tools| S[mcp-server :8000]
```

- **Ollama** runs the model locally.
- **Open WebUI** is the chat front end.
- **mcp-server** (FastAPI) defines the tools: `hello_tool`, `add_numbers`, `get_time`.
- **mcp-bridge** (FastAPI) lists the tools and forwards calls to the server, so a UI or agent can call them over plain HTTP.
- **nginx** (optional) terminates TLS and proxies the UI (with websocket support) and `/tool`.

## Run

```bash
docker compose up -d --build
docker exec -it ollama ollama pull llama3.2   # any model you like
```

- Open WebUI: http://localhost:8080
- Tools list: http://localhost:9000/tools

## TLS for nginx (optional)

Generate a self-signed certificate locally. The `certs/` folder is gitignored.

```bash
mkdir -p certs
openssl req -x509 -nodes -newkey rsa:2048 -days 365 \
  -keyout certs/key.pem -out certs/cert.pem -subj "/CN=localhost"
```

Then run nginx with `nginx.conf` and mount `./certs` at `/etc/nginx/certs`.
