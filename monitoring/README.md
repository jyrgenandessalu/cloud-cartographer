# Monitoring Stack Setup

This directory contains the configuration files for the monitoring stack used in the Cloud Cartographer project.

## Components

### Prometheus
- **Port**: 9090
- **Purpose**: Metrics collection and storage
- **Retention**: 30 days (1 month as required)
- **Configuration**: `prometheus/prometheus.yml`
- **Access**: http://localhost:9090

### Grafana
- **Port**: 3001 (to avoid conflict with frontend on 3000)
- **Default Credentials**: 
  - Username: `admin`
  - Password: `admin`
- **Purpose**: Metrics and logs visualization
- **Configuration**: Auto-provisioned datasources and dashboards
- **Access**: http://localhost:3001

### Loki
- **Port**: 3100
- **Purpose**: Log aggregation
- **Retention**: 1 year (8760 hours as required)
- **Configuration**: `loki/loki-config.yml`

### Promtail
- **Purpose**: Log collection agent
- **Configuration**: `promtail/promtail-config.yml`
- Collects logs from all Docker containers

### Prometheus Postgres Exporter
- **Port**: 9187
- **Purpose**: Exports PostgreSQL metrics to Prometheus
- **Metrics**: Database connections, query performance, table sizes, etc.

### Node Exporter
- **Port**: 9100
- **Purpose**: Exports host system metrics (CPU, RAM, Disk, Network)

## Resource Allocation

The monitoring stack is configured with generous resource limits to ensure good performance:

- **Prometheus**: 2 CPU cores, 4GB RAM (limits) / 0.5 CPU, 1GB RAM (reservations)
- **Grafana**: 1 CPU core, 2GB RAM (limits) / 0.25 CPU, 512MB RAM (reservations)
- **Loki**: 1 CPU core, 2GB RAM (limits) / 0.25 CPU, 512MB RAM (reservations)
- **Promtail**: 0.5 CPU core, 512MB RAM (limits) / 0.1 CPU, 128MB RAM (reservations)
- **Postgres Exporter**: 0.25 CPU core, 256MB RAM (limits) / 0.1 CPU, 64MB RAM (reservations)
- **Node Exporter**: 0.25 CPU core, 256MB RAM (limits) / 0.1 CPU, 64MB RAM (reservations)

## Usage

### Starting the Monitoring Stack

The monitoring stack is included in the main `docker-compose.yml`. To start everything:

```bash
docker compose up -d
```

### Accessing Services

- **Grafana**: http://localhost:3001 (admin/admin)
- **Prometheus**: http://localhost:9090
- **Loki API**: http://localhost:3100

### Viewing Metrics

1. Open Grafana at http://localhost:3001
2. Navigate to Dashboards → Browse
3. The "Application Overview" dashboard should be available
4. You can also create custom dashboards or explore metrics in the Explore section

### Viewing Logs

1. Open Grafana at http://localhost:3001
2. Go to Explore
3. Select "Loki" as the data source
4. Use LogQL queries to filter logs:
   - `{service="backend"}` - Backend logs
   - `{service="frontend"}` - Frontend logs
   - `{service="postgres"}` - Database logs

## Metrics Collected

### Application Metrics
- HTTP request rates and response times
- HTTP status codes
- Active database connections
- Database query performance

### System Metrics (via Node Exporter)
- CPU usage
- Memory usage
- Disk I/O
- Network traffic

### Database Metrics (via Postgres Exporter)
- Connection counts
- Query performance
- Table sizes
- Transaction rates
- Cache hit ratios

## Data Retention

- **Prometheus Metrics**: 30 days (1 month)
- **Loki Logs**: 1 year (8760 hours)

## Troubleshooting

### Prometheus not scraping targets
- Check Prometheus targets page: http://localhost:9090/targets
- Verify services are running: `docker compose ps`
- Check Prometheus logs: `docker compose logs prometheus`

### Grafana not showing data
- Verify datasources are configured: Grafana → Configuration → Data Sources
- Check Prometheus and Loki are accessible from Grafana container
- Review Grafana logs: `docker compose logs grafana`

### Logs not appearing in Loki
- Check Promtail is running: `docker compose ps promtail`
- Verify Promtail can access Docker socket
- Check Promtail logs: `docker compose logs promtail`
- Verify Loki is running: `docker compose ps loki`

## Next Steps

1. Add application-specific metrics to the backend (if not already present)
2. Create additional Grafana dashboards for specific use cases
3. Set up alerting rules in Prometheus (optional)
4. Configure log parsing for structured logging

