# Homelab monitoring: Prometheus, node_exporter, cAdvisor, Grafana

Monitors the host and every Docker container on it, with Grafana dashboards provisioned automatically.

```mermaid
flowchart LR
    NE[node_exporter :9100<br/>host CPU, memory, disk] --> P[Prometheus :9090<br/>15d retention]
    CA[cAdvisor :8081<br/>per-container metrics] --> P
    P --> G[Grafana :3000<br/>provisioned datasource + 3 dashboards]
```

```bash
GRAFANA_ADMIN_PASSWORD=change-me docker compose up -d
```

- Grafana: http://localhost:3000 (dashboards: Node Exporter, cAdvisor, Docker containers)
- Prometheus: http://localhost:9090
