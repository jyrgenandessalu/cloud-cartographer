# Current Infrastructure Setup

## Overview

Currently, **everything is running locally on your Windows machine** using Docker Desktop with WSL 2 (Windows Subsystem for Linux 2).

## Architecture

### Host System
- **OS**: Windows 10/11
- **Virtualization**: WSL 2 (Windows Subsystem for Linux 2)
  - This creates a lightweight Linux VM running on your Windows machine
  - Kernel: Linux 6.6.87.2-microsoft-standard-WSL2
  - WSL 2 distributions:
    - Ubuntu (for general Linux operations)
    - docker-desktop (Docker Desktop's internal WSL 2 distro)

### Container Runtime
- **Docker Desktop**: Running on WSL 2
- **Container OS**: Linux (all containers run Linux images)
- **Platform**: linux/amd64

### Current Deployment Model

```
┌─────────────────────────────────────────┐
│  Windows Host Machine                   │
│  ┌───────────────────────────────────┐ │
│  │  WSL 2 (Linux VM)                  │ │
│  │  ┌───────────────────────────────┐ │ │
│  │  │  Docker Engine                │ │ │
│  │  │  ┌─────────────────────────┐ │ │ │
│  │  │  │  Docker Containers:     │ │ │ │
│  │  │  │  - Frontend (Nginx)     │ │ │ │
│  │  │  │  - Backend (Go)         │ │ │ │
│  │  │  │  - Database (PostgreSQL)│ │ │ │
│  │  │  │  - Prometheus            │ │ │ │
│  │  │  │  - Grafana               │ │ │ │
│  │  │  │  - Loki                  │ │ │ │
│  │  │  │  - Promtail              │ │ │ │
│  │  │  │  - Postgres Exporter     │ │ │ │
│  │  │  │  - Node Exporter         │ │ │ │
│  │  │  └─────────────────────────┘ │ │ │
│  │  └───────────────────────────────┘ │ │
│  └───────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

## Resource Allocation

### Physical Resources (Your Windows Machine)
- **CPU**: Shared with Windows and WSL 2
- **RAM**: Shared with Windows and WSL 2
- **Disk**: Stored on Windows filesystem (accessible via WSL 2)
- **Network**: Uses Windows networking stack

### Container Resource Limits (Configured in docker-compose.yml)

| Component | CPU Limit | RAM Limit | CPU Reservation | RAM Reservation |
|-----------|-----------|-----------|-----------------|-----------------|
| Database | 2 cores | 2GB | 1 core | 1GB |
| Prometheus | 2 cores | 4GB | 0.5 cores | 1GB |
| Grafana | 1 core | 2GB | 0.25 cores | 512MB |
| Loki | 1 core | 2GB | 0.25 cores | 512MB |
| Backend | (default) | (default) | - | - |
| Frontend | (default) | (default) | - | - |
| **Total** | **~5+ cores** | **~9+ GB** | **~2+ cores** | **~3+ GB** |

**Note**: These are limits, not actual usage. Actual usage will be measured during Phase 1.2.

## Storage

### Docker Volumes (Persistent Data)
All data is stored locally on your Windows machine:

- `postgres_data` - Database files (stored in Docker's WSL 2 filesystem)
- `prometheus_data` - Metrics storage (30-day retention)
- `grafana_data` - Grafana dashboards and settings
- `loki_data` - Log storage (1-year retention)

**Location**: Typically in `\\wsl$\docker-desktop-data\data\docker\volumes\` on Windows

## Networking

### Current Network Setup
- **Type**: Docker bridge network (default)
- **Port Mappings**: Services exposed to Windows host via localhost
  - Frontend: `localhost:3000`
  - Backend: `localhost:8080`
  - Database: `localhost:5432`
  - Grafana: `localhost:3001`
  - Prometheus: `localhost:9090`
  - Loki: `localhost:3100`
  - Postgres Exporter: `localhost:9187`
  - Node Exporter: `localhost:9100`

### Network Traffic
- **Internal**: Container-to-container communication (via Docker network)
- **External**: Accessible only from localhost (not accessible from other machines)

## What This Means for Cloud Migration

### Current State (Local Development)
- ✅ **No cloud costs** - Everything runs on your local machine
- ✅ **Easy development** - Fast iteration, no deployment needed
- ✅ **Full control** - Complete access to all services
- ❌ **Not scalable** - Limited by your machine's resources
- ❌ **Not accessible** - Only available on your localhost
- ❌ **No high availability** - Single point of failure (your machine)
- ❌ **No production-like environment** - Different from cloud infrastructure

### Future State (Cloud Deployment)
When migrated to cloud, the architecture will change to:

```
┌─────────────────────────────────────────┐
│  Cloud Provider (AWS/GCP/Azure)         │
│  ┌───────────────────────────────────┐ │
│  │  Kubernetes Cluster (EKS/GKE)     │ │
│  │  ┌───────────────────────────────┐ │ │
│  │  │  Node Groups:                 │ │ │
│  │  │  - Monitoring nodes           │ │ │
│  │  │  - Tools nodes                │ │ │
│  │  │  - Application nodes           │ │ │
│  │  │                                │ │ │
│  │  │  Pods:                        │ │ │
│  │  │  - Frontend pods              │ │ │
│  │  │  - Backend pods               │ │ │
│  │  │  - Monitoring stack pods      │ │ │
│  │  └───────────────────────────────┘ │ │
│  │                                     │ │
│  │  ┌───────────────────────────────┐ │ │
│  │  │  Managed Services:            │ │ │
│  │  │  - Managed PostgreSQL (RDS/   │ │ │
│  │  │    Cloud SQL)                 │ │ │
│  │  │  - Container Registry (ECR/   │ │ │
│  │  │    Artifact Registry)         │ │ │
│  │  │  - Load Balancers             │ │ │
│  │  │  - DNS (Route53/Cloud DNS)    │ │ │
│  │  └───────────────────────────────┘ │ │
│  └───────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### Key Differences

| Aspect | Current (Local) | Future (Cloud) |
|--------|----------------|----------------|
| **Infrastructure** | WSL 2 VM on Windows | Kubernetes on cloud VMs |
| **Compute** | Your machine's CPU/RAM | Cloud VMs (EC2/GCE) |
| **Storage** | Local disk | Cloud storage (EBS/PD) |
| **Database** | Docker container | Managed service (RDS/Cloud SQL) |
| **Networking** | localhost only | Public/private IPs, load balancers |
| **Scalability** | Limited | Auto-scaling |
| **Availability** | Single machine | Multi-AZ, HA |
| **Cost** | Free (your hardware) | Pay-per-use |
| **Access** | Local only | Global access via domain |

## Why This Matters for Phase 1

The baseline measurements you're collecting now represent:
- **Resource requirements** that will need to be provisioned in the cloud
- **Performance characteristics** that will inform cloud instance sizing
- **Traffic patterns** that will determine network and load balancer needs

These measurements are critical because:
1. They tell you what size cloud instances you'll need
2. They help estimate cloud costs accurately
3. They identify bottlenecks that cloud infrastructure can address
4. They provide a baseline to compare cloud performance against

## Next Steps

1. **Measure current local performance** (Phase 1.2)
2. **Document resource requirements** (Phase 1.4)
3. **Map to cloud services** (Phase 3)
4. **Calculate cloud costs** (Phase 4)
5. **Plan migration strategy** (Phase 2)

The local setup is perfect for development and baseline measurement, but the cloud deployment will be fundamentally different in terms of infrastructure, networking, and scalability.

