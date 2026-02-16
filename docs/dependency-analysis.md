# Infrastructure Dependency Analysis

## Service Dependency Map

### Visual Representation

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL USERS                                │
│                    (Web Browser)                                 │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTPS (Port 3000)
                            │
                ┌───────────▼───────────┐
                │   Frontend (Nginx)     │
                │   Port: 3000          │
                │   React Application    │
                └───────────┬───────────┘
                            │
                            │ HTTP API Calls
                            │ (localhost:8080/api/*)
                            │
                ┌───────────▼───────────┐
                │   Backend (Go/Fiber)   │
                │   Port: 8080           │
                │   REST API             │
                └───────────┬───────────┘
                            │
                            │ PostgreSQL Protocol
                            │ (Port 5432)
                            │
                ┌───────────▼───────────┐
                │   Database (PostgreSQL)│
                │   Port: 5432          │
                │   Persistent Storage   │
                └───────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    MONITORING STACK                              │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│  Prometheus  │◄─────│ Postgres     │      │  Node        │
│  Port: 9090  │      │ Exporter     │      │  Exporter    │
│              │      │ Port: 9187   │      │  Port: 9100   │
└──────┬───────┘      └──────┬───────┘      └──────┬───────┘
       │                      │                      │
       │ Scrapes Metrics     │ Scrapes Metrics      │ Scrapes Metrics
       │                      │                      │
       └──────────────────────┼──────────────────────┘
                            │
                ┌───────────▼───────────┐
                │   Database (PostgreSQL)│
                │   Port: 5432          │
                └───────────────────────┘

┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Grafana    │◄─────│  Prometheus  │      │     Loki     │
│   Port: 3001 │      │  Port: 9090  │      │   Port: 3100 │
│              │      │              │      │              │
└──────────────┘      └──────────────┘      └──────┬───────┘
                                                     │
                                            ┌────────▼────────┐
                                            │    Promtail     │
                                            │  (Log Collector)│
                                            └────────┬────────┘
                                                     │
                                            Collects logs from
                                            all Docker containers
```

## Direct Dependencies

### Application Layer Dependencies

#### 1. Frontend → Backend
- **Type**: HTTP REST API
- **Protocol**: HTTP/1.1
- **Port**: 8080 (backend)
- **Endpoints Used**:
  - `POST /api/login` - User authentication
  - `POST /api/register` - User registration
  - `GET /api/session` - Get user session (requires JWT)
  - `GET /api/logout` - User logout
  - `GET /api/ping` - Health check
- **Authentication**: JWT token in Authorization header or cookie
- **CORS**: Configured to allow requests from `http://localhost:3000`
- **Traffic Pattern**: 
  - Normal: ~10 requests per user session
  - Peak: 1000 concurrent users × 50 requests = 50,000 requests
- **Data Flow**: 
  - Frontend sends user credentials/requests → Backend processes → Returns JSON responses

#### 2. Backend → Database
- **Type**: Database Connection
- **Protocol**: PostgreSQL Protocol (TCP)
- **Port**: 5432
- **Connection Details**:
  - Host: `db` (Docker service name)
  - Database: `postgres`
  - User: `postgres`
  - SSL: Disabled (local development)
  - Connection Timeout: 5 seconds
- **Connection Pool**: 
  - Current: Single connection per request (no pooling configured)
  - Default PostgreSQL max_connections: 100
  - **Issue Identified**: Connection pool exhaustion under peak load
- **Operations**:
  - User registration (INSERT)
  - User authentication (SELECT)
  - Session validation (SELECT)
  - Database migrations (DDL)
- **Traffic Pattern**:
  - Normal: ~3-5 queries per API request
  - Peak: High query volume causing bottlenecks
- **Data Flow**:
  - Backend sends SQL queries → Database executes → Returns results

### Monitoring Stack Dependencies

#### 3. Prometheus → Postgres Exporter
- **Type**: Metrics Scraping
- **Protocol**: HTTP
- **Port**: 9187 (postgres-exporter)
- **Frequency**: Every 15 seconds (default)
- **Metrics Collected**:
  - Database connections (`pg_stat_database_numbackends`)
  - Database size (`pg_database_size_bytes`)
  - Query statistics
  - Connection pool metrics
- **Traffic**: ~19 MB/s receive (from baseline measurements)

#### 4. Prometheus → Node Exporter
- **Type**: Metrics Scraping
- **Protocol**: HTTP
- **Port**: 9100 (node-exporter)
- **Frequency**: Every 15 seconds (default)
- **Metrics Collected**:
  - CPU usage
  - Memory usage
  - Disk I/O
  - Network statistics
- **Traffic**: System-level metrics

#### 5. Grafana → Prometheus
- **Type**: Metrics Querying
- **Protocol**: HTTP
- **Port**: 9090 (Prometheus)
- **Frequency**: On-demand (dashboard queries)
- **Traffic**: ~10.5 MB/s transmit (from baseline measurements)
- **Purpose**: Visualization of metrics in dashboards

#### 6. Promtail → Loki
- **Type**: Log Shipping
- **Protocol**: HTTP/gRPC
- **Port**: 3100 (Loki)
- **Frequency**: Continuous (real-time log streaming)
- **Log Sources**: All Docker containers via Docker socket
- **Purpose**: Centralized log aggregation

#### 7. Postgres Exporter → Database
- **Type**: Database Query
- **Protocol**: PostgreSQL Protocol
- **Port**: 5432
- **Connection**: Uses same database as backend
- **Frequency**: Every scrape interval (15s)
- **Traffic**: ~34 MB/s transmit (from baseline measurements)
- **Purpose**: Export PostgreSQL metrics to Prometheus

## Shared Resources

### 1. Container Registry (Future - Cloud)
- **Purpose**: Store Docker images for application components
- **Shared By**:
  - Frontend image
  - Backend image
  - Monitoring stack images (may use public registries)
- **Access**: 
  - CI/CD pipeline (GitLab) for pushing images
  - Kubernetes clusters for pulling images
- **Requirements**:
  - Private registry (ECR, Artifact Registry, ACR)
  - Image scanning and security
  - Access control via IAM

### 2. GitLab Instance (Future - Cloud)
- **Purpose**: Version control and CI/CD
- **Shared By**:
  - Test environment
  - Production environment
  - Development team
- **Components**:
  - Git repository
  - CI/CD pipelines
  - Container registry (if self-managed)
- **Access**: 
  - Developers via HTTPS/SSH
  - CI/CD runners
  - ArgoCD for deployment

### 3. VPN Infrastructure (Future - Cloud)
- **Purpose**: Secure access to private resources
- **Shared By**:
  - Developers accessing private services
  - CI/CD runners (if needed)
  - Admin access to monitoring (Prometheus, Grafana)
- **Requirements**:
  - Private network access
  - TLS encryption
  - Authentication (certificates or IAM)

### 4. Database (Current - Shared by Backend and Monitoring)
- **Current**: Single PostgreSQL instance
- **Shared By**:
  - Backend application (primary user)
  - Postgres Exporter (read-only metrics queries)
- **Future (Cloud)**:
  - Separate databases for test and prod
  - Read replicas for scaling
  - Connection pooling (PgBouncer)

### 5. Docker Network (Current)
- **Type**: Docker bridge network (default)
- **Shared By**: All containers
- **Purpose**: Internal container-to-container communication
- **Future (Cloud)**: Kubernetes network policies, VPC subnets

## Data Flow Analysis

### User Request Flow

```
1. User → Frontend (Browser)
   - User navigates to http://localhost:3000
   - Frontend serves React application (static files)

2. Frontend → Backend (API Call)
   - User submits login form
   - Frontend sends POST /api/login with credentials
   - HTTP request: localhost:8080/api/login

3. Backend → Database (Query)
   - Backend validates credentials
   - Executes SELECT query: SELECT * FROM users WHERE email = ?
   - Database returns user record

4. Backend → Frontend (Response)
   - Backend generates JWT token
   - Returns JSON: {token, user, success}
   - Frontend stores token in cookie

5. Frontend → Backend (Authenticated Request)
   - User accesses session page
   - Frontend sends GET /api/session with JWT in Authorization header
   - Backend validates JWT and queries database for user details
   - Returns user session data
```

### Monitoring Data Flow

```
1. Application Components → Promtail
   - Docker containers write logs to stdout/stderr
   - Promtail discovers containers via Docker socket
   - Promtail collects logs from all containers

2. Promtail → Loki
   - Promtail ships logs to Loki via HTTP/gRPC
   - Loki stores logs with 1-year retention

3. Database → Postgres Exporter
   - Postgres Exporter queries PostgreSQL for metrics
   - Exports metrics on HTTP endpoint (port 9187)

4. Postgres Exporter → Prometheus
   - Prometheus scrapes Postgres Exporter every 15s
   - Stores metrics with 30-day retention

5. Node Exporter → Prometheus
   - Node Exporter exposes system metrics on port 9100
   - Prometheus scrapes system metrics every 15s

6. Prometheus → Grafana
   - Grafana queries Prometheus for metrics
   - Displays metrics in dashboards
   - Users access Grafana at localhost:3001
```

## Network Traffic Patterns

### Internal Traffic (Container-to-Container)

| Source | Destination | Protocol | Port | Traffic Volume | Frequency |
|--------|-------------|----------|------|----------------|-----------|
| Frontend | Backend | HTTP | 8080 | Low (user requests) | On-demand |
| Backend | Database | PostgreSQL | 5432 | Medium (queries) | Per API request |
| Prometheus | Postgres Exporter | HTTP | 9187 | High (19 MB/s RX) | Every 15s |
| Postgres Exporter | Database | PostgreSQL | 5432 | High (34 MB/s TX) | Every 15s |
| Grafana | Prometheus | HTTP | 9090 | Medium (10.5 MB/s TX) | On-demand |
| Promtail | Loki | HTTP/gRPC | 3100 | Low (log streaming) | Continuous |

### External Traffic (User-to-Application)

| Source | Destination | Protocol | Port | Traffic Pattern |
|--------|-------------|----------|------|-----------------|
| Users | Frontend | HTTPS | 3000 | Normal: 10 users, Peak: 1000 users |
| Frontend | Backend | HTTP | 8080 | Normal: 89 req/s, Peak: 268 req/s |

### Peak Hour Traffic Analysis

**Based on Load Test Results:**

- **Normal Load (10 users)**:
  - Throughput: 89.67 requests/second
  - Response time: 11ms average
  - Success rate: 100%

- **Peak Load (1000 users)**:
  - Throughput: 268.09 requests/second
  - Response time: 3,243ms average
  - Success rate: 68.57%
  - **Bottleneck**: Connection pool exhaustion, backend resource limits

### CI/CD Pipeline Traffic (Future - Cloud)

**Expected Traffic Patterns:**

1. **Git Push/Pull**:
   - Frequency: Multiple times per day
   - Volume: Small (code changes)
   - Direction: Developer → GitLab

2. **CI Pipeline Execution**:
   - Frequency: On every push/merge
   - Volume: Medium (build artifacts, test results)
   - Direction: GitLab → CI Runners → Container Registry

3. **Image Push to Registry**:
   - Frequency: On successful builds
   - Volume: Medium-Large (Docker images ~100-500MB)
   - Direction: CI Runners → Container Registry

4. **ArgoCD Deployment**:
   - Frequency: On image updates
   - Volume: Medium (pulling images to cluster)
   - Direction: Kubernetes → Container Registry

5. **Deployment Traffic**:
   - Frequency: On deployments
   - Volume: Low (configuration updates)
   - Direction: ArgoCD → Kubernetes API

## Latency-Sensitive Relationships

### Critical Paths (Low Latency Required)

1. **Frontend → Backend → Database**
   - **Requirement**: < 100ms for user-facing requests
   - **Current**: 11ms average (normal), 3.2s average (peak) ⚠️
   - **Impact**: Direct user experience
   - **Solution**: Connection pooling, query optimization, caching

2. **Backend → Database (Authentication)**
   - **Requirement**: < 50ms for login requests
   - **Impact**: User login experience
   - **Solution**: Indexed queries, connection pooling

### Non-Critical Paths (Can Tolerate Higher Latency)

1. **Prometheus → Exporters**
   - **Requirement**: < 5s acceptable
   - **Impact**: Monitoring data freshness
   - **Current**: 15s scrape interval

2. **Promtail → Loki**
   - **Requirement**: < 10s acceptable
   - **Impact**: Log visibility delay
   - **Current**: Real-time streaming

## Bandwidth-Intensive Operations

### Current (Local Development)

1. **Prometheus Metrics Collection**
   - **Volume**: ~19 MB/s receive
   - **Frequency**: Continuous
   - **Impact**: Internal network only

2. **Database Metrics Export**
   - **Volume**: ~34 MB/s transmit
   - **Frequency**: Every 15s
   - **Impact**: Internal network only

### Future (Cloud - Production)

1. **Image Pulls (Kubernetes → Registry)**
   - **Volume**: 100-500 MB per image
   - **Frequency**: On deployments, pod restarts
   - **Impact**: Inter-region transfer costs

2. **Database Backups**
   - **Volume**: Database size × backup frequency
   - **Frequency**: Daily (30 backups retained)
   - **Impact**: Storage and transfer costs

3. **Log Aggregation**
   - **Volume**: Growing with user activity
   - **Frequency**: Continuous
   - **Impact**: Storage costs (1-year retention)

4. **User Traffic (Peak Load)**
   - **Volume**: 1000 concurrent users × request size
   - **Frequency**: Peak hours
   - **Impact**: Load balancer and network costs

## Network Security Requirements

### Current (Local Development)
- **No encryption** between services (internal Docker network)
- **No authentication** between services
- **Port exposure** to localhost only

### Future (Cloud - Production)

#### Data-in-Transit Protection
- **TLS/HTTPS** required for:
  - Frontend (public-facing)
  - Backend API (public-facing)
  - Load balancer to backend
- **TLS certificates**: Managed certificates (Let's Encrypt, ACM, Cloud Certificate Manager)
- **Internal services**: mTLS for service-to-service communication (optional but recommended)

#### Network Segmentation
- **Public Subnet**: Frontend, External Load Balancer
- **Private Subnet**: Backend, Database, Monitoring
- **Security Groups/Firewall Rules**:
  - Frontend: Allow HTTPS (443) from internet
  - Backend: Allow HTTP (8080) from load balancer only
  - Database: Allow PostgreSQL (5432) from backend only
  - Monitoring: Allow HTTP (9090, 3001) from VPN only

#### VPN Requirements
- **Purpose**: Access private services (Prometheus, Grafana, database admin)
- **Options**:
  - AWS Client VPN
  - Self-managed Wireguard
  - Third-party VPN service
- **Access Control**: IAM-based authentication
- **Encryption**: TLS/IPSEC

## Notes

- All dependencies are currently within a single Docker network
- No external dependencies (all services containerized)
- Future cloud deployment will require network segmentation and security hardening
- Connection pooling must be implemented before production deployment
- Monitoring traffic is significant but acceptable for internal networks
