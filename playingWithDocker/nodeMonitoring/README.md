# Node monitoring with Prometheus and Grafana

```bash
GRAFANA_ADMIN_PASSWORD=change-me docker compose up -d
```

- Prometheus: http://localhost:9090 (scrapes node_exporter on :9100)
- Grafana: http://localhost:3000. Add Prometheus (`http://prometheus:9090`) as a data source and import the "Node Exporter Full" dashboard (ID 1860).
