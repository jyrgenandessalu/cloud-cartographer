# Infrastructure Specifications

## Infrastructure Sizing Decisions and Rationale

### Sizing Methodology

Infrastructure sizing decisions are based on:
1. **Baseline Measurements**: Actual resource usage from local Docker environment
2. **Load Test Results**: Performance under normal (10 users) and peak (1000 users) load
3. **Scaling Factors**: Account for cloud overhead, HA requirements, growth projections
4. **Cost Optimization**: Balance performance requirements with cost efficiency

### Production Environment Sizing Rationale

#### Application Node Group: t3.xlarge / e2-standard-4 (4 vCPU, 16 GB RAM)

**Baseline Measurement**:
- Backend CPU: 0.05% average (idle), but requires scaling for 1000 users
- Backend RAM: 2.61 MB average (idle)

**Load Test Results**:
- Normal load (10 users): 100% success, 11ms response time
- Peak load (1000 users): 68.57% success, connection pool exhaustion

**Sizing Calculation**:
- **Backend Pods Required**: 5-10 pods (based on connection pool limits: 200-500 connections per pod)
- **CPU per Pod**: 2-4 cores (request: 2, limit: 4)
  - Rationale: 2 cores handles normal load, 4 cores provides headroom for spikes
- **RAM per Pod**: 2-4 GB (request: 2GB, limit: 4GB)
  - Rationale: Go application is memory-efficient, 2GB is sufficient, 4GB for buffer
- **Total Backend Resources**: 10-40 CPU cores, 10-40 GB RAM
- **Node Sizing**: 4 vCPU, 16 GB RAM nodes
  - Rationale: Can fit 2 backend pods per node (2 pods × 2 CPU = 4 CPU), with room for frontend pods
- **Node Count**: 4 nodes minimum (for HA across multiple AZs)
  - Rationale: 4 nodes × 4 vCPU = 16 vCPU total, sufficient for 5-10 backend pods + frontend pods

**Scaling Requirements**:
- **Horizontal Pod Autoscaling**: 5-10 backend pods based on CPU (70%) and memory (80%)
- **Cluster Autoscaling**: 2-10 nodes based on pod scheduling needs
- **Rationale**: Start with 4 nodes, scale up to 10 nodes during peak traffic

#### Database: db.r5.2xlarge / n1-standard-8 (8 vCPU, 32 GB RAM)

**Baseline Measurement**:
- Database CPU: 5.4% average (idle), 14.3% peak
- Database RAM: 42.05 MB average (idle), but PostgreSQL uses more under load

**Load Test Results**:
- Connection pool exhaustion under peak load (1000 users)
- Database becomes bottleneck with single instance

**Sizing Calculation**:
- **CPU**: 8 vCPU
  - Rationale: 5.4% of 8 vCPU = ~0.4 vCPU used at idle, leaves 7.6 vCPU for load
  - Handles 1000 concurrent connections with headroom
- **RAM**: 32 GB
  - Rationale: PostgreSQL shared_buffers = 25% of RAM = 8 GB (optimal)
  - Additional RAM for query cache, connections, OS
- **Storage**: 200 GB initial, auto-scaling to 500 GB
  - Rationale: Current 7.42 MB, but with 1000 users and 1-year data retention, estimate 200 GB
  - Auto-scaling allows growth without manual intervention
- **HA Configuration**: Multi-AZ deployment
  - Rationale: 99.99% uptime SLA requirement, automatic failover

**Connection Pool**:
- **Max Connections**: 500-1000 (up from default 100)
  - Rationale: 1000 concurrent users, each user may have 1-2 connections
  - Connection pooling at application level reduces database connections

#### Monitoring Node Group: t3.large / e2-standard-2 (2 vCPU, 8 GB RAM)

**Baseline Measurement**:
- Prometheus CPU: 0.12% average, 1.05% peak
- Prometheus RAM: 54.64 MB average, 83.54 MB peak
- Grafana CPU: 0.2% average, 5.7% peak
- Grafana RAM: 88.29 MB average, 88.62 MB peak
- Loki CPU: 0.63% average, 3.49% peak
- Loki RAM: 43.69 MB average, 49.73 MB peak

**Sizing Calculation**:
- **Total CPU**: 4-8 cores (0.12% + 0.2% + 0.63% = ~1% at idle, but needs headroom for queries)
  - Rationale: Monitoring stack is CPU-light but needs resources for Grafana dashboards and Prometheus queries
- **Total RAM**: 8-16 GB (54.64 + 88.29 + 43.69 = ~186 MB at idle, but needs buffer)
  - Rationale: Prometheus stores metrics in memory, Grafana caches queries, Loki buffers logs
- **Node Sizing**: 2 vCPU, 8 GB RAM nodes
  - Rationale: Sufficient for monitoring stack, cost-effective
- **Node Count**: 2-3 nodes (for HA)
  - Rationale: 2 nodes provide redundancy, 3 nodes for better distribution

**Storage Requirements**:
- **Prometheus**: 200 GB (30-day retention, ~6.7 GB/day)
  - Rationale: Metrics grow with number of pods and services
- **Loki**: 400 GB (1-year retention, ~1.1 GB/day)
  - Rationale: Logs accumulate over time, 1-year retention required
- **Grafana**: 10 GB (dashboards and configuration)
  - Rationale: Minimal storage for dashboards

### Test Environment Sizing Rationale

#### Smaller Instance Sizes

**Rationale**: Test environment doesn't need production-level resources
- **Application Nodes**: t3.medium / e2-medium (2 vCPU, 4 GB RAM)
  - Rationale: 50% of production size, sufficient for testing
- **Database**: db.t3.medium / db-n1-standard-2 (2 vCPU, 4 GB RAM)
  - Rationale: Smaller database for test data, single AZ acceptable
- **Monitoring**: t3.small / e2-small (2 vCPU, 2 GB RAM)
  - Rationale: Reduced monitoring resources for test environment

**Cost Impact**: Test environment costs ~20-30% of production environment

### Scaling Requirements and Projections

#### Horizontal Scaling

**Backend Pods**:
- **Min**: 5 pods (production), 2 pods (test)
  - Rationale: Minimum for HA and load distribution
- **Max**: 10 pods (production), 5 pods (test)
  - Rationale: Based on 1000 concurrent users, 200-500 connections per pod
- **Trigger**: CPU > 70% or Memory > 80% for 2 minutes
  - Rationale: Scale before resource exhaustion

**Frontend Pods**:
- **Min**: 2 pods (production), 1 pod (test)
  - Rationale: HA requirement for production
- **Max**: 5 pods (production), 2 pods (test)
  - Rationale: Frontend is lightweight, fewer pods needed

#### Vertical Scaling

**Database Scaling**:
- **Current**: 8 vCPU, 32 GB RAM
- **Scale Up**: 16 vCPU, 64 GB RAM if CPU > 80% consistently
  - Rationale: Database is stateful, vertical scaling preferred over horizontal
- **Read Replicas**: 1-2 read replicas for read-heavy workloads
  - Rationale: Distribute read load, improve performance

#### Growth Projections

**Year 1**: Current sizing (1000 concurrent users)
**Year 2**: 50% growth (1500 concurrent users) → Scale to 7-15 backend pods
**Year 3**: 100% growth (2000 concurrent users) → Scale to 10-20 backend pods, consider database read replicas

**Cost Impact**: Scaling increases costs proportionally, but reserved instances provide cost savings

### Cost-Performance Trade-offs

#### Performance-First Approach
- **Larger Instances**: More CPU/RAM for better performance
- **Cost Impact**: Higher costs (~$2,500/month)
- **Benefit**: Better performance, more headroom

#### Cost-Optimized Approach
- **Smaller Instances**: Right-sized for current needs
- **Reserved Instances**: 30-60% cost savings
- **Cost Impact**: Lower costs (~$1,700/month with reserved instances)
- **Benefit**: Cost savings, still meets performance requirements

**Our Choice**: Balanced approach - Right-sized instances with reserved instances for production, on-demand for test environment flexibility.

## High Availability (HA): Benefits and Drawbacks

### What is High Availability?

High Availability (HA) refers to systems designed to operate continuously without failure for a long period. In cloud computing, HA typically means deploying resources across multiple availability zones (AZs) or regions to ensure redundancy and automatic failover.

### Benefits of High Availability

#### 1. Improved Uptime and Reliability

**Benefit**: HA deployments achieve 99.99% uptime SLA (vs 99.9% for single-AZ)
- **Example**: Single-AZ has ~43 minutes downtime/year, Multi-AZ has ~4 minutes downtime/year
- **Business Value**: Reduced service interruptions, better user experience
- **Cost Impact**: ~$200-300/month for HA configuration (additional instances, cross-AZ data transfer)

**Our Implementation**: Production database deployed across 3 availability zones with automatic failover.

#### 2. Automatic Failover

**Benefit**: Automatic failover to standby instance in case of primary failure
- **Example**: If primary database fails, traffic automatically routes to standby in another AZ
- **Business Value**: Zero-downtime failover, no manual intervention required
- **Cost Impact**: Included in HA configuration cost

**Our Implementation**: Managed database (RDS/Cloud SQL) handles automatic failover transparently.

#### 3. Disaster Recovery

**Benefit**: Protection against data center failures, natural disasters
- **Example**: If entire AZ fails, services continue in other AZs
- **Business Value**: Business continuity, compliance with disaster recovery requirements
- **Cost Impact**: Multi-AZ deployment costs (~$200-300/month)

**Our Implementation**: Production environment deployed across 3 availability zones.

#### 4. Load Distribution

**Benefit**: Distribute load across multiple instances for better performance
- **Example**: Database read replicas distribute read queries across multiple instances
- **Business Value**: Better performance, reduced latency
- **Cost Impact**: Additional instances (~$300-500/month for read replicas)

**Our Implementation**: Optional read replicas for database read scaling.

#### 5. Zero-Downtime Updates

**Benefit**: Update services without downtime by updating instances one at a time
- **Example**: Update database engine version by updating standby first, then failover
- **Business Value**: No service interruption during maintenance
- **Cost Impact**: Included in HA configuration

**Our Implementation**: Managed database handles zero-downtime updates automatically.

### Drawbacks of High Availability

#### 1. Increased Costs

**Drawback**: HA requires duplicate resources, increasing costs by 50-100%
- **Example**: Single database instance: $500/month, HA database: $1,000/month
- **Cost Impact**: ~$500-1,000/month additional costs for HA
- **Mitigation**: Use HA only for production, test environment can use single-AZ

**Our Implementation**: Production uses HA (required), test environment uses single-AZ (cost optimization).

#### 2. Increased Complexity

**Drawback**: HA adds complexity to architecture and operations
- **Example**: Need to manage failover, replication lag, cross-AZ networking
- **Operational Impact**: More complex troubleshooting, requires skilled team
- **Mitigation**: Use managed services (RDS, Cloud SQL) that handle HA complexity

**Our Implementation**: Managed database services handle HA complexity automatically.

#### 3. Data Replication Lag

**Drawback**: Data replication between AZs introduces latency
- **Example**: Write to primary database, replication to standby takes 10-100ms
- **Performance Impact**: Slight latency increase for cross-AZ reads
- **Mitigation**: Use read replicas in same AZ for low-latency reads

**Our Implementation**: Primary database in one AZ, read replicas in same AZ for low latency.

#### 4. Network Costs

**Drawback**: Cross-AZ data transfer incurs costs
- **Example**: Database replication between AZs: ~$0.01 per GB
- **Cost Impact**: ~$10-50/month for cross-AZ data transfer
- **Mitigation**: Minimize cross-AZ traffic, use same-AZ for primary operations

**Our Implementation**: Cross-AZ data transfer costs included in network costs (~$20-30/month).

#### 5. Potential for Split-Brain

**Drawback**: Network partitions can cause split-brain scenarios
- **Example**: Network partition between AZs, both think they're primary
- **Risk**: Data inconsistency if not properly handled
- **Mitigation**: Managed services handle split-brain scenarios automatically

**Our Implementation**: Managed database services handle split-brain scenarios with quorum-based consensus.

### HA Decision Matrix

| Component | Production HA? | Test HA? | Rationale |
|-----------|---------------|----------|------------|
| **Database** | ✅ Yes (Multi-AZ) | ❌ No (Single-AZ) | Production requires 99.99% uptime, test can tolerate downtime |
| **Kubernetes Control Plane** | ✅ Yes (Multi-AZ) | ❌ No (Single-AZ) | Managed service provides HA automatically, test uses single-AZ for cost |
| **Application Nodes** | ✅ Yes (Multi-AZ) | ❌ No (Single-AZ) | Production requires HA, test can use single-AZ |
| **Load Balancers** | ✅ Yes (Multi-AZ) | ✅ Yes (Multi-AZ) | Load balancers are cheap, HA provides redundancy |
| **Monitoring** | ✅ Yes (Multi-AZ) | ❌ No (Single-AZ) | Production monitoring needs HA, test can use single instance |

### Cost-Benefit Analysis

**Production Environment (HA)**:
- **Cost**: ~$2,500/month (with HA)
- **Uptime**: 99.99% (4 minutes downtime/year)
- **Business Value**: High (production service, user-facing)

**Test Environment (No HA)**:
- **Cost**: ~$400/month (single-AZ)
- **Uptime**: 99.9% (43 minutes downtime/year acceptable)
- **Business Value**: Low (test environment, can tolerate downtime)

**Savings**: ~$200-300/month by not using HA in test environment

**Key Insight**: HA is essential for production (business-critical, user-facing), but optional for test environments (cost optimization). The benefits (99.99% uptime, automatic failover, disaster recovery) outweigh the costs (~$200-300/month) for production, but test environments can use single-AZ to save costs.

## Kubernetes Infrastructure Requirements

### Cluster Configuration

#### Production Environment
- **Cluster Type**: EKS Standard (AWS) or GKE Standard (GCP)
- **Mode**: Standard mode (NOT Auto/Autopilot/Fargate)
- **High Availability**: Required
  - Control plane across 3 availability zones
  - Node groups across multiple availability zones
  - Multi-AZ deployment for all stateful services
- **Kubernetes Version**: Latest stable (1.28+)
- **Network Plugin**: CNI (VPC CNI for AWS, GKE native for GCP)

#### Test Environment
- **Cluster Type**: EKS Standard or GKE Standard
- **Mode**: Standard mode
- **High Availability**: Optional (single AZ acceptable for cost savings)
- **Kubernetes Version**: Same as production (for consistency)

### Node Groups/Pools

#### 1. Monitoring Node Group
**Purpose**: Run monitoring stack (Prometheus, Grafana, Loki, Promtail)

**Configuration:**
- **Node Type**: 
  - AWS: `t3.medium` or `t3.large` (2-4 vCPU, 4-8 GB RAM)
  - GCP: `e2-medium` or `e2-standard-2` (2-4 vCPU, 4-8 GB RAM)
- **Node Count**: 
  - Production: 2-3 nodes (for HA)
  - Test: 1-2 nodes
- **Autoscaling**: 
  - Min: 1 node
  - Max: 3 nodes
  - Scale based on CPU (70%) and memory (80%)
- **Storage**: 
  - Prometheus: 100-200 GB per node (30-day retention)
  - Loki: 200-500 GB per node (1-year retention)
  - Grafana: 10 GB per node (dashboards/config)
- **Taints/Tolerations**: Dedicated for monitoring workloads

**Resource Requirements (Total):**
- **CPU**: 4-8 cores
- **RAM**: 8-16 GB
- **Storage**: 300-700 GB

#### 2. Tools Node Group
**Purpose**: Run tooling (ArgoCD, External DNS, GitLab K8s Runners)

**Configuration:**
- **Node Type**:
  - AWS: `t3.small` or `t3.medium` (2-4 vCPU, 2-8 GB RAM)
  - GCP: `e2-small` or `e2-medium` (2-4 vCPU, 2-4 GB RAM)
- **Node Count**:
  - Production: 2 nodes (for HA)
  - Test: 1 node
- **Autoscaling**:
  - Min: 1 node
  - Max: 2 nodes
  - Scale based on CPU (70%)
- **Storage**: 20-50 GB per node

**Resource Requirements (Total):**
- **CPU**: 2-4 cores
- **RAM**: 4-8 GB
- **Storage**: 20-50 GB

#### 3. Main Application Node Group
**Purpose**: Run application pods (Frontend, Backend)

**Configuration:**
- **Node Type**:
  - AWS: `t3.large` or `t3.xlarge` (4-8 vCPU, 16-32 GB RAM)
  - GCP: `e2-standard-4` or `e2-standard-8` (4-8 vCPU, 16-32 GB RAM)
- **Node Count**:
  - Production: 3-5 nodes (for HA and load distribution)
  - Test: 1-2 nodes
- **Autoscaling**:
  - Min: 2 nodes (production), 1 node (test)
  - Max: 10 nodes (production), 3 nodes (test)
  - Scale based on:
    - CPU: 70% average
    - Memory: 80% average
    - Pod pending (if pods can't be scheduled)
- **Storage**: 50-100 GB per node (for container images, logs)

**Resource Requirements (Per Pod):**
- **Frontend Pod**:
  - CPU: 0.1-0.5 cores (request: 0.1, limit: 0.5)
  - RAM: 64-128 MB (request: 64MB, limit: 128MB)
  - Replicas: 2-3 (production), 1 (test)
  
- **Backend Pod**:
  - CPU: 2-4 cores (request: 2, limit: 4)
  - RAM: 2-4 GB (request: 2GB, limit: 4GB)
  - Replicas: 5-10 (production), 2-3 (test)
  - **Total Backend Resources**:
    - CPU: 10-40 cores
    - RAM: 10-40 GB

**Total Application Node Group Resources:**
- **CPU**: 20-50 cores (production), 5-10 cores (test)
- **RAM**: 20-50 GB (production), 5-10 GB (test)
- **Storage**: 150-500 GB (production), 50-200 GB (test)

### Kubernetes Runtime Requirements

- **Container Runtime**: containerd (default for EKS/GKE)
- **CNI Plugin**: 
  - AWS: VPC CNI (for pod networking)
  - GCP: GKE native networking
- **Storage Class**: 
  - AWS: EBS CSI driver (gp3 volumes)
  - GCP: Persistent Disk CSI driver (pd-standard or pd-ssd)
- **Ingress Controller**: 
  - AWS: ALB Ingress Controller or NGINX Ingress
  - GCP: GKE Ingress (uses Cloud Load Balancer)

### Network Requirements

#### VPC Configuration
- **CIDR Block**: 
  - Main VPC: 10.0.0.0/16
  - Subnets per AZ: /24 (256 IPs each)
- **Subnets**:
  - **Public Subnets**: 2-3 (one per AZ)
    - Frontend pods
    - External load balancer
  - **Private Subnets**: 2-3 (one per AZ)
    - Backend pods
    - Database (if in VPC)
    - Monitoring stack
- **NAT Gateway**: 
  - Production: 1 per AZ (for HA)
  - Test: 1 total (cost optimization)
- **Internet Gateway**: 1 per VPC (for public subnets)

#### Load Balancers

**External Load Balancer (Frontend)**
- **Type**: 
  - AWS: Application Load Balancer (ALB)
  - GCP: HTTP(S) Load Balancer
- **Ports**: 80 (HTTP), 443 (HTTPS)
- **Target**: Frontend pods
- **Health Checks**: HTTP GET / (frontend health endpoint)
- **SSL/TLS**: Managed certificates (ACM for AWS, Cloud Certificate Manager for GCP)
- **Access**: Public internet

**Internal Load Balancer (Backend)**
- **Type**: 
  - AWS: Internal ALB
  - GCP: Internal HTTP(S) Load Balancer
- **Port**: 8080
- **Target**: Backend pods
- **Health Checks**: HTTP GET /api/ping
- **Access**: Private network only (from frontend pods)

**Internal Load Balancer (Monitoring)**
- **Type**: 
  - AWS: Internal Network Load Balancer (NLB)
  - GCP: Internal TCP/UDP Load Balancer
- **Ports**: 
  - 9090 (Prometheus)
  - 3001 (Grafana)
- **Target**: Monitoring pods
- **Access**: VPN only

#### DNS Configuration

**Public DNS Zone**
- **Provider**: Route53 (AWS) or Cloud DNS (GCP)
- **Domain**: Example: `cloud-cartographer.example.com`
- **Records**:
  - `app.cloud-cartographer.example.com` → External Load Balancer (Frontend)
  - `api.cloud-cartographer.example.com` → External Load Balancer (Backend) - if needed

**Private DNS Zone**
- **Provider**: Route53 Private Hosted Zone (AWS) or Cloud DNS Private Zone (GCP)
- **Domain**: `internal.cloud-cartographer.local`
- **Records**:
  - `prometheus.internal.cloud-cartographer.local` → Internal Load Balancer
  - `grafana.internal.cloud-cartographer.local` → Internal Load Balancer
  - `db.internal.cloud-cartographer.local` → Database endpoint

### Storage Requirements

#### Database Storage

**Production Environment:**
- **Type**: Managed PostgreSQL (RDS for AWS, Cloud SQL for GCP)
- **Instance Type**:
  - AWS: `db.r5.2xlarge` (8 vCPU, 32 GB RAM)
  - GCP: `db-custom-8-32768` (8 vCPU, 32 GB RAM)
- **Storage**:
  - Initial: 100 GB
  - Type: SSD (gp3 for AWS, pd-ssd for GCP)
  - Auto-scaling: Up to 500 GB
  - IOPS: 3000 (AWS), 15,000 (GCP)
- **High Availability**: 
  - Multi-AZ deployment (AWS)
  - Regional HA (GCP)
- **Backups**:
  - Daily automated backups
  - Point-in-time recovery (PITR) enabled
  - Retention: 30 daily backups
  - Backup storage: ~3 TB (30 × 100 GB)
- **Read Replicas**: 1-2 (for read scaling)
- **Connection Pool**: 500-1000 connections (via PgBouncer or managed pooler)

**Test Environment:**
- **Instance Type**:
  - AWS: `db.t3.medium` (2 vCPU, 4 GB RAM)
  - GCP: `db-f1-micro` or `db-g1-small` (1-2 vCPU, 1.7-3.75 GB RAM)
- **Storage**: 50 GB SSD
- **High Availability**: Single AZ (cost optimization)
- **Backups**: Daily backups, 7-day retention

#### Container Registry Storage

**Type**: 
- AWS: Elastic Container Registry (ECR)
- GCP: Artifact Registry

**Storage Requirements:**
- **Frontend Image**: ~50-100 MB
- **Backend Image**: ~50-100 MB
- **Total Images**: ~200-500 MB (with versions)
- **Growth**: ~50-100 MB per month (new versions)
- **Retention**: Keep last 10 versions, delete older

**Estimated Storage**: 1-5 GB

#### Log Storage

**Loki Storage (1-year retention):**
- **Current**: ~43 MB (baseline)
- **Growth Rate**: 
  - Normal: ~100 MB/day
  - Peak: ~500 MB/day
- **1-Year Total**: ~36-180 GB
- **Storage Type**: Object storage (S3 for AWS, Cloud Storage for GCP)
- **Storage Class**: Standard (frequent access)

**Estimated Storage**: 50-200 GB per environment

#### Metrics Storage

**Prometheus Storage (30-day retention):**
- **Current**: ~54 MB (baseline)
- **Growth Rate**: ~10-50 MB/day
- **30-Day Total**: ~300 MB - 1.5 GB
- **Storage Type**: Persistent volumes (EBS for AWS, Persistent Disk for GCP)
- **Storage Class**: SSD (gp3 or pd-ssd)

**Estimated Storage**: 5-10 GB per environment

#### Backup Storage

**Database Backups:**
- **Production**: 30 daily backups × 100 GB = 3 TB
- **Test**: 7 daily backups × 50 GB = 350 GB
- **Storage Type**: Object storage (S3 for AWS, Cloud Storage for GCP)
- **Storage Class**: Standard-IA (Infrequent Access) or Archive

**Estimated Storage**: 3.5 TB total

### Compute Requirements Summary

#### Production Environment

| Component | CPU Cores | RAM (GB) | Storage (GB) | Notes |
|-----------|-----------|----------|---------------|-------|
| **Application Nodes** | 20-50 | 20-50 | 150-500 | Frontend + Backend pods |
| **Monitoring Nodes** | 4-8 | 8-16 | 300-700 | Prometheus, Grafana, Loki |
| **Tools Nodes** | 2-4 | 4-8 | 20-50 | ArgoCD, External DNS |
| **Database** | 8 | 32 | 100-500 | Managed PostgreSQL |
| **Total** | **34-70** | **64-106** | **570-1750** | |

#### Test Environment

| Component | CPU Cores | RAM (GB) | Storage (GB) | Notes |
|-----------|-----------|----------|---------------|-------|
| **Application Nodes** | 5-10 | 5-10 | 50-200 | Frontend + Backend pods |
| **Monitoring Nodes** | 2-4 | 4-8 | 150-350 | Prometheus, Grafana, Loki |
| **Tools Nodes** | 1-2 | 2-4 | 10-25 | ArgoCD, External DNS |
| **Database** | 2 | 4 | 50 | Managed PostgreSQL |
| **Total** | **10-18** | **15-26** | **260-625** | |

### Network Specifications

#### Bandwidth Requirements

**Based on Load Test Results:**

- **Normal Load**: 89 requests/second × ~1 KB/request = ~89 KB/s = ~0.7 Mbps
- **Peak Load**: 268 requests/second × ~1 KB/request = ~268 KB/s = ~2.1 Mbps
- **User Traffic**: ~2-5 Mbps (with headroom)

**Internal Traffic:**
- **Monitoring**: ~50-100 Mbps (Prometheus scraping, log shipping)
- **Database**: ~10-50 Mbps (query traffic)

**Total Bandwidth**: ~10-150 Mbps (with headroom and monitoring)

#### IP Address Requirements

- **Public IPs**: 
  - Load balancers: 2-3 (external ALB, internal ALB)
  - NAT Gateways: 1-3 (one per AZ)
- **Private IPs**: 
  - Kubernetes pods: ~100-500 IPs (depending on pod count)
  - Database: 1 (private endpoint)
- **No Public IPs Allowed**: 
  - Kubernetes control plane
  - Kubernetes nodes
  - Database instances

### Security Specifications

#### Authentication & Access

**Service-to-Service Authentication:**
- **Backend → Database**: 
  - Username/password (stored in Kubernetes secrets)
  - TLS connection (required in production)
- **Monitoring → Services**: 
  - Service accounts with IAM roles (AWS) or service accounts (GCP)
  - mTLS (optional but recommended)

**User Access Management:**
- **Frontend**: Public access (HTTPS)
- **Backend API**: Public access (HTTPS) with JWT authentication
- **Monitoring (Prometheus/Grafana)**: VPN access only
- **Database**: No direct access (backend only)

**IAM Best Practices:**
- **Least Privilege**: Minimum required permissions
- **Instance Profiles/Service Accounts**: For pods to access cloud services
- **Separate Accounts/Projects**: 
  - Test environment account/project
  - Production environment account/project
  - Shared resources account/project (registry, GitLab)

#### Encryption

**Data at Rest:**
- **Database**: Encryption enabled (AWS KMS, GCP Cloud KMS)
- **Storage Volumes**: Encryption enabled (EBS encryption, Persistent Disk encryption)
- **Object Storage**: Encryption enabled (S3 encryption, Cloud Storage encryption)
- **Container Registry**: Encryption enabled

**Data in Transit:**
- **Frontend**: TLS/HTTPS (managed certificates)
- **Backend API**: TLS/HTTPS (managed certificates)
- **Database**: TLS (required in production)
- **Internal Services**: mTLS (optional)

#### Network Security

**Security Groups (AWS) / Firewall Rules (GCP):**

1. **Frontend Security Group**:
   - Inbound: 80, 443 from 0.0.0.0/0
   - Outbound: All traffic

2. **Backend Security Group**:
   - Inbound: 8080 from Load Balancer security group only
   - Outbound: 5432 to Database security group, 443 to internet (for external APIs)

3. **Database Security Group**:
   - Inbound: 5432 from Backend security group only
   - Outbound: None (or specific if needed)

4. **Monitoring Security Group**:
   - Inbound: 9090, 3001 from VPN CIDR only
   - Outbound: All traffic (for scraping)

### Scaling Specifications

#### Horizontal Pod Autoscaling (HPA)

**Backend Pods:**
- **Min Replicas**: 5 (production), 2 (test)
- **Max Replicas**: 10 (production), 5 (test)
- **Target CPU**: 70%
- **Target Memory**: 80%
- **Scale Up**: Add 2 pods at a time
- **Scale Down**: Remove 1 pod at a time (after 5 minutes of low usage)

**Frontend Pods:**
- **Min Replicas**: 2 (production), 1 (test)
- **Max Replicas**: 5 (production), 2 (test)
- **Target CPU**: 70%
- **Target Memory**: 80%

#### Cluster Autoscaling

**Node Group Autoscaling:**
- **Monitoring Nodes**: 1-3 nodes
- **Tools Nodes**: 1-2 nodes
- **Application Nodes**: 2-10 nodes (production), 1-3 nodes (test)

#### Database Scaling

**Read Replicas:**
- **Production**: 1-2 read replicas
- **Test**: 0 read replicas (cost optimization)

**Vertical Scaling:**
- **Production**: Can scale from 8 vCPU/32 GB to 16 vCPU/64 GB if needed
- **Test**: Can scale from 2 vCPU/4 GB to 4 vCPU/8 GB if needed

## Infrastructure Sizing Rationale

### Based on Baseline Measurements

1. **Backend CPU**: 0.05% at idle → 2-4 cores per pod for peak load (1000 users)
2. **Backend RAM**: 2.61 MB at idle → 2-4 GB per pod for peak load
3. **Database CPU**: 5.4% at idle → 8 vCPU for peak load
4. **Database RAM**: 42 MB at idle → 32 GB for peak load and connection pool

### Based on Load Test Results

1. **Peak Load Performance**: 68.57% success rate indicates need for:
   - Multiple backend instances (5-10 pods)
   - Connection pooling (500-1000 connections)
   - Load balancing

2. **Response Time**: 3.2s average indicates need for:
   - Database optimization
   - Connection pool management
   - Horizontal scaling

### Headroom and Safety Margins

- **CPU**: 20-30% headroom above peak usage
- **RAM**: 20-30% headroom above peak usage
- **Storage**: 50% growth projection
- **Network**: 2-3x peak bandwidth for headroom

## Notes

- All specifications are based on local Docker measurements and load test results
- Actual cloud performance may differ (better or worse)
- Specifications should be validated in cloud test environment before production
- Auto-scaling should be configured to handle traffic spikes
- Cost optimization: Test environment uses smaller instances and single-AZ deployment
