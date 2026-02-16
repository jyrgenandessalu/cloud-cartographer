# Voyager Project - Migration Plan & Handoff Guide

## Overview

This document provides a comprehensive migration plan for the **Voyager** project - the cloud migration implementation phase. It builds upon the cost analysis work completed in the **Cloud Cartographer** project and provides guidance for migrating the sample application to a cloud provider.

## Project Context

### What We Have (Cloud Cartographer)

The current project (`cloud-cartographer`) contains:

1. **Sample Application**
   - React frontend (port 3000)
   - Go backend using Fiber framework (port 8080)
   - PostgreSQL database (port 5432)
   - Full monitoring stack (Prometheus, Grafana, Loki, Promtail, Postgres Exporter)

2. **Analysis & Documentation**
   - Infrastructure specifications with sizing rationale
   - Cloud provider comparison (AWS vs GCP)
   - Migration cost analysis ($2,025-2,340/month)
   - Risk assessment and management plan
   - Baseline performance metrics
   - Load test results and bottleneck analysis

3. **Scripts & Tools**
   - Load testing scripts (`scripts/load-test.py`)
   - Metrics collection scripts (`scripts/collect-metrics.py`)
   - Docker Compose configuration

### What We Need to Build (Voyager)

1. **Cloud Infrastructure** (Terraform)
   - VPC, subnets, security groups
   - Kubernetes clusters (test & prod)
   - Managed PostgreSQL databases
   - Container registries
   - Load balancers, DNS zones
   - VPN infrastructure

2. **Application Deployment** (Helm Charts)
   - Frontend Helm chart
   - Backend Helm chart
   - Separate charts for independent deployment

3. **CI/CD Pipeline** (GitLab CI + ArgoCD)
   - Build and push Docker images
   - Build and push Helm charts
   - Automated deployment to test
   - Manual approval for prod

4. **Monitoring & Logging** (Helm Charts via ArgoCD)
   - Prometheus with alerting
   - Loki for log aggregation
   - Promtail/Grafana Alloy
   - Grafana with dashboards

5. **GitOps** (ArgoCD)
   - App of apps pattern
   - Environment-specific configurations

## Recommended Approach

### 1. Repository Structure

Create a new GitLab repository with this monorepo structure:

```
voyager/
├── argocd/
│   ├── test/
│   │   └── applications/
│   │       ├── templates/
│   │       │   ├── backend.yaml
│   │       │   ├── frontend.yaml
│   │       │   ├── prometheus.yaml
│   │       │   ├── loki.yaml
│   │       │   ├── grafana.yaml
│   │       │   ├── external-dns.yaml
│   │       │   └── external-secrets.yaml
│   │       ├── Chart.yaml
│   │       ├── values.yaml
│   │       ├── values-frontend.yaml
│   │       ├── values-backend.yaml
│   │       └── ...
│   └── prod/
│       └── applications/
│           └── (same structure)
├── sample-app/
│   ├── backend/
│   │   ├── cmd/
│   │   ├── packages/
│   │   ├── helm/
│   │   │   ├── Chart.yaml
│   │   │   ├── values.yaml
│   │   │   └── templates/
│   │   │       ├── deployment.yaml
│   │   │       ├── service.yaml
│   │   │       ├── ingress.yaml
│   │   │       └── ...
│   │   ├── Dockerfile
│   │   └── ...
│   └── frontend/
│       ├── src/
│       ├── config/
│       ├── helm/
│       │   ├── Chart.yaml
│       │   ├── values.yaml
│       │   └── templates/
│       │       ├── deployment.yaml
│       │       ├── service.yaml
│       │       ├── ingress.yaml
│       │       └── ...
│       ├── Dockerfile
│       └── ...
├── terraform/
│   ├── shared/
│   │   ├── main.tf
│   │   ├── container-registry.tf
│   │   ├── terraform-backend.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   ├── test/
│   │   ├── main.tf
│   │   ├── vpc.tf
│   │   ├── dns.tf
│   │   ├── gke.tf
│   │   ├── database.tf
│   │   ├── helm.tf (ArgoCD only)
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── prod/
│       └── (same structure as test)
├── .gitlab-ci.yml
└── README.md
```

### 2. Cloud Provider Selection

**Recommendation: GCP (Google Cloud Platform)**

**Rationale from Cost Analysis:**
- **13-16% cheaper** than AWS ($2,025/month vs $2,340/month)
- **Free GKE control plane** (saves $146/month vs AWS EKS)
- Better free tier coverage for test environment
- Simpler Kubernetes setup and management
- Good Terraform module ecosystem

**Alternative:** AWS is also viable and well-documented. Choose based on preference or existing knowledge.

### 3. Migration Strategy

#### Phase 1: Foundation (Week 1)
1. **Landing Zone Setup** (Manual/Console)
   - Create GCP organization (or AWS accounts)
   - Set up separate projects/accounts:
     - `voyager-shared` (container registry, GitLab if self-hosted)
     - `voyager-test` (test environment)
     - `voyager-prod` (production environment)
   - Configure IAM users with MFA
   - Set up billing alerts (25%, 50%, 75%, 100%)
   - Register domain name

2. **Shared Infrastructure** (Terraform)
   - Container registry (GCP Artifact Registry / AWS ECR)
   - Terraform state bucket
   - Log storage bucket

#### Phase 2: Test Environment (Week 2-3)
1. **Infrastructure** (Terraform)
   - VPC with private subnets
   - NAT Gateway
   - GKE cluster (standard mode, NOT Autopilot)
   - Three node pools:
     - `monitoring` (2 vCPU, 8 GB RAM) - for Prometheus, Grafana, Loki
     - `tools` (2 vCPU, 4 GB RAM) - for ArgoCD, External Secrets, External DNS
     - `main` (4 vCPU, 16 GB RAM) - for application pods
   - Managed PostgreSQL (non-HA for test)
   - Public and private DNS zones
   - TLS certificates
   - Security groups/firewall rules

2. **ArgoCD Installation** (Terraform Helm provider)
   - Install ArgoCD using Helm chart
   - Configure IAM permissions
   - Set up access (via jumphost or VPN)

3. **Monitoring Stack** (ArgoCD App of Apps)
   - Prometheus with Postgres Exporter
   - Loki
   - Promtail/Grafana Alloy
   - Grafana with dashboards

4. **Application Deployment** (ArgoCD)
   - Create Helm charts for frontend and backend
   - Deploy to test environment
   - Configure External Secrets for database credentials
   - Configure External DNS for automatic DNS records

#### Phase 3: CI/CD Setup (Week 3-4)
1. **GitLab CI Pipeline**
   - Build Docker images
   - Push to shared container registry
   - Build Helm charts
   - Push to OCI registry (optional)
   - Deploy to test automatically
   - Manual approval for prod

2. **ArgoCD Integration**
   - Create ArgoCD token for CI
   - Configure `argocd app sync` in pipeline
   - Add deployment status feedback

#### Phase 4: Production Environment (Week 4-5)
1. **Production Infrastructure** (Terraform)
   - Same structure as test, but:
     - HA control plane (multi-AZ)
     - HA database (multi-AZ)
     - Larger node pools
     - More nodes for HA

2. **Production Deployment** (ArgoCD)
   - Use same Helm charts with prod values
   - Configure root domain (www.example.com)
   - Set up production monitoring

#### Phase 5: Security & Optimization (Week 5-6)
1. **VPN Setup** (Optional Extra Requirement)
   - Set up VPN for private access
   - Configure private DNS zones
   - Use internal load balancers

2. **Cost Optimization**
   - Review billing alerts
   - Implement resource scheduling (test env shutdown)
   - Configure lifecycle policies
   - Set up automated cleanup

## What to Migrate from Cloud Cartographer

### ✅ Migrate These

1. **Application Source Code**
   - `frontend/` - Entire React application
   - `backend/` - Entire Go application
   - Dockerfiles (may need minor adjustments for cloud)

2. **Monitoring Configurations**
   - `monitoring/prometheus/prometheus.yml` - Adapt for Kubernetes
   - `monitoring/grafana/` - Dashboards and provisioning
   - `monitoring/loki/loki-config.yml` - Adapt for Kubernetes
   - `monitoring/promtail/promtail-config.yml` - Adapt for Kubernetes

3. **Load Testing Scripts**
   - `scripts/load-test.py` - Can be used to test cloud deployment
   - `scripts/collect-metrics.py` - May need adaptation for cloud metrics

4. **Documentation & Knowledge**
   - Infrastructure specifications (sizing decisions)
   - Cost analysis (for cost optimization)
   - Security requirements
   - Performance baselines

### ❌ Don't Migrate These

1. **Docker Compose Files**
   - Not needed in Kubernetes environment
   - Keep for local development reference

2. **Local Monitoring Stack**
   - Will be replaced by Kubernetes deployments
   - Keep configurations for reference

3. **Cost Analysis Documents**
   - Keep for reference, but not needed in new repo
   - Use knowledge for cost optimization

## Key Decisions & Rationale

### 1. Kubernetes Node Groups

**Decision:** Three separate node groups (monitoring, tools, main)

**Rationale:**
- **Resource Isolation**: Monitoring tools can be resource-intensive; separate them from application
- **Cost Optimization**: Use smaller instances for monitoring/tools, larger for application
- **Scaling**: Scale each independently based on workload
- **Security**: Different security policies per node group

**Sizing (from infrastructure specs):**
- **Monitoring**: 2 vCPU, 8 GB RAM (t3.large / e2-standard-2)
- **Tools**: 2 vCPU, 4 GB RAM (t3.medium / e2-medium)
- **Main**: 4 vCPU, 16 GB RAM (t3.xlarge / e2-standard-4)

### 2. Helm Chart Structure

**Decision:** Separate Helm charts for frontend and backend

**Rationale:**
- **Independent Deployment**: Deploy frontend and backend separately
- **Versioning**: Different release cycles
- **Scaling**: Scale independently
- **Rollback**: Rollback one without affecting the other

### 3. App of Apps Pattern

**Decision:** Use ArgoCD app of apps pattern

**Rationale:**
- **Centralized Management**: Manage all applications from one place
- **Consistency**: Same pattern for all environments
- **Scalability**: Easy to add new applications
- **Best Practice**: Recommended ArgoCD pattern

### 4. External Secrets

**Decision:** Use External Secrets Operator

**Rationale:**
- **Security**: No secrets in Git repository
- **Integration**: Works with cloud provider secret managers
- **Rotation**: Supports secret rotation
- **Compliance**: Meets security requirements

### 5. External DNS

**Decision:** Use External DNS for automatic DNS record creation

**Rationale:**
- **Automation**: No manual DNS record management
- **GitOps**: DNS changes tracked in Git
- **Consistency**: Same DNS setup across environments
- **Time-saving**: Automatic record creation/cleanup

## Infrastructure Specifications (From Cloud Cartographer)

### Production Environment

**Kubernetes Cluster:**
- **Control Plane**: HA (multi-AZ)
- **Node Pools**:
  - Monitoring: 2-3 nodes (2 vCPU, 8 GB RAM each)
  - Tools: 2 nodes (2 vCPU, 4 GB RAM each)
  - Main: 4-10 nodes (4 vCPU, 16 GB RAM each) - autoscaling

**Database:**
- **Instance**: db.r5.2xlarge (AWS) / n1-standard-8 (GCP)
- **Storage**: 200 GB initial, auto-scaling to 500 GB
- **HA**: Multi-AZ deployment
- **Backups**: 30 daily backups, 7 days point-in-time recovery

**Storage:**
- **Logs**: 400 GB (1-year retention)
- **Metrics**: 200 GB (30-day retention)
- **Backups**: 500 GB (30 daily backups)

### Test Environment

**Kubernetes Cluster:**
- **Control Plane**: Single-AZ (non-HA)
- **Node Pools**:
  - Monitoring: 1-2 nodes (2 vCPU, 8 GB RAM each)
  - Tools: 1 node (2 vCPU, 4 GB RAM each)
  - Main: 2-4 nodes (4 vCPU, 16 GB RAM each)

**Database:**
- **Instance**: db.t3.medium (AWS) / n1-standard-1 (GCP)
- **Storage**: 50 GB initial
- **HA**: No (single instance)
- **Backups**: 7 daily backups, 1 day point-in-time recovery

## Cost Optimization Strategies

### From Risk Assessment Plan

1. **Free Tier Maximization**
   - GCP: ~$151/month in free tier (including free GKE)
   - Use free tier for test environment where possible

2. **Resource Scheduling**
   - Shutdown test environment outside business hours
   - Saves ~$120-180/month

3. **Automated Cleanup**
   - Old snapshots, unused resources
   - Saves ~$86-162/month

4. **Reserved/Committed Use**
   - 30-60% discount on compute
   - Use for production environment

5. **Lifecycle Policies**
   - Log retention policies
   - Backup retention policies
   - Container registry cleanup

## Security Considerations

### From Security Requirements Document

1. **IAM**
   - Separate admin user (not root)
   - MFA for all users
   - Least privilege principle
   - Service accounts for applications

2. **Network Security**
   - Private nodes (no public IPs)
   - Security groups/firewall rules
   - VPN for private access
   - Internal load balancers (except prod frontend/backend)

3. **Secrets Management**
   - Cloud provider secret manager
   - External Secrets Operator
   - No secrets in Git

4. **Encryption**
   - TLS for all traffic
   - Encryption at rest
   - Database encryption

## Testing & Validation

### Pre-Migration Testing
1. **Load Testing**: Use `scripts/load-test.py` to test cloud deployment
2. **Security Testing**: Verify no public access except prod frontend/backend
3. **Cost Validation**: Monitor costs against projections

### Post-Migration Testing
1. **Smoke Tests**: Verify all services are accessible
2. **Performance Tests**: Compare cloud performance to local baseline
3. **Cost Review**: Verify actual costs match projections

## Common Pitfalls & Solutions

### 1. Terraform State Management
**Problem**: State file conflicts, lost state
**Solution**: Use remote state in cloud storage bucket from day one

### 2. Cost Overruns
**Problem**: Unexpected costs
**Solution**: Set up billing alerts immediately, review daily initially

### 3. Kubernetes Complexity
**Problem**: Over-engineering
**Solution**: Use community Terraform modules and Helm charts, keep it simple

### 4. Secret Management
**Problem**: Secrets in Git
**Solution**: Use External Secrets from the start, never commit secrets

### 5. DNS Configuration
**Problem**: Manual DNS record management
**Solution**: Use External DNS for automatic record creation

## Next Steps for Implementation

1. **Create New GitLab Repository**
   - Set up monorepo structure
   - Initialize Git with proper .gitignore

2. **Set Up Cloud Accounts**
   - Create GCP projects / AWS accounts
   - Configure IAM and billing alerts
   - Register domain name

3. **Start with Shared Infrastructure**
   - Container registry
   - Terraform state bucket
   - Log storage bucket

4. **Build Test Environment First**
   - Use test environment to learn and iterate
   - Validate all components before building prod

5. **Create Helm Charts**
   - Start with simple charts
   - Iterate and improve
   - Use community charts as reference

6. **Set Up CI/CD**
   - Start with basic pipeline
   - Add ArgoCD integration
   - Add manual approval for prod

7. **Deploy Production**
   - Use same patterns as test
   - Enable HA features
   - Configure production monitoring

## Resources & References

### Documentation from Cloud Cartographer
- **Infrastructure Specs**: `docs/infrastructure-specifications.md`
- **Cost Analysis**: `docs/migration-cost-analysis.md`
- **Provider Comparison**: `docs/cloud-provider-comparison.md`
- **Security Requirements**: `docs/security-requirements.md`
- **Risk Management**: `docs/risk-assessment-management-plan.md`

### External Resources
- **Terraform Modules**: 
  - GCP: https://github.com/terraform-google-modules
  - AWS: https://github.com/terraform-aws-modules
- **Helm Charts**:
  - Prometheus: https://github.com/prometheus-community/helm-charts
  - Grafana: https://github.com/grafana/helm-charts
  - ArgoCD: https://github.com/argoproj/argo-helm
- **Official Docs**:
  - GCP: https://cloud.google.com/docs
  - AWS: https://docs.aws.amazon.com/
  - Terraform: https://www.terraform.io/docs
  - Helm: https://helm.sh/docs
  - ArgoCD: https://argo-cd.readthedocs.io/

## Success Criteria

By the end of the Voyager project, you should have:

1. ✅ **Fully functional cloud infrastructure** running the sample application
2. ✅ **Two environments** (test and prod) with proper separation
3. ✅ **CI/CD pipeline** that automatically deploys to test and requires approval for prod
4. ✅ **Monitoring and logging** with Grafana dashboards showing application metrics
5. ✅ **Cost-optimized** infrastructure with billing alerts and resource management
6. ✅ **Secure** infrastructure following best practices (IAM, secrets, encryption)
7. ✅ **Documentation** explaining architecture, setup, and design decisions

## Final Notes

- **Don't overcomplicate**: Use existing modules and charts, focus on understanding the process
- **Start small**: Begin with test environment, learn, then scale to prod
- **Monitor costs**: Set up billing alerts immediately and review regularly
- **Iterate**: It's okay to rebuild and improve - that's part of the learning process
- **Document decisions**: Explain why you made each choice in your README

Good luck with your cloud migration! 🚀
