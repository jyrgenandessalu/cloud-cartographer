# Cloud Cartographer 🌎

A comprehensive cloud migration cost analysis project for migrating a sample application (React frontend, Go backend, PostgreSQL database) to major cloud providers.

## Project Status: ✅ Complete

All mandatory deliverables have been completed:
- ✅ Infrastructure Analysis Report
- ✅ Cloud Provider Comparison Document (AWS vs GCP)
- ✅ Migration Cost Analysis
- ✅ Risk Assessment & Management Plan

## Quick Links

- **[Project Documentation](documentation.md)** - Complete project documentation
- **[Project Roadmap](PROJECT_ROADMAP.md)** - Detailed project plan and progress
- **[Deliverables Summary](docs/DELIVERABLES.md)** - Summary of all deliverables

## Deliverables

### 1. Infrastructure Analysis Report
📄 [Full Report](docs/infrastructure-analysis-report.md)

- Resource utilization metrics (CPU, RAM, Network, Database)
- Service dependency maps and data flow diagrams
- Security requirements documentation
- Infrastructure specifications (K8s, storage, compute, network)

### 2. Cloud Provider Comparison Document
📄 [Full Comparison](docs/cloud-provider-comparison.md)

- Service mapping for AWS and GCP
- Free tier analysis
- Pricing model comparison (on-demand, reserved, spot)
- Supplementary costs identification

### 3. Migration Cost Analysis
📄 [Full Analysis](docs/migration-cost-analysis.md)

- **AWS**: $2,340.74/month (on-demand), $1,699.78/month (with Reserved Instances)
- **GCP**: $2,025.18/month (on-demand), $1,430.37/month (with Committed Use)
- Detailed cost breakdowns by component and environment
- Cost optimization recommendations

### 4. Risk Assessment & Management Plan
📄 [Full Plan](docs/risk-assessment-management-plan.md)

- Cost management controls (billing alerts, budgets)
- Resource optimization strategy
- Risk mitigation approach
- Resource tagging strategy

## Key Findings

- **GCP is 13-16% cheaper** overall (free GKE control plane saves $146/month)
- **Database is largest cost component** (~$1,000/month for production)
- **Reserved Instances/Committed Use** can save 30-60% on costs
- **Optimization potential**: $357-493/month in additional savings

## Sample Application

This is a sample app with React frontend, Go backend and Postgres database, used for cloud migration cost analysis.

It allows users to register, login and logout.
Accounts are stored in Postgres database.

[Go fiber](https://github.com/gofiber/fiber) framework is used for backend.

## Architecture

- **Frontend**: React application served via Nginx (port 3000)
- **Backend**: Go REST API using Fiber framework (port 8080)
- **Database**: PostgreSQL (port 5432)
- **Monitoring Stack**: Prometheus, Grafana, Loki, Promtail, Postgres Exporter, Node Exporter

## Usage

### Build images

```
docker compose build
```

### Run application

```
docker compose up -d
```

### Access services

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8080
- **Grafana**: http://localhost:3001 (admin/admin)
- **Prometheus**: http://localhost:9090

### Clean up

```
docker compose down -v
```

## Monitoring

The application includes a full monitoring stack for performance analysis. See [monitoring/README.md](monitoring/README.md) for details.

- **Prometheus**: Metrics collection (30-day retention)
- **Grafana**: Visualization dashboards
- **Loki**: Log aggregation (1-year retention)
- **Promtail**: Log collection agent
- **Postgres Exporter**: Database metrics
- **Node Exporter**: System metrics

## Endpoints

| endpoint      | method | body                                           | description       |
| ------------- | ------ | ---------------------------------------------- | ----------------- |
| /api/ping     | GET    |                                                | ping server       |
| /api/session  | GET    |                                                | get user session  |
| /api/login    | POST   | { email String, password String }              | login user        |
| /api/register | POST   | { email String, password String, name String } | register new user |
|               |        |                                                |                   |
