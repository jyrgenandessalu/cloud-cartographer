# Voyager Project - AI Agent Handoff Document

## Project Overview

This document provides essential context and knowledge for an AI agent working on the **Voyager** cloud migration project. It summarizes key findings, decisions, and specifications from the **Cloud Cartographer** cost analysis project that should inform the Voyager implementation.

## Executive Summary

**Cloud Cartographer** was a cost analysis project that:
- Measured baseline performance of a sample application (React frontend, Go backend, PostgreSQL)
- Analyzed infrastructure requirements and dependencies
- Compared AWS and GCP cloud providers
- Calculated migration costs ($2,025-2,340/month)
- Created risk assessment and management plans

**Voyager** is the implementation phase that will:
- Migrate the sample application to cloud (GCP recommended)
- Set up infrastructure using Terraform
- Deploy using Kubernetes (GKE), Helm charts, and ArgoCD
- Implement CI/CD with GitLab
- Set up monitoring with Prometheus, Grafana, and Loki

## Key Findings from Cloud Cartographer

### 1. Cloud Provider Recommendation: GCP

**Why GCP:**
- **13-16% cheaper** than AWS ($2,025/month vs $2,340/month on-demand)
- **Free GKE control plane** (saves $146/month vs AWS EKS at $73/month)
- Better free tier coverage for test environment
- Simpler Kubernetes setup

**Cost Breakdown (GCP On-Demand):**
- Production: ~$1,800/month
- Test: ~$200/month
- Shared: ~$25/month
- **Total: $2,025/month**

**With Committed Use Discounts:**
- **Total: $1,430/month** (30% savings)

### 2. Infrastructure Sizing

#### Production Environment

**Kubernetes Node Pools:**
- **Monitoring**: 2-3 nodes × 2 vCPU, 8 GB RAM (e2-standard-2)
  - For: Prometheus, Grafana, Loki
- **Tools**: 2 nodes × 2 vCPU, 4 GB RAM (e2-medium)
  - For: ArgoCD, External Secrets, External DNS
- **Main**: 4-10 nodes × 4 vCPU, 16 GB RAM (e2-standard-4)
  - For: Frontend, Backend application pods
  - Autoscaling: 4-10 nodes based on load

**Database:**
- **Instance**: n1-standard-8 (8 vCPU, 32 GB RAM)
- **Storage**: 200 GB initial, auto-scaling to 500 GB
- **HA**: Multi-AZ deployment (required for prod)
- **Backups**: 30 daily backups, 7 days point-in-time recovery

**Storage:**
- **Logs**: 400 GB (1-year retention)
- **Metrics**: 200 GB (30-day retention)
- **Backups**: 500 GB (30 daily backups)

#### Test Environment

**Kubernetes Node Pools:**
- **Monitoring**: 1-2 nodes × 2 vCPU, 8 GB RAM
- **Tools**: 1 node × 2 vCPU, 4 GB RAM
- **Main**: 2-4 nodes × 4 vCPU, 16 GB RAM

**Database:**
- **Instance**: n1-standard-1 (1 vCPU, 3.75 GB RAM)
- **Storage**: 50 GB
- **HA**: No (single instance, cost optimization)
- **Backups**: 7 daily backups, 1 day point-in-time recovery

### 3. Performance Baseline

**Idle State (30-minute baseline):**
- **Frontend**: 0% CPU, 4.05 MB RAM
- **Backend**: 0.05% CPU, 2.61 MB RAM
- **Database**: 5.4% CPU, 42.05 MB RAM

**Load Test Results:**
- **Normal Load (10 users)**: 100% success, 11ms avg response time
- **Peak Load (1000 users)**: 68.57% success, 3.2s avg response time
- **Bottlenecks Identified**:
  - Database connection pool exhaustion
  - Backend scaling limitations
  - Database performance under load

**Scaling Requirements:**
- **Backend Pods**: 5-10 pods needed for 1000 concurrent users
- **Database Connections**: 500-1000 max connections (up from default 100)
- **Horizontal Pod Autoscaling**: Based on CPU (70%) and memory (80%)

### 4. Service Dependencies

**Application Flow:**
```
User → Frontend (React) → Backend (Go/Fiber) → Database (PostgreSQL)
                              ↓
                    Monitoring Stack (Prometheus, Loki)
```

**Key Dependencies:**
- Frontend depends on Backend API
- Backend depends on Database
- Monitoring scrapes metrics from all components
- All services need container registry access

### 5. Security Requirements

**IAM:**
- Separate admin user (not root)
- MFA required for all users
- Least privilege principle
- Service accounts for applications

**Network:**
- Private nodes (no public IPs for control plane or nodes)
- Security groups/firewall rules
- VPN for private access (optional extra requirement)
- Internal load balancers (except prod frontend/backend)

**Secrets:**
- Cloud provider secret manager (GCP Secret Manager / AWS Secrets Manager)
- External Secrets Operator for Kubernetes
- No secrets in Git repository

**Encryption:**
- TLS for all traffic
- Encryption at rest
- Database encryption enabled

### 6. Cost Optimization Strategies

**Free Tier Maximization:**
- GCP: ~$151/month in free tier (including free GKE)
- Use free tier for test environment where possible

**Resource Scheduling:**
- Shutdown test environment outside business hours
- Saves ~$120-180/month

**Automated Cleanup:**
- Old snapshots, unused resources
- Lifecycle policies for logs and backups
- Saves ~$86-162/month

**Reserved/Committed Use:**
- 30-60% discount on compute
- Use for production environment

**Total Optimization Potential:**
- **$357-493/month** in additional savings possible

### 7. Risk Management

**Billing Alerts:**
- 25%, 50%, 75%, 100% thresholds
- Email notifications
- Budget limits per environment

**Resource Tagging:**
- Required tags: Environment, Project, Component, Owner, CostCenter, ManagedBy
- Enables cost allocation and tracking

**Monitoring:**
- Application metrics (response time, error rate)
- Infrastructure metrics (node health, storage)
- Log monitoring (errors, security events)
- Prometheus alerts to messaging app (Slack/Teams/Discord)

## Architecture Decisions

### 1. Kubernetes Node Groups

**Three Separate Node Groups:**
- **Monitoring**: Prometheus, Grafana, Loki
- **Tools**: ArgoCD, External Secrets, External DNS
- **Main**: Application pods (frontend, backend)

**Rationale:**
- Resource isolation
- Cost optimization (smaller instances for monitoring/tools)
- Independent scaling
- Different security policies

### 2. Helm Chart Structure

**Separate Charts:**
- Frontend Helm chart (independent deployment)
- Backend Helm chart (independent deployment)
- Same chart for all environments, different values files

**Rationale:**
- Independent deployment and versioning
- Independent scaling
- Independent rollback

### 3. GitOps with ArgoCD

**App of Apps Pattern:**
- Root application manages all child applications
- Environment-specific configurations in values files
- All deployments managed through Git

**Rationale:**
- Centralized management
- Consistency across environments
- Scalability
- Best practice for ArgoCD

### 4. External Secrets & External DNS

**External Secrets Operator:**
- Integrates with cloud provider secret managers
- No secrets in Git
- Automatic secret rotation support

**External DNS:**
- Automatic DNS record creation
- GitOps for DNS changes
- Automatic cleanup

## Application Details

### Frontend (React)
- **Port**: 3000
- **Framework**: React
- **Web Server**: Nginx
- **Config**: `frontend/config/config.js` (API endpoint)
- **Dockerfile**: `frontend/Dockerfile`

### Backend (Go)
- **Port**: 8080
- **Framework**: Go Fiber
- **Endpoints**:
  - `GET /api/ping` - Health check
  - `GET /api/session` - Get user session
  - `POST /api/login` - Login user
  - `POST /api/register` - Register new user
- **Database**: PostgreSQL
- **Dockerfile**: `backend/Dockerfile`

### Database (PostgreSQL)
- **Port**: 5432
- **Version**: PostgreSQL 17
- **Credentials**: Stored in cloud secret manager
- **Connection Pool**: 500-1000 max connections (prod)

## Monitoring Stack

### Prometheus
- **Retention**: 30 days
- **Storage**: 200 GB
- **Scrapes**: Application metrics, Postgres Exporter, Node Exporter
- **Alerts**: Configured to send to messaging app

### Grafana
- **Data Sources**: Prometheus, Loki, Cloud Provider (GCP Monitoring)
- **Dashboards**:
  - Kubernetes cluster metrics
  - Application logs
  - Database metrics (from Postgres Exporter)
  - Database metrics (from cloud provider)
- **Provisioning**: Automatic via Helm values

### Loki
- **Retention**: 1 year
- **Storage**: 400 GB
- **Collects**: Application logs, system logs

### Promtail / Grafana Alloy
- **Collects**: Logs from Kubernetes pods
- **Sends**: To Loki instance

## CI/CD Requirements

### GitLab CI Pipeline

**Steps:**
1. Run backend tests
2. Build Docker images (frontend, backend)
3. Push to shared container registry
4. Build Helm charts
5. Push Helm charts to OCI registry (optional)
6. Deploy to test automatically (on main branch)
7. Manual approval for prod deployment
8. Deploy to prod (only after successful test deployment)

**ArgoCD Integration:**
- Use `argocd app sync` in pipeline
- Provide feedback about deployment status
- Fail pipeline if ArgoCD sync fails

**Rollback:**
- Rollback capability to restore previous version
- Using ArgoCD or CI pipeline
- No code changes allowed (use git revert or ArgoCD rollback)

## Domain & DNS

### Domain Requirements
- **Root Domain**: example.com (register at registrar or cloud provider)
- **Public DNS Zones**:
  - `test-public.example.com`
  - `prod-public.example.com`
- **Private DNS Zones**:
  - `test-private.example.com`
  - `prod-private.example.com`

### DNS Records
- **Production Frontend**: `www.example.com` (root domain)
- **Test Frontend**: `frontend.test-public.example.com`
- **Test Backend**: `backend.test-public.example.com`
- **Database**: `db.test-private.example.com`, `db.prod-private.example.com`

### TLS Certificates
- Cloud provider certificate manager (GCP Certificate Manager / AWS ACM)
- Wildcard certificates optional (e.g., `*.test-private.example.com`)

## Terraform Structure

### Shared Account
- Container registry (Artifact Registry / ECR)
- Terraform state bucket
- Log storage bucket

### Test/Prod Accounts
- VPC with private subnets
- NAT Gateway
- Kubernetes cluster (GKE Standard / EKS Standard)
- Managed PostgreSQL database
- DNS zones (public and private)
- TLS certificates
- Security groups/firewall rules

**Important**: Use Terraform modules from community, don't create everything from scratch.

## Key Constraints & Requirements

### Must Have
- ✅ Separate accounts/projects for test, prod, and shared
- ✅ Kubernetes cluster in standard mode (NOT Autopilot/Auto Mode)
- ✅ Three node groups (monitoring, tools, main)
- ✅ Private nodes (no public IPs)
- ✅ HA for production (control plane and database)
- ✅ Separate Helm charts for frontend and backend
- ✅ App of apps pattern in ArgoCD
- ✅ External Secrets for database credentials
- ✅ External DNS for automatic DNS records
- ✅ Production frontend accessible at root domain (www.example.com)
- ✅ Manual approval for prod deployment
- ✅ Billing alerts configured

### Must NOT Have
- ❌ Secrets in Git repository
- ❌ Public IPs for control plane or nodes
- ❌ EKS Auto Mode or GKE Autopilot
- ❌ Terraform for Helm charts (except ArgoCD)
- ❌ Single Helm chart for frontend and backend

## Common Issues & Solutions

### Issue: Terraform State Conflicts
**Solution**: Use remote state in cloud storage bucket from day one

### Issue: Cost Overruns
**Solution**: Set up billing alerts immediately, review costs daily initially

### Issue: Kubernetes Complexity
**Solution**: Use community Terraform modules and Helm charts, keep it simple

### Issue: Secret Management
**Solution**: Use External Secrets from the start, never commit secrets

### Issue: DNS Configuration
**Solution**: Use External DNS for automatic record creation

## Files to Reference from Cloud Cartographer

If you need detailed information, refer to these files in the `cloud-cartographer` repository:

1. **`docs/infrastructure-specifications.md`** - Detailed sizing rationale
2. **`docs/migration-cost-analysis.md`** - Complete cost breakdown
3. **`docs/cloud-provider-comparison.md`** - Service mapping and pricing
4. **`docs/security-requirements.md`** - Security requirements
5. **`docs/risk-assessment-management-plan.md`** - Risk management
6. **`docker-compose.yml`** - Application structure reference
7. **`monitoring/`** - Monitoring configurations to adapt

## Quick Reference: GCP Services

- **Kubernetes**: GKE Standard (NOT Autopilot)
- **Database**: Cloud SQL for PostgreSQL
- **Container Registry**: Artifact Registry
- **Load Balancer**: HTTP(S) Load Balancer
- **DNS**: Cloud DNS
- **VPN**: Cloud VPN
- **Storage**: Cloud Storage Buckets
- **Secrets**: Secret Manager
- **Certificates**: Certificate Manager
- **Monitoring**: Cloud Monitoring (as Grafana data source)

## Quick Reference: AWS Services

- **Kubernetes**: EKS Standard (NOT Auto Mode)
- **Database**: RDS for PostgreSQL
- **Container Registry**: ECR (Elastic Container Registry)
- **Load Balancer**: ALB (Application Load Balancer)
- **DNS**: Route 53
- **VPN**: Client VPN or Site-to-Site VPN
- **Storage**: S3
- **Secrets**: Secrets Manager
- **Certificates**: Certificate Manager (ACM)
- **Monitoring**: CloudWatch (as Grafana data source)

## Implementation Priority

1. **Foundation** (Week 1)
   - Landing zone setup
   - Shared infrastructure

2. **Test Environment** (Week 2-3)
   - Infrastructure
   - ArgoCD installation
   - Monitoring stack
   - Application deployment

3. **CI/CD** (Week 3-4)
   - GitLab CI pipeline
   - ArgoCD integration

4. **Production** (Week 4-5)
   - Production infrastructure
   - Production deployment

5. **Security & Optimization** (Week 5-6)
   - VPN setup (optional)
   - Cost optimization

## Success Metrics

The project is successful when:
- ✅ Application is accessible in test and prod environments
- ✅ CI/CD pipeline automatically deploys to test
- ✅ Manual approval required for prod
- ✅ Monitoring dashboards show application metrics
- ✅ Billing alerts are configured and working
- ✅ All security requirements met
- ✅ Documentation explains architecture and decisions

## Final Notes

- **Keep it simple**: Use existing modules and charts, focus on understanding
- **Start with test**: Learn and iterate in test environment first
- **Monitor costs**: Set up billing alerts immediately
- **Document decisions**: Explain why in README
- **Iterate**: It's okay to rebuild and improve

Good luck! 🚀
