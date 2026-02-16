# Cloud Cartographer - Project Documentation

## Project Overview

Cloud Cartographer is a comprehensive cloud migration cost analysis project. The goal is to analyze and understand cloud cost models across major providers (AWS, GCP, Azure) for migrating a Sample application consisting of:

- **Frontend**: React application served via Nginx
- **Backend**: Go (Fiber framework) REST API
- **Database**: PostgreSQL
- **Monitoring Stack**: Grafana, Prometheus, Prometheus Postgres Exporter, Loki, Promtail/Alloy
- **CI/CD**: GitLab, Helm charts, ArgoCD

The application will be deployed to two environments: **test** and **prod**, with production expected to handle up to 1000 simultaneous active users.

## Project Structure

```
cloud-cartographer/
├── backend/              # Go backend application
│   ├── cmd/             # Main application entry point
│   ├── packages/        # Application packages (api, config, db, utils)
│   └── tests/           # Test files
├── frontend/            # React frontend application
│   ├── src/             # React source code
│   └── public/          # Static assets
├── docs/                # Project documentation and deliverables
└── docker-compose.yml   # Local development setup
```

## Current Infrastructure

### Deployment Model

**Current Setup**: Everything runs **locally on Windows** using:
- **Docker Desktop** with **WSL 2** (Windows Subsystem for Linux 2)
- WSL 2 creates a lightweight Linux VM on your Windows machine
- All containers run inside this WSL 2 Linux environment
- **No cloud infrastructure** - purely local development setup

#### Architecture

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

#### Resource Allocation

**Physical Resources (Your Windows Machine)**
- **CPU**: Shared with Windows and WSL 2
- **RAM**: Shared with Windows and WSL 2
- **Disk**: Stored on Windows filesystem (accessible via WSL 2)
- **Network**: Uses Windows networking stack

**Container Resource Limits (Configured in docker-compose.yml)**

| Component | CPU Limit | RAM Limit | CPU Reservation | RAM Reservation |
|-----------|-----------|-----------|-----------------|-----------------|
| Database | 2 cores | 2GB | 1 core | 1GB |
| Prometheus | 2 cores | 4GB | 0.5 cores | 1GB |
| Grafana | 1 core | 2GB | 0.25 cores | 512MB |
| Loki | 1 core | 2GB | 0.25 cores | 512MB |
| Backend | (default) | (default) | - | - |
| Frontend | (default) | (default) | - | - |
| **Total** | **~5+ cores** | **~9+ GB** | **~2+ cores** | **~3+ GB** |

**Note**: These are limits, not actual usage. Actual usage is documented in the Resource Utilization section below.

#### Storage

**Docker Volumes (Persistent Data)**
All data is stored locally on your Windows machine:
- `postgres_data` - Database files (stored in Docker's WSL 2 filesystem)
- `prometheus_data` - Metrics storage (30-day retention)
- `grafana_data` - Grafana dashboards and settings
- `loki_data` - Log storage (1-year retention)

**Location**: Typically in `\\wsl$\docker-desktop-data\data\docker\volumes\` on Windows

#### Networking

**Current Network Setup**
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

**Network Traffic**
- **Internal**: Container-to-container communication (via Docker network)
- **External**: Accessible only from localhost (not accessible from other machines)

#### Future Cloud Architecture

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

**Key Differences**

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

### Components

1. **Frontend (React + Nginx)**
   - Port: 3000
   - Serves static React application
   - Communicates with backend API
   - Running in Docker container

2. **Backend (Go + Fiber)**
   - Port: 8080
   - REST API endpoints:
     - `GET /api/ping` - Health check
     - `POST /api/register` - User registration
     - `POST /api/login` - User authentication
     - `GET /api/session` - Get user session
     - `GET /api/logout` - Logout user
   - Uses JWT for authentication
   - Connects to PostgreSQL database
   - Running in Docker container

3. **Database (PostgreSQL)**
   - Port: 5432
   - Stores user accounts and authentication data
   - Uses migrations for schema management
   - Running in Docker container with persistent volume

4. **Monitoring Stack**
   - All running in Docker containers
   - Prometheus, Grafana, Loki, Promtail, Postgres Exporter, Node Exporter
   - See [monitoring/README.md](monitoring/README.md) for details

### Current Dependencies

- Frontend → Backend API (HTTP, Docker network)
- Backend → PostgreSQL (TCP, Docker network)
- Monitoring → Application components (Docker network)

## Deliverables Required

### Mandatory Deliverables ✅ All Complete

1. ✅ **Infrastructure Analysis Report** - `docs/infrastructure-analysis-report.md`
   - Resource utilization metrics (CPU, RAM, Disk, Network)
   - Dependency maps and data flow diagrams
   - Security requirements documentation
   - Infrastructure specifications (K8s, storage, compute, network)

2. ✅ **Cloud Provider Comparison Document** - `docs/cloud-provider-comparison.md`
   - Service mapping for AWS and GCP
   - Free tier analysis
   - Pricing model comparison (on-demand, reserved, spot)
   - Supplementary costs identification

3. ✅ **Migration Cost Analysis** - `docs/migration-cost-analysis.md`
   - Full cloud implementation monthly cost estimate
   - Breakdown by components (compute, storage, network)
   - Data transfer costs
   - Official pricing documentation references

4. ✅ **Risk Assessment & Management Plan** - `docs/risk-assessment-management-plan.md`
   - Cost management controls (billing alerts, budgets)
   - Resource optimization strategy
   - Risk mitigation approach
   - Resource tagging strategy

**Complete Summary**: See [docs/DELIVERABLES.md](docs/DELIVERABLES.md) for detailed summary of all deliverables.

## Key Requirements

### Infrastructure Requirements

- **Kubernetes**: EKS/GKE Standard (not Auto/Autopilot/Fargate)
- **High Availability**: HA clusters for production across multiple AZs
- **Node Groups**: Separate groups for monitoring, tools, and main application
- **Database**: Managed PostgreSQL with HA for prod, daily backups, PITR
- **Storage**: All encrypted at rest
- **Networking**: Private IPs only, load balancers (external for frontend, internal for monitoring)
- **DNS**: Public and private DNS zones
- **Container Registry**: Private registry for application images
- **Monitoring**: Separate instances per environment, 1 month metrics, 1 year logs

### Security Requirements

- Separate accounts/projects for test, prod, and shared resources
- TLS for data-in-transit
- IAM with least privilege
- VPN for private network access
- No public IPs for control plane, nodes, or database

### CI/CD Requirements

- GitLab for Git and CI pipelines
- ArgoCD for continuous deployment
- Decision needed: Managed vs self-managed GitLab
- Decision needed: Hosted vs self-managed runners

## Notes and Decisions

### Decisions to Make

1. **Cloud Providers**: Choose 2 out of 3 (AWS, GCP, Azure)
2. **GitLab**: Managed (GitLab.com) vs self-managed
3. **GitLab Runners**: Hosted vs self-managed
4. **Domain Registrar**: Choose provider for domain registration
5. **VPN Solution**: AWS Client VPN, Wireguard, or third-party

### Measurement Approach

- Set up local monitoring stack to measure baseline performance
- Use load testing tools (Locust or custom scripts) to simulate traffic
- Document peak and average resource usage
- Measure network traffic patterns
- Identify performance bottlenecks

### Cost Considerations

- Start with development-friendly resources (smaller instances, spot/preemptible)
- Implement automated cleanup policies
- Shutdown non-critical resources outside working hours
- Tag all resources from the start
- Monitor costs through cloud provider tools

## Useful Resources

- [AWS Cloud Migration Guide](https://aws.amazon.com/migration/)
- [AWS Pricing Calculator](https://calculator.aws/)
- [Google Cloud Migration Documentation](https://cloud.google.com/migration)
- [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator)
- [Azure Cloud Migration Center](https://azure.microsoft.com/migration/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)

## Progress Tracking

See `PROJECT_ROADMAP.md` for detailed step-by-step plan and progress tracking.

## Project Status: ✅ Complete

All mandatory deliverables have been completed:

1. ✅ **Infrastructure Analysis Report** - `docs/infrastructure-analysis-report.md`
2. ✅ **Cloud Provider Comparison Document** - `docs/cloud-provider-comparison.md`
3. ✅ **Migration Cost Analysis** - `docs/migration-cost-analysis.md`
4. ✅ **Risk Assessment & Management Plan** - `docs/risk-assessment-management-plan.md`

See [docs/DELIVERABLES.md](docs/DELIVERABLES.md) for a complete summary of all deliverables.

## Project Completion Summary

**Status**: All mandatory deliverables complete ✅

**Total Cost Estimates**:
- **AWS**: $2,340.74/month (on-demand), $1,699.78/month (with Reserved Instances)
- **GCP**: $2,025.18/month (on-demand), $1,430.37/month (with Committed Use)
- **Winner**: GCP (13-16% cheaper overall)

**Key Findings**:
- GCP's free GKE control plane saves $146/month
- Database is the largest cost component (~$1,000/month)
- Reserved Instances/Committed Use can save 30-60%
- Optimization potential: $357-493/month additional savings

**All Deliverables**: See [docs/DELIVERABLES.md](docs/DELIVERABLES.md) for complete summary.

---

## Phase 1: Local Setup & Baseline Measurement ✅

### ✅ Phase 1.1 - Setup Local Monitoring Stack (COMPLETE)

**Monitoring Stack**: All services configured and running
- Prometheus (port 9090) - Metrics collection with 30-day retention
- Grafana (port 3001) - Visualization with auto-provisioned datasources
- Loki (port 3100) - Log aggregation with 1-year retention
- Promtail - Log collection from Docker containers
- Postgres Exporter (port 9187) - Database metrics
- Node Exporter (port 9100) - System metrics

**Configuration Files**: All monitoring configs created
**Load Testing Tools**: Scripts created (`scripts/load-test.py`, `scripts/load-test.sh`)

### ✅ Phase 1.2 - Baseline Performance Measurement (COMPLETE)

**Measurement Date**: 2026-01-10  
**Duration**: 30 minutes  
**Measurement Interval**: 30 seconds  
**Total Measurements**: 60  
**Environment**: Local development (Docker Desktop on Windows/WSL2)

**Measurement Methodology:**
- **Tool**: Automated script (`scripts/collect-metrics.py`)
- **Data Source**: Docker stats (CPU, RAM, Network) + Prometheus (Database metrics)
- **Conditions**: Baseline - no external load, only monitoring stack running
- **Measurement Approach**: Continuous sampling every 30 seconds over 30 minutes

#### CPU Usage Summary

| Component | Average (%) | Peak (%) | Min (%) | Notes |
|-----------|-------------|----------|---------|-------|
| Frontend (Nginx) | 0.0 | 0.0 | 0.0 | Minimal CPU usage at idle |
| Backend (Go) | 0.05 | 0.08 | 0.03 | Very low CPU usage at idle |
| Database (PostgreSQL) | 5.4 | 14.3 | 0.0 | Highest CPU usage, likely background tasks |
| Prometheus | 0.12 | 1.05 | 0.0 | Low CPU, occasional spikes |
| Grafana | 0.2 | 5.7 | 0.04 | Low average, occasional spikes |
| Loki | 0.63 | 3.49 | 0.4 | Moderate CPU usage |

**Key Observations:**
- Database uses the most CPU (5.4% average), likely due to background maintenance
- Application components (frontend/backend) use minimal CPU at idle
- Monitoring stack uses low CPU overall

#### RAM Usage Summary

| Component | Average (MB) | Peak (MB) | Min (MB) | Limit (MB) | Utilization % |
|-----------|--------------|----------|---------|------------|---------------|
| Frontend (Nginx) | 4.05 | 4.05 | 4.05 | ~15,580 | <0.1% |
| Backend (Go) | 2.61 | 2.7 | 2.54 | ~15,580 | <0.1% |
| Database (PostgreSQL) | 42.05 | 44.93 | 41.73 | 2,048 | 2.1% |
| Prometheus | 54.64 | 83.54 | 46.96 | 4,096 | 2.0% |
| Grafana | 88.29 | 88.62 | 88.09 | 2,048 | 4.3% |
| Loki | 43.69 | 49.73 | 35.22 | 2,048 | 2.4% |

**Key Observations:**
- Grafana uses the most RAM (88MB average)
- Application components use very little RAM (<5MB each)
- Database uses moderate RAM (42MB)
- All components well within their limits

#### Network Traffic Summary

| Component | RX Average (MB/s) | RX Peak (MB/s) | TX Average (MB/s) | TX Peak (MB/s) | Notes |
|-----------|-------------------|----------------|-------------------|----------------|-------|
| Frontend | 0.0 | 0.0 | 0.0001 | 0.0001 | Minimal traffic at idle |
| Backend | 0.0 | 0.0 | 0.0 | 0.0 | No traffic at idle |
| Database | 7.01 | 8.66 | 34.18 | 42.2 | High TX traffic (likely Prometheus scraping) |
| Prometheus | 19.06 | 23.3 | 1.62 | 1.85 | High RX (collecting metrics) |
| Grafana | 0.0 | 0.0 | 10.5 | 10.5 | TX traffic (querying Prometheus) |
| Loki | 0.0 | 0.0 | 0.0 | 0.0 | Minimal traffic at idle |

**Key Observations:**
- Database has high transmit traffic (34MB/s avg) - likely from Prometheus scraping
- Prometheus has high receive traffic (19MB/s avg) - collecting metrics
- Application components have minimal network traffic at idle
- Internal monitoring traffic is the dominant network usage

#### Database Performance Summary

| Metric | Value | Notes |
|--------|-------|-------|
| Current Size | 7.42 MB | Initial database size |
| Growth Rate | 0.0 MB | No growth during baseline (no user activity) |
| Active Connections | 3.0 (avg), 3 (peak) | Stable connection count |
| Max Connections | 100 (default) | PostgreSQL default |

**Key Observations:**
- Database is very small (7.42 MB) - minimal data
- Stable connection count (3 connections)
- No growth during baseline measurement (expected with no user activity)

### ✅ Phase 1.3 - Load Testing (COMPLETE)

#### Normal Load Test (10 Concurrent Users)

**Test Configuration:**
- Concurrent Users: 10
- Requests per User: 100
- Total Requests: 1,020

**Results:**
- **Duration**: 11.37 seconds
- **Success Rate**: 100.00% ✅
- **Successful Requests**: 1,020
- **Failed Requests**: 0
- **Throughput**: 89.67 requests/second

**Response Times:**
- Average: 11.37ms
- Median: 6.05ms
- P95: 25.02ms
- P99: 170.61ms
- Min: 4.07ms
- Max: 222.92ms

**Status Codes**: {200: 1020}

**Analysis:**
- ✅ Excellent performance under normal load
- ✅ All requests successful
- ✅ Very fast response times (avg 11ms)
- ✅ System handles 10 concurrent users easily

#### Peak Load Test (1000 Concurrent Users)

**Test Configuration:**
- Concurrent Users: 1,000
- Requests per User: 50
- Total Requests: 52,000

**Results:**
- **Duration**: 193.97 seconds (~3.2 minutes)
- **Success Rate**: 68.57% ⚠️
- **Successful Requests**: 35,656
- **Failed Requests**: 16,344
- **Throughput**: 268.09 requests/second

**Response Times:**
- Average: 3,243.03ms (3.2 seconds)
- Median: 3,317.24ms
- P95: 6,222.63ms (6.2 seconds)
- P99: 9,676.51ms (9.7 seconds)
- Min: 4.72ms
- Max: 11,639.03ms (11.6 seconds)

**Status Codes**: 
- 200: 35,656 (successful)
- 500: 757 (server errors)
- 401: 719 (authentication errors)
- 400: 10 (bad requests)
- 0: 14,858 (timeouts/connection failures)

**Analysis:**
- ⚠️ **Bottleneck identified**: System cannot handle 1000 concurrent users
- ⚠️ High failure rate (31.43%)
- ⚠️ Very slow response times (avg 3.2 seconds)
- ⚠️ Many timeouts (14,858 requests)
- ⚠️ Server errors (500) and auth issues (401)

**Likely Causes:**
1. **Database connection pool exhaustion** - Too many concurrent connections
2. **Backend resource limits** - CPU/RAM insufficient for 1000 users
3. **Network saturation** - Too many simultaneous connections
4. **Application-level bottlenecks** - JWT validation, database queries

#### Performance Comparison: Baseline vs Load

| Metric | Baseline (Idle) | Normal Load (10 users) | Peak Load (1000 users) |
|--------|----------------|------------------------|------------------------|
| **Backend CPU** | 0.05% | *To be measured* | *To be measured* |
| **Backend RAM** | 2.61 MB | *To be measured* | *To be measured* |
| **Database CPU** | 5.4% | *To be measured* | *To be measured* |
| **Database RAM** | 42.05 MB | *To be measured* | *To be measured* |
| **Response Time** | N/A | 11.37ms (avg) | 3,243ms (avg) |
| **Success Rate** | N/A | 100% | 68.57% |
| **Throughput** | N/A | 89.67 req/s | 268.09 req/s |

*Note: Resource usage during load tests should be measured separately*

### ✅ Phase 1.4 - Documentation (COMPLETE)

**Performance Bottlenecks Identified:**

#### Baseline (No Load)
- **No significant bottlenecks** at idle
- Database CPU usage (5.4% avg) is highest but still very low
- All components well within resource limits
- Network traffic is primarily monitoring-related

#### Under Peak Load (1000 Users)
1. **Database Connection Pool**
   - **Issue**: Likely default PostgreSQL connection limit (100) insufficient
   - **Evidence**: High timeout rate suggests connection exhaustion
   - **Recommendation**: 
     - Increase max_connections in PostgreSQL
     - Implement connection pooling in backend
     - Use connection pooler (PgBouncer) for production

2. **Backend Resource Limits**
   - **Issue**: Single backend instance cannot handle 1000 concurrent users
   - **Evidence**: Slow response times, server errors
   - **Recommendation**:
     - Horizontal scaling (multiple backend instances)
     - Increase CPU/RAM allocation
     - Implement request queuing

3. **Database Performance**
   - **Issue**: Database may be bottleneck under high load
   - **Evidence**: High response times suggest database query delays
   - **Recommendation**:
     - Database connection pooling
     - Query optimization
     - Read replicas for production
     - Database instance sizing

4. **Network/Connection Handling**
   - **Issue**: Too many simultaneous connections
   - **Evidence**: 14,858 timeouts
   - **Recommendation**:
     - Load balancer to distribute connections
     - Connection limits per instance
     - Keep-alive optimization

**Scaling Requirements for Production:**

Based on peak load test (1000 concurrent users target):

**Backend Scaling:**
- **Current**: 1 instance, ~0.05% CPU at idle
- **Required**: Multiple instances (estimate 5-10 instances)
- **Per Instance**: 
  - CPU: 2-4 cores
  - RAM: 2-4 GB
  - Connection limit: 200-500 per instance

**Database Scaling:**
- **Current**: Single instance, 5.4% CPU at idle
- **Required**: 
  - Production: Managed database with HA
  - Connection pool: 500-1000 connections
  - Instance size: 4-8 vCPU, 16-32 GB RAM
  - Read replicas: 1-2 for read scaling

**Load Balancer:**
- **Required**: External load balancer to distribute traffic
- **Configuration**: Round-robin or least-connections
- **Health checks**: Enable for backend instances

**Cloud Sizing Estimates:**

Based on load test results, for 1000 concurrent users:

**Backend Pods (Kubernetes):**
- **Replicas**: 5-10 pods
- **CPU**: 2-4 cores per pod
- **RAM**: 2-4 GB per pod
- **Total**: 10-40 CPU cores, 10-40 GB RAM

**Database (Managed PostgreSQL):**
- **Instance**: db.r5.2xlarge (AWS) or equivalent
- **CPU**: 8 vCPU
- **RAM**: 32 GB
- **Storage**: 100-500 GB (with growth projection)
- **HA**: Multi-AZ deployment

**Monitoring:**
- **Separate node group** for monitoring stack
- **CPU**: 4-8 cores total
- **RAM**: 8-16 GB total

**Failure Analysis (Peak Load):**

**Failure Breakdown:**
- **Timeouts (0 status)**: 14,858 requests (28.6% of total)
- **Server Errors (500)**: 757 requests (1.5%)
- **Auth Errors (401)**: 719 requests (1.4%)
- **Bad Requests (400)**: 10 requests (0.02%)

**Root Cause Analysis:**

1. **Timeouts (28.6% of requests)**
   - **Likely Cause**: Connection pool exhaustion
   - **Impact**: Requests cannot establish connections
   - **Solution**: Increase connection pool size, add connection queuing

2. **Server Errors (500)**
   - **Likely Cause**: Backend resource exhaustion or database errors
   - **Impact**: Application crashes or database connection failures
   - **Solution**: Scale backend horizontally, optimize database queries

3. **Authentication Errors (401)**
   - **Likely Cause**: JWT validation overhead or session management issues
   - **Impact**: Legitimate users cannot authenticate
   - **Solution**: Optimize JWT validation, implement caching

**Recommendations:**

**Immediate (For Cloud Migration):**
1. Implement connection pooling in backend
2. Increase database connection limits
3. Add horizontal scaling capability
4. Implement load balancing

**Production Optimizations:**
1. Database read replicas for read-heavy operations
2. Caching layer (Redis) for session/JWT validation
3. CDN for frontend static assets
4. Auto-scaling based on CPU/memory metrics

**Notes:**
- These estimates are based on local Docker environment
- Cloud performance may differ (better or worse)
- Actual production sizing should include 20-30% headroom
- Auto-scaling should be configured to handle traffic spikes
- Load testing in cloud environment recommended before production deployment

