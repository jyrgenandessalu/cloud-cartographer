# Cloud Provider Comparison Document

**Project**: Cloud Cartographer  

## Executive Summary

This document compares **Amazon Web Services (AWS)** and **Google Cloud Platform (GCP)** for migrating the Cloud Cartographer application. Both providers offer comprehensive Kubernetes services, managed databases, and the required infrastructure components. This comparison includes service mapping, free tier analysis, pricing models, and supplementary costs.

### Provider Selection

**Selected Providers**: AWS and GCP

**Reasoning:**
1. **Market Leadership**: AWS and GCP are two of the three largest cloud providers by market share
2. **Kubernetes Support**: Both offer mature, standard Kubernetes services (EKS and GKE Standard)
3. **Managed Services**: Both provide managed PostgreSQL, container registries, and comprehensive monitoring capabilities
4. **Pricing Transparency**: Both have detailed pricing calculators and documentation
5. **Feature Parity**: Both support all required infrastructure components (load balancers, DNS, VPN, etc.)

**Azure Consideration**: Azure was not selected due to focus on AWS and GCP, but Azure Kubernetes Service (AKS) would be a viable alternative.

---

## Service Mapping

### 1. Kubernetes Services

#### AWS: Amazon EKS (Elastic Kubernetes Service)
- **Service**: EKS Standard (NOT EKS Fargate or EKS Auto Mode)
- **Control Plane**: Managed Kubernetes control plane
- **Node Groups**: EC2 instances (self-managed or managed node groups)
- **Pricing**: 
  - Control plane: $0.10 per hour (~$73/month)
  - Nodes: EC2 instance pricing (separate)
- **Features**:
  - Multi-AZ support
  - VPC CNI for pod networking
  - Integration with AWS services (IAM, ECR, etc.)
- **Documentation**: [AWS EKS Pricing](https://aws.amazon.com/eks/pricing/)

#### GCP: Google Kubernetes Engine (GKE) Standard
- **Service**: GKE Standard (NOT GKE Autopilot)
- **Control Plane**: Managed Kubernetes control plane
- **Node Pools**: Compute Engine instances
- **Pricing**:
  - Control plane: Free (included)
  - Nodes: Compute Engine instance pricing (separate)
- **Features**:
  - Multi-region support
  - Native GKE networking
  - Integration with GCP services (IAM, Artifact Registry, etc.)
- **Documentation**: [GCP GKE Pricing](https://cloud.google.com/kubernetes-engine/pricing)

**Comparison**:
- **Cost**: GCP has advantage (free control plane vs $73/month for AWS)
- **Features**: Both support all required features
- **Ease of Use**: GCP GKE is often considered easier to set up
- **Integration**: Both integrate well with their respective ecosystems

### 2. Compute (Node Instances)

#### AWS: EC2 Instances
- **Instance Types**:
  - Monitoring: `t3.medium` (2 vCPU, 4 GB RAM) or `t3.large` (2 vCPU, 8 GB RAM)
  - Tools: `t3.small` (2 vCPU, 2 GB RAM) or `t3.medium`
  - Application: `t3.large` (2 vCPU, 8 GB RAM) or `t3.xlarge` (4 vCPU, 16 GB RAM)
- **Pricing Models**:
  - On-Demand: Pay per hour
  - Reserved Instances: 1-3 year commitments (30-60% discount)
  - Spot Instances: Up to 90% discount (interruptible)
- **Documentation**: [AWS EC2 Pricing](https://aws.amazon.com/ec2/pricing/)

#### GCP: Compute Engine Instances
- **Instance Types**:
  - Monitoring: `e2-medium` (2 vCPU, 4 GB RAM) or `e2-standard-2` (2 vCPU, 8 GB RAM)
  - Tools: `e2-small` (2 vCPU, 2 GB RAM) or `e2-medium`
  - Application: `e2-standard-4` (4 vCPU, 16 GB RAM) or `e2-standard-8` (8 vCPU, 32 GB RAM)
- **Pricing Models**:
  - On-Demand: Pay per second (minimum 1 minute)
  - Committed Use Discounts: 1-3 year commitments (20-57% discount)
  - Preemptible VMs: Up to 80% discount (interruptible)
- **Documentation**: [GCP Compute Engine Pricing](https://cloud.google.com/compute/pricing)

**Comparison**:
- **Pricing**: Similar, but GCP charges per second (more granular)
- **Instance Types**: Both offer similar instance families
- **Discounts**: AWS Reserved Instances may offer deeper discounts, but GCP committed use is more flexible

### 3. Managed Database (PostgreSQL)

#### AWS: Amazon RDS for PostgreSQL
- **Service**: RDS PostgreSQL
- **Instance Types**:
  - Production: `db.r5.2xlarge` (8 vCPU, 32 GB RAM)
  - Test: `db.t3.medium` (2 vCPU, 4 GB RAM)
- **Features**:
  - Multi-AZ deployment (HA)
  - Automated backups
  - Point-in-time recovery (PITR)
  - Read replicas
- **Storage**: 
  - gp3 SSD: $0.115 per GB/month
  - IOPS: 3,000 baseline, up to 16,000
- **Pricing**:
  - Production: ~$500-800/month (instance + storage)
  - Test: ~$50-100/month
- **Documentation**: [AWS RDS Pricing](https://aws.amazon.com/rds/postgresql/pricing/)

#### GCP: Cloud SQL for PostgreSQL
- **Service**: Cloud SQL PostgreSQL
- **Instance Types**:
  - Production: `db-custom-8-32768` (8 vCPU, 32 GB RAM)
  - Test: `db-f1-micro` (1 vCPU, 0.6 GB RAM) or `db-g1-small` (1 vCPU, 1.7 GB RAM)
- **Features**:
  - Regional HA (High Availability)
  - Automated backups
  - Point-in-time recovery
  - Read replicas
- **Storage**:
  - SSD: $0.17 per GB/month
  - IOPS: Included (up to 15,000)
- **Pricing**:
  - Production: ~$600-900/month (instance + storage)
  - Test: ~$10-50/month
- **Documentation**: [GCP Cloud SQL Pricing](https://cloud.google.com/sql/pricing)

**Comparison**:
- **Cost**: AWS RDS slightly cheaper for storage, GCP may be cheaper for test environment
- **Features**: Both support all required features (HA, backups, PITR)
- **Performance**: Similar performance characteristics

### 4. Container Registry

#### AWS: Amazon ECR (Elastic Container Registry)
- **Service**: ECR
- **Storage**: $0.10 per GB/month
- **Data Transfer**: 
  - Ingress: Free
  - Egress: Standard data transfer pricing
- **Features**:
  - Image scanning
  - Lifecycle policies
  - IAM integration
- **Documentation**: [AWS ECR Pricing](https://aws.amazon.com/ecr/pricing/)

#### GCP: Artifact Registry
- **Service**: Artifact Registry
- **Storage**: $0.10 per GB/month
- **Data Transfer**:
  - Ingress: Free
  - Egress: Standard data transfer pricing
- **Features**:
  - Image scanning
  - Lifecycle policies
  - IAM integration
- **Documentation**: [GCP Artifact Registry Pricing](https://cloud.google.com/artifact-registry/pricing)

**Comparison**:
- **Cost**: Identical pricing
- **Features**: Feature parity

### 5. Load Balancers

#### AWS: Application Load Balancer (ALB)
- **Type**: Application Load Balancer
- **Pricing**:
  - $0.0225 per ALB-hour (~$16/month)
  - $0.008 per LCU-hour (varies by usage)
  - Estimated: ~$20-50/month per ALB
- **Features**:
  - HTTP/HTTPS termination
  - SSL/TLS certificates (ACM)
  - Health checks
  - Path-based routing
- **Documentation**: [AWS ALB Pricing](https://aws.amazon.com/elasticloadbalancing/pricing/)

#### GCP: Cloud Load Balancing
- **Type**: HTTP(S) Load Balancer
- **Pricing**:
  - $0.025 per hour (~$18/month)
  - $0.008 per GB processed
  - Estimated: ~$20-60/month per load balancer
- **Features**:
  - HTTP/HTTPS termination
  - SSL/TLS certificates (Google-managed)
  - Health checks
  - Global load balancing
- **Documentation**: [GCP Load Balancing Pricing](https://cloud.google.com/load-balancing/pricing)

**Comparison**:
- **Cost**: Similar pricing, depends on traffic volume
- **Features**: GCP offers global load balancing, AWS is regional

### 6. DNS Services

#### AWS: Route 53
- **Service**: Route 53
- **Hosted Zones**:
  - Public: $0.50 per hosted zone/month
  - Private: $0.50 per hosted zone/month
- **Queries**:
  - First 1 billion: $0.40 per million queries
  - Additional: $0.20 per million queries
- **Estimated**: ~$1-5/month (for typical usage)
- **Documentation**: [AWS Route 53 Pricing](https://aws.amazon.com/route53/pricing/)

#### GCP: Cloud DNS
- **Service**: Cloud DNS
- **Managed Zones**:
  - Public: $0.20 per zone/month
  - Private: $0.20 per zone/month
- **Queries**:
  - First 1 billion: $0.20 per million queries
  - Additional: $0.20 per million queries
- **Estimated**: ~$0.50-3/month (for typical usage)
- **Documentation**: [GCP Cloud DNS Pricing](https://cloud.google.com/dns/pricing)

**Comparison**:
- **Cost**: GCP is cheaper for zones and queries
- **Features**: Both support public and private zones

### 7. VPN Services

#### AWS: Client VPN
- **Service**: AWS Client VPN
- **Pricing**:
  - $0.10 per hour (~$73/month)
  - $0.05 per GB data transfer
- **Features**:
  - Managed VPN service
  - Certificate-based authentication
  - Active Directory integration
- **Documentation**: [AWS Client VPN Pricing](https://aws.amazon.com/vpn/pricing/)

#### GCP: Cloud VPN
- **Service**: Cloud VPN
- **Pricing**:
  - $0.05 per hour (~$36/month)
  - $0.05 per GB data transfer
- **Features**:
  - Managed VPN service
  - IAM-based authentication
- **Documentation**: [GCP Cloud VPN Pricing](https://cloud.google.com/network-connectivity/docs/vpn/pricing)

**Alternative**: Self-managed Wireguard (both providers)
- **Cost**: EC2/Compute Engine instance cost (~$10-20/month)
- **Pros**: Lower cost, more control
- **Cons**: Requires management

**Comparison**:
- **Cost**: GCP Cloud VPN is cheaper
- **Features**: AWS Client VPN has more features (AD integration)
- **Alternative**: Self-managed Wireguard is cheapest option

### 8. Storage Services

#### AWS: S3 (Simple Storage Service)
- **Service**: S3
- **Storage Classes**:
  - Standard: $0.023 per GB/month
  - Standard-IA: $0.0125 per GB/month (infrequent access)
  - Glacier: $0.004 per GB/month (archive)
- **Features**:
  - Lifecycle policies
  - Encryption
  - Versioning
- **Use Cases**: Logs, backups, artifacts
- **Documentation**: [AWS S3 Pricing](https://aws.amazon.com/s3/pricing/)

#### GCP: Cloud Storage
- **Service**: Cloud Storage
- **Storage Classes**:
  - Standard: $0.020 per GB/month
  - Nearline: $0.010 per GB/month (infrequent access)
  - Coldline: $0.004 per GB/month (archive)
- **Features**:
  - Lifecycle policies
  - Encryption
  - Versioning
- **Use Cases**: Logs, backups, artifacts
- **Documentation**: [GCP Cloud Storage Pricing](https://cloud.google.com/storage/pricing)

**Comparison**:
- **Cost**: GCP is slightly cheaper for standard storage
- **Features**: Feature parity

### 9. Networking (VPC, NAT Gateway)

#### AWS: VPC and NAT Gateway
- **VPC**: Free
- **NAT Gateway**:
  - $0.045 per hour (~$33/month)
  - $0.045 per GB data processed
- **Internet Gateway**: Free
- **Estimated**: ~$33-100/month per NAT Gateway (depending on traffic)
- **Documentation**: [AWS NAT Gateway Pricing](https://aws.amazon.com/vpc/pricing/)

#### GCP: VPC and Cloud NAT
- **VPC**: Free
- **Cloud NAT**:
  - $0.045 per hour (~$33/month)
  - $0.045 per GB data processed
- **Internet Gateway**: Free
- **Estimated**: ~$33-100/month per Cloud NAT (depending on traffic)
- **Documentation**: [GCP Cloud NAT Pricing](https://cloud.google.com/nat/pricing)

**Comparison**:
- **Cost**: Identical pricing
- **Features**: Similar functionality

### 10. Monitoring (Self-Managed)

**Note**: Project requirements specify self-managed monitoring (NOT managed services like Amazon Managed Grafana/Prometheus)

#### AWS: EC2 Instances for Monitoring Stack
- **Infrastructure**: EC2 instances in monitoring node group
- **Storage**: EBS volumes for Prometheus, S3 for Loki logs
- **Cost**: Included in compute costs

#### GCP: Compute Engine Instances for Monitoring Stack
- **Infrastructure**: Compute Engine instances in monitoring node pool
- **Storage**: Persistent Disks for Prometheus, Cloud Storage for Loki logs
- **Cost**: Included in compute costs

**Comparison**:
- **Cost**: Same (included in compute)
- **Features**: Both support self-managed monitoring

---

## Free Tier Analysis

### AWS Free Tier

#### Always Free (No Expiration)
- **EC2**: 750 hours/month of t2.micro or t3.micro (1 vCPU, 1 GB RAM)
- **S3**: 5 GB standard storage, 20,000 GET requests, 2,000 PUT requests
- **EBS**: 30 GB general purpose SSD storage
- **Data Transfer**: 100 GB out to internet per month
- **Route 53**: Not included in free tier

#### 12-Month Free Trial
- **RDS**: 750 hours/month of db.t2.micro or db.t3.micro (20 GB storage)
- **ECR**: 500 MB storage per month
- **ALB**: Not included in free tier

#### Limitations
- **EKS**: Control plane ($73/month) not included in free tier
- **RDS**: Free tier only for first 12 months
- **Instance Types**: Limited to micro instances (insufficient for production)

**What Can Use Free Tier:**
- **Test Environment**: 
  - EC2 t3.micro instances (limited, may need to pay for larger instances)
  - S3 for logs/backups (5 GB free)
  - RDS db.t3.micro (first 12 months only)
- **Production**: Cannot use free tier (requires larger instances)

**Free Tier Coverage Estimate:**
- **Test Environment**: ~20-30% of costs covered (first 12 months)
- **Production**: 0% (no free tier applicable)

**Documentation**: [AWS Free Tier](https://aws.amazon.com/free/)

### GCP Free Tier

#### Always Free (No Expiration)
- **Compute Engine**: 1 e2-micro instance per month (1 vCPU, 1 GB RAM) in selected regions
- **Cloud Storage**: 5 GB standard storage, 5,000 Class A operations, 50,000 Class B operations
- **Cloud SQL**: Not included in always free tier
- **Data Transfer**: 1 GB out to internet per month (after first 1 GB free per month)

#### $300 Free Credit (90 Days)
- **All Services**: $300 credit to use within 90 days
- **Can be used for**: Any GCP service
- **After 90 days**: Pay-as-you-go pricing applies

#### Limitations
- **GKE**: Control plane is free (advantage over AWS)
- **Compute Engine**: Only e2-micro in free tier (insufficient for production)
- **Cloud SQL**: Not in always free tier

**What Can Use Free Tier:**
- **Test Environment**:
  - GKE control plane (free, advantage)
  - e2-micro instances (limited, may need to pay for larger instances)
  - Cloud Storage for logs/backups (5 GB free)
  - $300 credit for first 90 days
- **Production**: Cannot use free tier (requires larger instances)

**Free Tier Coverage Estimate:**
- **Test Environment**: ~30-40% of costs covered (GKE control plane free is significant)
- **Production**: 0% (no free tier applicable)

**Documentation**: [GCP Free Tier](https://cloud.google.com/free)

### Free Tier Comparison

| Component | AWS Free Tier | GCP Free Tier | Winner |
|-----------|---------------|---------------|--------|
| **Kubernetes Control Plane** | $73/month (not free) | Free | GCP |
| **Compute Instances** | 750 hours t3.micro | 1 e2-micro/month | AWS (more hours) |
| **Database** | 750 hours db.t3.micro (12 months) | Not in always free | AWS (limited time) |
| **Storage** | 5 GB S3 | 5 GB Cloud Storage | Tie |
| **Container Registry** | 500 MB ECR (12 months) | Not specified | AWS (limited time) |
| **Data Transfer** | 100 GB/month | 1 GB/month | AWS |
| **Overall** | Better for first 12 months | Better long-term (free GKE) | **GCP** (long-term) |

**Key Insight**: GCP's free GKE control plane ($73/month savings) is a significant advantage for test environments.

---

## Pricing Model Comparison

### On-Demand Pricing

#### AWS On-Demand
- **Model**: Pay per hour (billed per second after first minute)
- **Flexibility**: No commitment, can start/stop anytime
- **Use Case**: Development, testing, unpredictable workloads
- **Example**: t3.large (2 vCPU, 8 GB RAM) = ~$0.0832/hour = ~$61/month

#### GCP On-Demand
- **Model**: Pay per second (minimum 1 minute)
- **Flexibility**: No commitment, can start/stop anytime
- **Use Case**: Development, testing, unpredictable workloads
- **Example**: e2-standard-2 (2 vCPU, 8 GB RAM) = ~$0.067/hour = ~$49/month

**Comparison**: GCP is generally 10-20% cheaper for on-demand instances.

### Reserved Instances / Committed Use Discounts

#### AWS Reserved Instances
- **Terms**: 1 year or 3 years
- **Payment Options**: All upfront, partial upfront, no upfront
- **Discounts**: 
  - 1 year: 30-40% discount
  - 3 years: 50-60% discount
- **Flexibility**: Can exchange or sell (with limitations)
- **Use Case**: Predictable, steady-state workloads

#### GCP Committed Use Discounts
- **Terms**: 1 year or 3 years
- **Payment Options**: Monthly payments
- **Discounts**:
  - 1 year: 20-30% discount
  - 3 years: 40-57% discount
- **Flexibility**: More flexible (can change machine types)
- **Use Case**: Predictable, steady-state workloads

**Comparison**: 
- **Discounts**: AWS offers deeper discounts (especially 3-year)
- **Flexibility**: GCP is more flexible (can change instance types)
- **Recommendation**: AWS for maximum savings, GCP for flexibility

### Spot / Preemptible Instances

#### AWS Spot Instances
- **Discount**: Up to 90% off on-demand
- **Interruption**: Can be interrupted with 2-minute warning
- **Use Case**: Fault-tolerant, flexible workloads
- **Availability**: Varies by instance type and region

#### GCP Preemptible VMs
- **Discount**: Up to 80% off on-demand
- **Interruption**: Can be interrupted with 30-second warning
- **Use Case**: Fault-tolerant, flexible workloads
- **Availability**: Generally more available than AWS Spot

**Comparison**:
- **Discount**: AWS offers higher discounts
- **Interruption**: GCP gives less warning (30s vs 2min)
- **Availability**: GCP preemptible is generally more reliable
- **Recommendation**: GCP for test environments, AWS for maximum savings

### Pricing Model Trade-offs Analysis

Understanding the trade-offs between different pricing models is crucial for cost optimization. Each model offers different benefits and drawbacks:

#### On-Demand Pricing Trade-offs

**Benefits**:
- **Maximum Flexibility**: No commitment, can start/stop anytime
- **No Upfront Costs**: Pay only for what you use
- **Perfect for Variable Workloads**: Ideal for unpredictable traffic patterns
- **Easy Scaling**: Scale up/down without financial penalties
- **No Risk**: No long-term commitment if requirements change

**Drawbacks**:
- **Highest Cost**: Most expensive option (no discounts)
- **Unpredictable Costs**: Hard to budget accurately
- **No Cost Savings**: Miss out on 30-60% savings from reserved instances

**Best For**: Development, testing, unpredictable workloads, short-term projects, initial deployment

**Our Use Case**: Test environment benefits from on-demand flexibility for development and testing iterations.

#### Reserved Instances / Committed Use Trade-offs

**Benefits**:
- **Significant Cost Savings**: 30-60% discount vs on-demand
- **Predictable Costs**: Fixed monthly costs for budgeting
- **Capacity Reservation**: Guaranteed capacity when needed
- **Long-term Planning**: Better for stable, predictable workloads

**Drawbacks**:
- **Long-term Commitment**: 1-3 year commitment required
- **Reduced Flexibility**: Hard to change instance types or sizes
- **Upfront Costs**: May require upfront payment (AWS)
- **Risk of Over-provisioning**: If workload decreases, still pay for reserved capacity
- **Limited Exchange Options**: AWS allows exchange but with limitations

**Best For**: Production workloads, stable traffic patterns, predictable resource needs, long-term projects

**Our Use Case**: Production environment benefits from reserved instances for database and steady-state compute (saves $640/month on AWS, $595/month on GCP).

#### Spot / Preemptible Instances Trade-offs

**Benefits**:
- **Maximum Cost Savings**: 80-90% discount vs on-demand
- **High Availability (with proper design)**: Can work if application is fault-tolerant
- **Perfect for Batch Jobs**: Ideal for non-critical, interruptible workloads

**Drawbacks**:
- **Interruption Risk**: Can be terminated with short notice (30s-2min)
- **Not Suitable for Critical Workloads**: Database, stateful services cannot use spot
- **Availability Uncertainty**: May not be available when needed
- **Complexity**: Requires fault-tolerant application design
- **Potential Data Loss**: If not properly designed, interruptions can cause issues

**Best For**: Batch processing, CI/CD runners, test environments, fault-tolerant workloads, data processing

**Our Use Case**: Test environment can use preemptible instances for non-critical workloads (saves ~$50-100/month), but production requires on-demand or reserved for stability.

#### Trade-off Decision Matrix

| Factor | On-Demand | Reserved/Committed | Spot/Preemptible |
|--------|-----------|-------------------|------------------|
| **Cost** | Highest | Medium (30-60% off) | Lowest (80-90% off) |
| **Flexibility** | Highest | Low | Medium |
| **Stability** | Highest | Highest | Lowest |
| **Commitment** | None | 1-3 years | None |
| **Best For** | Variable workloads | Stable workloads | Fault-tolerant workloads |
| **Risk** | Low (cost) | Medium (commitment) | High (interruption) |

#### Our Pricing Model Strategy

**Production Environment**:
- **Database**: Reserved Instances (1-3 year) - Stability and cost savings critical
- **Application Nodes**: Reserved Instances (1 year) - Stable traffic patterns
- **Monitoring Nodes**: On-demand or Reserved - Moderate traffic, need stability
- **Load Balancers**: On-demand - Pay-per-use, no commitment needed

**Test Environment**:
- **Database**: On-demand - Flexibility for testing different configurations
- **Application Nodes**: On-demand or Preemptible - Flexibility and cost savings
- **Monitoring Nodes**: On-demand - Low cost, flexibility
- **Load Balancers**: On-demand - Minimal usage

**Rationale**: Production prioritizes stability and cost savings (reserved instances), while test environment prioritizes flexibility (on-demand) with optional cost savings (preemptible for non-critical workloads).

### Pricing Model Recommendations

#### Test Environment
- **Primary**: On-demand (flexibility for development)
- **Secondary**: Preemptible/Spot for non-critical workloads
- **Database**: On-demand (stability required)

#### Production Environment
- **Primary**: Reserved Instances / Committed Use (1-3 year terms)
- **Secondary**: On-demand for autoscaling overflow
- **Database**: Reserved Instances / Committed Use (stability and savings)
- **Monitoring**: On-demand or Reserved (depending on stability needs)

---

## Supplementary Costs

### Data Transfer Costs

#### AWS Data Transfer
- **Ingress (Inbound)**: Free
- **Egress (Outbound)**:
  - First 100 GB/month: Free (always free tier)
  - Next 9.9 TB: $0.09 per GB
  - Next 40 TB: $0.085 per GB
  - Next 100 TB: $0.07 per GB
- **Inter-Region**: $0.02 per GB
- **Inter-AZ**: $0.01 per GB (first 1 GB free per AZ pair)

**Estimated Monthly Costs:**
- **User Traffic**: ~10-50 GB/month = $0-4.50/month
- **Image Pulls**: ~50-200 GB/month = $4.50-18/month
- **Backups**: ~100-500 GB/month = $9-45/month
- **Total**: ~$13-67/month

**Documentation**: [AWS Data Transfer Pricing](https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer)

#### GCP Data Transfer
- **Ingress (Inbound)**: Free
- **Egress (Outbound)**:
  - First 1 GB/month: Free
  - Next 9.999 TB: $0.12 per GB
  - Next 40 TB: $0.11 per GB
  - Next 100 TB: $0.08 per GB
- **Inter-Region**: $0.01-0.02 per GB
- **Inter-Zone**: Free (within same region)

**Estimated Monthly Costs:**
- **User Traffic**: ~10-50 GB/month = $1.08-5.88/month
- **Image Pulls**: ~50-200 GB/month = $5.88-23.88/month
- **Backups**: ~100-500 GB/month = $11.88-59.88/month
- **Total**: ~$18-89/month

**Documentation**: [GCP Data Transfer Pricing](https://cloud.google.com/vpc/network-pricing)

**Comparison**: AWS is generally cheaper for data transfer, especially at higher volumes.

### Storage Costs Beyond Base Allocation

#### Backup Storage

**AWS S3 (Standard-IA for backups):**
- **Production Backups**: 3 TB × $0.0125/GB = $37.50/month
- **Test Backups**: 350 GB × $0.0125/GB = $4.38/month
- **Total**: ~$42/month

**GCP Cloud Storage (Nearline for backups):**
- **Production Backups**: 3 TB × $0.010/GB = $30/month
- **Test Backups**: 350 GB × $0.010/GB = $3.50/month
- **Total**: ~$33.50/month

**Comparison**: GCP is cheaper for backup storage.

#### Log Storage (1-Year Retention)

**AWS S3 (Standard):**
- **Production**: 200 GB × $0.023/GB = $4.60/month
- **Test**: 50 GB × $0.023/GB = $1.15/month
- **Total**: ~$5.75/month

**GCP Cloud Storage (Standard):**
- **Production**: 200 GB × $0.020/GB = $4.00/month
- **Test**: 50 GB × $0.020/GB = $1.00/month
- **Total**: ~$5.00/month

**Comparison**: GCP is slightly cheaper.

#### Metrics Storage (30-Day Retention)

**AWS EBS (gp3):**
- **Production**: 10 GB × $0.115/GB = $1.15/month
- **Test**: 5 GB × $0.115/GB = $0.58/month
- **Total**: ~$1.73/month

**GCP Persistent Disk (pd-ssd):**
- **Production**: 10 GB × $0.17/GB = $1.70/month
- **Test**: 5 GB × $0.17/GB = $0.85/month
- **Total**: ~$2.55/month

**Comparison**: AWS is cheaper for metrics storage (EBS vs Persistent Disk).

### API Calls and Request Pricing

#### AWS API Calls
- **EC2 API**: Free (first 1 million requests/month)
- **S3 Requests**: 
  - PUT: $0.005 per 1,000 requests
  - GET: $0.0004 per 1,000 requests
- **RDS API**: Free
- **Estimated**: < $1/month (for typical usage)

#### GCP API Calls
- **Compute Engine API**: Free (first 5 million requests/month)
- **Cloud Storage Operations**:
  - Class A: $0.05 per 10,000 operations
  - Class B: $0.004 per 10,000 operations
- **Cloud SQL API**: Free
- **Estimated**: < $1/month (for typical usage)

**Comparison**: Both are essentially free for typical usage.

### IP Address Charges

#### AWS
- **Elastic IP**: Free when attached to running instance
- **Unattached Elastic IP**: $0.005 per hour (~$3.65/month)
- **Estimated**: $0/month (if properly managed)

#### GCP
- **Static IP**: Free when attached to running instance
- **Unattached Static IP**: $0.004 per hour (~$2.92/month)
- **Estimated**: $0/month (if properly managed)

**Comparison**: Both are free if properly managed.

### Monitoring and Logging Costs

**Note**: Self-managed monitoring (Prometheus, Grafana, Loki) - no additional managed service costs.

**Infrastructure Costs** (included in compute):
- **Monitoring Node Group**: Included in EC2/Compute Engine costs
- **Storage**: Included in EBS/Persistent Disk and S3/Cloud Storage costs

**No Additional Costs**: Self-managed monitoring has no per-metric or per-log charges.

---

## Summary Comparison Table

| Component | AWS | GCP | Winner |
|-----------|-----|-----|--------|
| **Kubernetes Control Plane** | $73/month | Free | **GCP** |
| **Compute (On-Demand)** | Higher | 10-20% cheaper | **GCP** |
| **Database** | Slightly cheaper | Similar | **AWS** (slight) |
| **Container Registry** | Same | Same | **Tie** |
| **Load Balancer** | Similar | Similar | **Tie** |
| **DNS** | More expensive | Cheaper | **GCP** |
| **VPN** | More expensive | Cheaper | **GCP** |
| **Storage (Standard)** | $0.023/GB | $0.020/GB | **GCP** |
| **Data Transfer** | Cheaper | More expensive | **AWS** |
| **Backup Storage** | $0.0125/GB | $0.010/GB | **GCP** |
| **Free Tier (Long-term)** | Limited | Better (free GKE) | **GCP** |

**Overall Cost Winner**: **GCP** (due to free GKE control plane and generally lower compute/storage costs)

**Overall Feature Winner**: **Tie** (both support all required features)

---

## Official Pricing Documentation References

### AWS
- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS EKS Pricing](https://aws.amazon.com/eks/pricing/)
- [AWS EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [AWS RDS Pricing](https://aws.amazon.com/rds/postgresql/pricing/)
- [AWS ECR Pricing](https://aws.amazon.com/ecr/pricing/)
- [AWS ALB Pricing](https://aws.amazon.com/elasticloadbalancing/pricing/)
- [AWS Route 53 Pricing](https://aws.amazon.com/route53/pricing/)
- [AWS S3 Pricing](https://aws.amazon.com/s3/pricing/)
- [AWS Data Transfer Pricing](https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer)
- [AWS Free Tier](https://aws.amazon.com/free/)

### GCP
- [GCP Pricing Calculator](https://cloud.google.com/products/calculator)
- [GCP GKE Pricing](https://cloud.google.com/kubernetes-engine/pricing)
- [GCP Compute Engine Pricing](https://cloud.google.com/compute/pricing)
- [GCP Cloud SQL Pricing](https://cloud.google.com/sql/pricing)
- [GCP Artifact Registry Pricing](https://cloud.google.com/artifact-registry/pricing)
- [GCP Load Balancing Pricing](https://cloud.google.com/load-balancing/pricing)
- [GCP Cloud DNS Pricing](https://cloud.google.com/dns/pricing)
- [GCP Cloud Storage Pricing](https://cloud.google.com/storage/pricing)
- [GCP Data Transfer Pricing](https://cloud.google.com/vpc/network-pricing)
- [GCP Free Tier](https://cloud.google.com/free)

---

## Notes

- All pricing is based on US regions (us-east-1 for AWS, us-central1 for GCP)
- Pricing may vary by region
- Prices are current as of 2026-01-10 and subject to change
- Actual costs will depend on usage patterns and traffic volumes
- Reserved Instances / Committed Use Discounts can significantly reduce costs (30-60% savings)
- Free tier benefits are most applicable to test environments
- Self-managed monitoring eliminates managed service costs but requires compute resources

---

**Document Prepared By**: Cloud Cartographer Project Team  
**Date**: 2026-01-10  
**Status**: Complete - Ready for Cost Analysis Phase
