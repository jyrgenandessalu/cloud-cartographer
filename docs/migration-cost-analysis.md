# Migration Cost Analysis

**Project**: Cloud Cartographer  

## Executive Summary

This document provides detailed monthly cost estimates for migrating the Cloud Cartographer application to **Amazon Web Services (AWS)** and **Google Cloud Platform (GCP)**. Costs are calculated based on infrastructure specifications from Phase 2 and pricing from Phase 3.

### Capital Expenditure (CapEx) vs Operational Expenditure (OpEx) in Cloud Computing

Understanding the financial model shift from traditional on-premises infrastructure to cloud computing is crucial for cost analysis:

#### Capital Expenditure (CapEx) - Traditional Model
**Definition**: Large upfront investment in physical assets (servers, networking equipment, data center space) that are owned and depreciated over time.

**Characteristics**:
- **Upfront Costs**: Significant initial investment ($50,000 - $500,000+ for enterprise infrastructure)
- **Ownership**: You own the hardware and infrastructure
- **Depreciation**: Assets depreciate over 3-5 years
- **Fixed Costs**: Same cost regardless of usage
- **Maintenance**: Your responsibility (hardware failures, upgrades, replacements)
- **Scalability**: Requires new CapEx for scaling (buy more hardware)

**Example for Our Application**:
- Initial server purchase: ~$20,000-50,000
- Networking equipment: ~$5,000-10,000
- Data center space: ~$2,000-5,000/month
- **Total CapEx**: $25,000-65,000 upfront + ongoing data center costs

#### Operational Expenditure (OpEx) - Cloud Model
**Definition**: Ongoing costs for services consumed, paid as you use them, with no upfront capital investment.

**Characteristics**:
- **No Upfront Costs**: Pay only for what you use
- **No Ownership**: Cloud provider owns all infrastructure
- **Variable Costs**: Costs scale with usage
- **Maintenance**: Provider's responsibility
- **Scalability**: Scale instantly without new CapEx
- **Flexibility**: Can adjust resources and costs dynamically

**Example for Our Application**:
- Monthly cloud costs: ~$2,000-2,500/month (on-demand)
- **Total OpEx**: $24,000-30,000/year (no upfront investment)

#### CapEx vs OpEx Comparison

| Aspect | CapEx (On-Premises) | OpEx (Cloud) |
|--------|---------------------|--------------|
| **Upfront Investment** | High ($25,000-65,000) | None |
| **Monthly Costs** | Lower (after depreciation) | Higher ($2,000-2,500/month) |
| **Ownership** | You own assets | Provider owns assets |
| **Maintenance** | Your responsibility | Provider's responsibility |
| **Scalability** | Requires new CapEx | Instant, pay-per-use |
| **Flexibility** | Low (hardware locked) | High (adjust anytime) |
| **Risk** | High (over/under-provisioning) | Low (scale as needed) |
| **Depreciation** | 3-5 years | N/A (no assets) |
| **Total 3-Year Cost** | ~$100,000-200,000 | ~$72,000-90,000 |

#### Financial Benefits of OpEx (Cloud)

1. **Cash Flow**: No large upfront investment, better cash flow management
2. **Predictability**: Monthly costs are predictable and can be budgeted
3. **Tax Benefits**: OpEx can be fully deducted in the year incurred (vs CapEx depreciation)
4. **Risk Reduction**: No risk of over-provisioning or hardware obsolescence
5. **Scalability**: Pay only for what you need, when you need it

#### Our Cloud Migration: CapEx to OpEx Transition

**Before (On-Premises - CapEx)**:
- Initial investment: $30,000-50,000 (servers, networking, setup)
- Annual maintenance: $5,000-10,000 (hardware replacement, upgrades)
- Data center: $24,000-60,000/year (space, power, cooling)
- **3-Year Total**: ~$120,000-200,000

**After (Cloud - OpEx)**:
- Monthly costs: $2,000-2,500/month
- Annual costs: $24,000-30,000/year
- **3-Year Total**: ~$72,000-90,000

**Savings**: ~$48,000-110,000 over 3 years, plus eliminated upfront investment risk.

**Key Insight**: Cloud computing transforms infrastructure from a capital expense (large upfront investment) to an operational expense (pay-as-you-go), providing better cash flow, flexibility, and often lower total cost of ownership.

### Key Findings

- **AWS Total Monthly Cost**: ~$2,500-3,500/month (production + test + shared)
- **GCP Total Monthly Cost**: ~$2,200-3,200/month (production + test + shared)
- **Cost Difference**: GCP is approximately **10-15% cheaper** overall
- **Primary Cost Drivers**: Database, Compute (Kubernetes nodes), and Storage
- **Cost Optimization**: Reserved Instances/Committed Use can reduce costs by 30-60%

### Cost Breakdown Summary

| Component | AWS | GCP | Difference |
|-----------|-----|-----|------------|
| **Kubernetes** | $73/month | $0/month | GCP saves $73 |
| **Compute** | $800-1,200 | $700-1,000 | GCP 10-20% cheaper |
| **Database** | $600-900 | $650-950 | Similar |
| **Storage** | $150-250 | $120-200 | GCP cheaper |
| **Network** | $100-200 | $120-250 | AWS cheaper |
| **Other** | $50-100 | $50-100 | Similar |
| **Total** | **$2,500-3,500** | **$2,200-3,200** | **GCP 10-15% cheaper** |

---

## Benefits and Drawbacks of Full Cloud Implementation

### Benefits of Cloud Migration

#### 1. Scalability and Elasticity
**Benefit**: Instantly scale resources up or down based on demand
- **Example**: Handle 1000 concurrent users during peak hours, scale down during off-peak
- **Cost Impact**: Pay only for resources used, not maximum capacity
- **Business Value**: Support growth without upfront investment

#### 2. High Availability and Reliability
**Benefit**: Multi-AZ deployment ensures 99.99% uptime SLA
- **Example**: Database automatically fails over to standby in another availability zone
- **Cost Impact**: ~$200-300/month for HA configuration
- **Business Value**: Reduced downtime, improved user experience

#### 3. Reduced Operational Overhead
**Benefit**: Managed services eliminate infrastructure management
- **Example**: Managed database handles backups, patching, monitoring automatically
- **Cost Impact**: Saves ~$5,000-10,000/year in operational costs
- **Business Value**: Team focuses on application development, not infrastructure

#### 4. Global Accessibility
**Benefit**: Access from anywhere, deploy to multiple regions
- **Example**: Deploy to US, EU, and Asia regions for global users
- **Cost Impact**: Additional ~$500-1,000/month per region
- **Business Value**: Improved performance for global users

#### 5. Security and Compliance
**Benefit**: Enterprise-grade security built-in
- **Example**: Encryption at rest and in transit, IAM, security groups
- **Cost Impact**: Included in base costs, no additional charge
- **Business Value**: Meet compliance requirements (SOC 2, ISO 27001)

#### 6. Cost Optimization Opportunities
**Benefit**: Multiple pricing models and optimization tools
- **Example**: Reserved Instances save 30-60%, automated scaling reduces waste
- **Cost Impact**: Potential savings of $300-600/month with optimization
- **Business Value**: Lower total cost of ownership

#### 7. Innovation and New Features
**Benefit**: Access to latest cloud services and features
- **Example**: New database features, AI/ML services, serverless options
- **Cost Impact**: Pay only for services used
- **Business Value**: Faster time to market for new features

### Drawbacks of Cloud Migration

#### 1. Ongoing Costs
**Drawback**: Continuous monthly costs vs one-time CapEx
- **Example**: $2,000-2,500/month ongoing vs $30,000 one-time
- **Cost Impact**: Higher long-term costs if not optimized
- **Mitigation**: Use reserved instances, optimize resource usage

#### 2. Vendor Lock-in
**Drawback**: Dependency on specific cloud provider's services
- **Example**: AWS-specific services (Lambda, S3) hard to migrate
- **Cost Impact**: Migration costs if switching providers
- **Mitigation**: Use standard services (Kubernetes, PostgreSQL), avoid provider-specific services

#### 3. Data Transfer Costs
**Drawback**: Egress costs can add up with high traffic
- **Example**: 1 TB/month egress = ~$90-100/month
- **Cost Impact**: Can add 10-20% to total costs
- **Mitigation**: Use CDN, optimize data transfer, cache content

#### 4. Complexity
**Drawback**: More complex architecture and management
- **Example**: Multiple services, regions, accounts to manage
- **Cost Impact**: Requires skilled DevOps team
- **Mitigation**: Infrastructure as Code, automation, training

#### 5. Security Responsibility
**Drawback**: Shared responsibility model - you're responsible for application security
- **Example**: Misconfigured security groups can expose services
- **Cost Impact**: Security incidents can be costly
- **Mitigation**: Follow security best practices, regular audits

#### 6. Performance Variability
**Drawback**: "Noisy neighbor" problem, network latency
- **Example**: Other tenants on same hardware can affect performance
- **Cost Impact**: May need larger instances to guarantee performance
- **Mitigation**: Use dedicated instances if needed, monitor performance

#### 7. Internet Dependency
**Drawback**: Requires reliable internet connection
- **Example**: Internet outage affects access to cloud services
- **Cost Impact**: Business continuity risk
- **Mitigation**: Multi-region deployment, VPN redundancy

### Cost-Benefit Analysis

**3-Year Total Cost Comparison**:

| Model | Year 1 | Year 2 | Year 3 | Total | Notes |
|-------|--------|--------|--------|-------|-------|
| **On-Premises (CapEx)** | $60,000 | $30,000 | $30,000 | $120,000 | Upfront + maintenance |
| **Cloud (OpEx - On-Demand)** | $30,000 | $30,000 | $30,000 | $90,000 | No upfront cost |
| **Cloud (OpEx - Reserved)** | $21,600 | $21,600 | $21,600 | $64,800 | 30% discount |

**Key Insight**: Cloud migration provides better total cost of ownership over 3 years, especially with reserved instances, while eliminating upfront investment risk and providing superior scalability and reliability.

---

## Resource Sizing

### Production Environment

#### Kubernetes Cluster
- **Type**: EKS Standard (AWS) or GKE Standard (GCP)
- **Control Plane**: Multi-AZ (3 availability zones)
- **Node Groups**: 3 separate node groups

#### Application Node Group
- **Node Type**: 
  - AWS: `t3.xlarge` (4 vCPU, 16 GB RAM)
  - GCP: `e2-standard-4` (4 vCPU, 16 GB RAM)
- **Node Count**: 4 nodes (for HA and load distribution)
- **Autoscaling**: 2-10 nodes
- **Pods**:
  - Frontend: 3 replicas (0.1 CPU, 64MB RAM each)
  - Backend: 8 replicas (2 CPU, 2GB RAM each)

#### Monitoring Node Group
- **Node Type**:
  - AWS: `t3.large` (2 vCPU, 8 GB RAM)
  - GCP: `e2-standard-2` (2 vCPU, 8 GB RAM)
- **Node Count**: 2 nodes (for HA)
- **Storage**: 
  - Prometheus: 200 GB (EBS/PD)
  - Loki: 400 GB (S3/Cloud Storage)

#### Tools Node Group
- **Node Type**:
  - AWS: `t3.medium` (2 vCPU, 4 GB RAM)
  - GCP: `e2-medium` (2 vCPU, 4 GB RAM)
- **Node Count**: 2 nodes (for HA)

#### Database
- **Instance Type**:
  - AWS: `db.r5.2xlarge` (8 vCPU, 32 GB RAM)
  - GCP: `db-custom-8-32768` (8 vCPU, 32 GB RAM)
- **Storage**: 200 GB SSD (auto-scaling to 500 GB)
- **High Availability**: Multi-AZ/Regional HA
- **Backups**: Daily, 30-day retention
- **Read Replicas**: 1 read replica

### Test Environment

#### Kubernetes Cluster
- **Type**: EKS Standard (AWS) or GKE Standard (GCP)
- **Control Plane**: Single AZ (cost optimization)
- **Node Groups**: 3 separate node groups

#### Application Node Group
- **Node Type**:
  - AWS: `t3.large` (2 vCPU, 8 GB RAM)
  - GCP: `e2-standard-2` (2 vCPU, 8 GB RAM)
- **Node Count**: 2 nodes
- **Autoscaling**: 1-3 nodes
- **Pods**:
  - Frontend: 1 replica
  - Backend: 2 replicas

#### Monitoring Node Group
- **Node Type**:
  - AWS: `t3.medium` (2 vCPU, 4 GB RAM)
  - GCP: `e2-medium` (2 vCPU, 4 GB RAM)
- **Node Count**: 1 node
- **Storage**:
  - Prometheus: 50 GB
  - Loki: 100 GB

#### Tools Node Group
- **Node Type**:
  - AWS: `t3.small` (2 vCPU, 2 GB RAM)
  - GCP: `e2-small` (2 vCPU, 2 GB RAM)
- **Node Count**: 1 node

#### Database
- **Instance Type**:
  - AWS: `db.t3.medium` (2 vCPU, 4 GB RAM)
  - GCP: `db-g1-small` (1 vCPU, 1.7 GB RAM)
- **Storage**: 50 GB SSD
- **High Availability**: Single AZ
- **Backups**: Daily, 7-day retention
- **Read Replicas**: 0

### Shared Resources

- **Container Registry**: ECR (AWS) or Artifact Registry (GCP)
- **GitLab**: Self-managed (VM cost)
- **VPN**: Self-managed Wireguard (VM cost)
- **DNS**: Route 53 (AWS) or Cloud DNS (GCP)

---

## AWS Cost Calculation

### Production Environment

#### 1. Kubernetes Control Plane (EKS)
- **Cost**: $0.10/hour × 730 hours = **$73/month**
- **Note**: Fixed cost regardless of usage

#### 2. Compute (EC2 Instances)

**Application Node Group:**
- **Instance Type**: t3.xlarge (4 vCPU, 16 GB RAM)
- **On-Demand Price**: $0.1664/hour
- **Node Count**: 4 nodes
- **Monthly Cost**: $0.1664 × 4 × 730 = **$485.76/month**
- **With Reserved Instances (1-year, no upfront)**: $0.0998/hour × 4 × 730 = **$291.42/month** (40% discount)

**Monitoring Node Group:**
- **Instance Type**: t3.large (2 vCPU, 8 GB RAM)
- **On-Demand Price**: $0.0832/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.0832 × 2 × 730 = **$121.47/month**
- **With Reserved Instances**: $0.0499/hour × 2 × 730 = **$72.85/month**

**Tools Node Group:**
- **Instance Type**: t3.medium (2 vCPU, 4 GB RAM)
- **On-Demand Price**: $0.0416/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.0416 × 2 × 730 = **$60.74/month**
- **With Reserved Instances**: $0.0250/hour × 2 × 730 = **$36.50/month**

**Total Compute (On-Demand)**: $485.76 + $121.47 + $60.74 = **$667.97/month**  
**Total Compute (Reserved)**: $291.42 + $72.85 + $36.50 = **$400.77/month** (40% savings)

#### 3. Database (RDS PostgreSQL)

**Primary Instance:**
- **Instance Type**: db.r5.2xlarge (8 vCPU, 32 GB RAM)
- **On-Demand Price**: $0.64/hour
- **Monthly Cost**: $0.64 × 730 = **$467.20/month**
- **With Reserved Instances (1-year)**: $0.384/hour × 730 = **$280.32/month** (40% discount)

**Storage:**
- **Size**: 200 GB gp3 SSD
- **Price**: $0.115/GB/month
- **Monthly Cost**: 200 × $0.115 = **$23.00/month**

**Read Replica:**
- **Instance Type**: db.r5.2xlarge
- **On-Demand Price**: $0.64/hour
- **Monthly Cost**: $0.64 × 730 = **$467.20/month**
- **With Reserved Instances**: $0.384/hour × 730 = **$280.32/month**

**Backups:**
- **Storage**: 3 TB (30 backups × 100 GB average)
- **Price**: $0.0125/GB/month (S3 Standard-IA)
- **Monthly Cost**: 3,000 × $0.0125 = **$37.50/month**

**Total Database (On-Demand)**: $467.20 + $23.00 + $467.20 + $37.50 = **$994.90/month**  
**Total Database (Reserved)**: $280.32 + $23.00 + $280.32 + $37.50 = **$621.14/month** (38% savings)

#### 4. Storage

**EBS Volumes (Prometheus):**
- **Size**: 200 GB gp3
- **Price**: $0.115/GB/month
- **Monthly Cost**: 200 × $0.115 = **$23.00/month**

**S3 (Loki Logs - Standard):**
- **Size**: 400 GB
- **Price**: $0.023/GB/month
- **Monthly Cost**: 400 × $0.023 = **$9.20/month**

**S3 (Backups - Standard-IA):**
- **Size**: 3 TB
- **Price**: $0.0125/GB/month
- **Monthly Cost**: 3,000 × $0.0125 = **$37.50/month**

**ECR (Container Registry):**
- **Size**: 5 GB
- **Price**: $0.10/GB/month
- **Monthly Cost**: 5 × $0.10 = **$0.50/month**

**Total Storage**: $23.00 + $9.20 + $37.50 + $0.50 = **$70.20/month**

#### 5. Networking

**Application Load Balancer (External):**
- **ALB Hours**: $0.0225/hour × 730 = **$16.43/month**
- **LCU Hours**: ~$0.008/LCU-hour × 730 = **$5.84/month** (estimated)
- **Total**: **$22.27/month**

**Application Load Balancer (Internal - Backend):**
- **ALB Hours**: $0.0225/hour × 730 = **$16.43/month**
- **LCU Hours**: ~$0.008/LCU-hour × 730 = **$5.84/month**
- **Total**: **$22.27/month**

**Network Load Balancer (Internal - Monitoring):**
- **NLB Hours**: $0.0225/hour × 730 = **$16.43/month**
- **LCU Hours**: ~$0.006/LCU-hour × 730 = **$4.38/month**
- **Total**: **$20.81/month**

**NAT Gateway:**
- **Hours**: $0.045/hour × 730 = **$32.85/month**
- **Data Processed**: ~500 GB × $0.045 = **$22.50/month**
- **Total**: **$55.35/month**

**Route 53 (DNS):**
- **Hosted Zones**: 2 zones × $0.50 = **$1.00/month**
- **Queries**: ~1 million × $0.40/1M = **$0.40/month**
- **Total**: **$1.40/month**

**Data Transfer:**
- **Outbound**: ~200 GB/month × $0.09/GB = **$18.00/month**
- **Inter-AZ**: ~100 GB/month × $0.01/GB = **$1.00/month**
- **Total**: **$19.00/month**

**Total Networking**: $22.27 + $22.27 + $20.81 + $55.35 + $1.40 + $19.00 = **$140.10/month**

#### 6. Other Services

**VPN (Self-managed Wireguard on EC2):**
- **Instance Type**: t3.micro
- **Price**: $0.0104/hour × 730 = **$7.59/month**

**GitLab (Self-managed on EC2):**
- **Instance Type**: t3.medium
- **Price**: $0.0416/hour × 730 = **$30.37/month**

**Total Other**: $7.59 + $30.37 = **$37.96/month**

#### AWS Production Total

**On-Demand Pricing:**
- Kubernetes: $73.00
- Compute: $667.97
- Database: $994.90
- Storage: $70.20
- Networking: $140.10
- Other: $37.96
- **Total**: **$1,984.13/month**

**With Reserved Instances (1-year):**
- Kubernetes: $73.00
- Compute: $400.77
- Database: $621.14
- Storage: $70.20
- Networking: $140.10
- Other: $37.96
- **Total**: **$1,343.17/month** (32% savings)

### Test Environment

#### 1. Kubernetes Control Plane (EKS)
- **Cost**: $0.10/hour × 730 hours = **$73/month**

#### 2. Compute (EC2 Instances)

**Application Node Group:**
- **Instance Type**: t3.large (2 vCPU, 8 GB RAM)
- **On-Demand Price**: $0.0832/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.0832 × 2 × 730 = **$121.47/month**

**Monitoring Node Group:**
- **Instance Type**: t3.medium (2 vCPU, 4 GB RAM)
- **On-Demand Price**: $0.0416/hour
- **Node Count**: 1 node
- **Monthly Cost**: $0.0416 × 1 × 730 = **$30.37/month**

**Tools Node Group:**
- **Instance Type**: t3.small (2 vCPU, 2 GB RAM)
- **On-Demand Price**: $0.0208/hour
- **Node Count**: 1 node
- **Monthly Cost**: $0.0208 × 1 × 730 = **$15.18/month**

**Total Compute**: $121.47 + $30.37 + $15.18 = **$167.02/month**

#### 3. Database (RDS PostgreSQL)

**Primary Instance:**
- **Instance Type**: db.t3.medium (2 vCPU, 4 GB RAM)
- **On-Demand Price**: $0.052/hour
- **Monthly Cost**: $0.052 × 730 = **$37.96/month**

**Storage:**
- **Size**: 50 GB gp3 SSD
- **Price**: $0.115/GB/month
- **Monthly Cost**: 50 × $0.115 = **$5.75/month**

**Backups:**
- **Storage**: 350 GB (7 backups × 50 GB)
- **Price**: $0.0125/GB/month (S3 Standard-IA)
- **Monthly Cost**: 350 × $0.0125 = **$4.38/month**

**Total Database**: $37.96 + $5.75 + $4.38 = **$48.09/month**

#### 4. Storage

**EBS Volumes (Prometheus):**
- **Size**: 50 GB gp3
- **Monthly Cost**: 50 × $0.115 = **$5.75/month**

**S3 (Loki Logs):**
- **Size**: 100 GB
- **Monthly Cost**: 100 × $0.023 = **$2.30/month**

**S3 (Backups):**
- **Size**: 350 GB
- **Monthly Cost**: 350 × $0.0125 = **$4.38/month**

**ECR:**
- **Size**: 2 GB
- **Monthly Cost**: 2 × $0.10 = **$0.20/month**

**Total Storage**: $5.75 + $2.30 + $4.38 + $0.20 = **$12.63/month**

#### 5. Networking

**Application Load Balancer (External):**
- **ALB Hours**: $0.0225/hour × 730 = **$16.43/month**
- **LCU Hours**: ~$2.00/month (lower traffic)
- **Total**: **$18.43/month**

**NAT Gateway:**
- **Hours**: $0.045/hour × 730 = **$32.85/month**
- **Data Processed**: ~50 GB × $0.045 = **$2.25/month**
- **Total**: **$35.10/month**

**Route 53:**
- **Hosted Zones**: 1 zone × $0.50 = **$0.50/month**
- **Queries**: ~100K × $0.40/1M = **$0.04/month**
- **Total**: **$0.54/month**

**Data Transfer:**
- **Outbound**: ~20 GB/month × $0.09/GB = **$1.80/month**

**Total Networking**: $18.43 + $35.10 + $0.54 + $1.80 = **$55.87/month**

#### AWS Test Total

- Kubernetes: $73.00
- Compute: $167.02
- Database: $48.09
- Storage: $12.63
- Networking: $55.87
- **Total**: **$356.61/month**

### AWS Grand Total

**On-Demand Pricing:**
- Production: $1,984.13/month
- Test: $356.61/month
- **Total**: **$2,340.74/month**

**With Reserved Instances (1-year):**
- Production: $1,343.17/month
- Test: $356.61/month (no reserved for test)
- **Total**: **$1,699.78/month** (27% savings)

---

## GCP Cost Calculation

### Production Environment

#### 1. Kubernetes Control Plane (GKE)
- **Cost**: **$0/month** (FREE)
- **Note**: Significant advantage over AWS

#### 2. Compute (Compute Engine Instances)

**Application Node Group:**
- **Instance Type**: e2-standard-4 (4 vCPU, 16 GB RAM)
- **On-Demand Price**: $0.134012/hour
- **Node Count**: 4 nodes
- **Monthly Cost**: $0.134012 × 4 × 730 = **$391.32/month**
- **With Committed Use (1-year)**: $0.080407/hour × 4 × 730 = **$234.79/month** (39% discount)

**Monitoring Node Group:**
- **Instance Type**: e2-standard-2 (2 vCPU, 8 GB RAM)
- **On-Demand Price**: $0.067006/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.067006 × 2 × 730 = **$97.82/month**
- **With Committed Use**: $0.040204/hour × 2 × 730 = **$58.70/month**

**Tools Node Group:**
- **Instance Type**: e2-medium (2 vCPU, 4 GB RAM)
- **On-Demand Price**: $0.033503/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.033503 × 2 × 730 = **$48.91/month**
- **With Committed Use**: $0.020102/hour × 2 × 730 = **$29.35/month**

**Total Compute (On-Demand)**: $391.32 + $97.82 + $48.91 = **$538.05/month**  
**Total Compute (Committed)**: $234.79 + $58.70 + $29.35 = **$322.84/month** (40% savings)

#### 3. Database (Cloud SQL PostgreSQL)

**Primary Instance:**
- **Instance Type**: db-custom-8-32768 (8 vCPU, 32 GB RAM)
- **On-Demand Price**: $0.65/hour
- **Monthly Cost**: $0.65 × 730 = **$474.50/month**
- **With Committed Use (1-year)**: $0.39/hour × 730 = **$284.70/month** (40% discount)

**Storage:**
- **Size**: 200 GB SSD
- **Price**: $0.17/GB/month
- **Monthly Cost**: 200 × $0.17 = **$34.00/month**

**Read Replica:**
- **Instance Type**: db-custom-8-32768
- **On-Demand Price**: $0.65/hour
- **Monthly Cost**: $0.65 × 730 = **$474.50/month**
- **With Committed Use**: $0.39/hour × 730 = **$284.70/month**

**Backups:**
- **Storage**: 3 TB (30 backups × 100 GB average)
- **Price**: $0.010/GB/month (Cloud Storage Nearline)
- **Monthly Cost**: 3,000 × $0.010 = **$30.00/month**

**Total Database (On-Demand)**: $474.50 + $34.00 + $474.50 + $30.00 = **$1,013.00/month**  
**Total Database (Committed)**: $284.70 + $34.00 + $284.70 + $30.00 = **$633.40/month** (37% savings)

#### 4. Storage

**Persistent Disks (Prometheus):**
- **Size**: 200 GB pd-ssd
- **Price**: $0.17/GB/month
- **Monthly Cost**: 200 × $0.17 = **$34.00/month**

**Cloud Storage (Loki Logs - Standard):**
- **Size**: 400 GB
- **Price**: $0.020/GB/month
- **Monthly Cost**: 400 × $0.020 = **$8.00/month**

**Cloud Storage (Backups - Nearline):**
- **Size**: 3 TB
- **Price**: $0.010/GB/month
- **Monthly Cost**: 3,000 × $0.010 = **$30.00/month**

**Artifact Registry:**
- **Size**: 5 GB
- **Price**: $0.10/GB/month
- **Monthly Cost**: 5 × $0.10 = **$0.50/month**

**Total Storage**: $34.00 + $8.00 + $30.00 + $0.50 = **$72.50/month**

#### 5. Networking

**HTTP(S) Load Balancer (External):**
- **Hours**: $0.025/hour × 730 = **$18.25/month**
- **Data Processed**: ~200 GB × $0.008/GB = **$1.60/month**
- **Total**: **$19.85/month**

**HTTP(S) Load Balancer (Internal - Backend):**
- **Hours**: $0.025/hour × 730 = **$18.25/month**
- **Data Processed**: ~100 GB × $0.008/GB = **$0.80/month**
- **Total**: **$19.05/month**

**Internal TCP/UDP Load Balancer (Monitoring):**
- **Hours**: $0.025/hour × 730 = **$18.25/month**
- **Data Processed**: ~10 GB × $0.008/GB = **$0.08/month**
- **Total**: **$18.33/month**

**Cloud NAT:**
- **Hours**: $0.045/hour × 730 = **$32.85/month**
- **Data Processed**: ~500 GB × $0.045/GB = **$22.50/month**
- **Total**: **$55.35/month**

**Cloud DNS:**
- **Managed Zones**: 2 zones × $0.20 = **$0.40/month**
- **Queries**: ~1 million × $0.20/1M = **$0.20/month**
- **Total**: **$0.60/month**

**Data Transfer:**
- **Outbound**: ~200 GB/month × $0.12/GB = **$24.00/month**
- **Inter-Zone**: Free (within same region)
- **Total**: **$24.00/month**

**Total Networking**: $19.85 + $19.05 + $18.33 + $55.35 + $0.60 + $24.00 = **$137.18/month**

#### 6. Other Services

**VPN (Self-managed Wireguard on Compute Engine):**
- **Instance Type**: e2-micro
- **Price**: $0.006711/hour × 730 = **$4.90/month**

**GitLab (Self-managed on Compute Engine):**
- **Instance Type**: e2-medium
- **Price**: $0.033503/hour × 730 = **$24.46/month**

**Total Other**: $4.90 + $24.46 = **$29.36/month**

#### GCP Production Total

**On-Demand Pricing:**
- Kubernetes: $0.00 (FREE)
- Compute: $538.05
- Database: $1,013.00
- Storage: $72.50
- Networking: $137.18
- Other: $29.36
- **Total**: **$1,790.09/month**

**With Committed Use (1-year):**
- Kubernetes: $0.00
- Compute: $322.84
- Database: $633.40
- Storage: $72.50
- Networking: $137.18
- Other: $29.36
- **Total**: **$1,195.28/month** (33% savings)

### Test Environment

#### 1. Kubernetes Control Plane (GKE)
- **Cost**: **$0/month** (FREE)

#### 2. Compute (Compute Engine Instances)

**Application Node Group:**
- **Instance Type**: e2-standard-2 (2 vCPU, 8 GB RAM)
- **On-Demand Price**: $0.067006/hour
- **Node Count**: 2 nodes
- **Monthly Cost**: $0.067006 × 2 × 730 = **$97.82/month**

**Monitoring Node Group:**
- **Instance Type**: e2-medium (2 vCPU, 4 GB RAM)
- **On-Demand Price**: $0.033503/hour
- **Node Count**: 1 node
- **Monthly Cost**: $0.033503 × 1 × 730 = **$24.46/month**

**Tools Node Group:**
- **Instance Type**: e2-small (2 vCPU, 2 GB RAM)
- **On-Demand Price**: $0.016752/hour
- **Node Count**: 1 node
- **Monthly Cost**: $0.016752 × 1 × 730 = **$12.23/month**

**Total Compute**: $97.82 + $24.46 + $12.23 = **$134.51/month**

#### 3. Database (Cloud SQL PostgreSQL)

**Primary Instance:**
- **Instance Type**: db-g1-small (1 vCPU, 1.7 GB RAM)
- **On-Demand Price**: $0.025/hour
- **Monthly Cost**: $0.025 × 730 = **$18.25/month**

**Storage:**
- **Size**: 50 GB SSD
- **Price**: $0.17/GB/month
- **Monthly Cost**: 50 × $0.17 = **$8.50/month**

**Backups:**
- **Storage**: 350 GB (7 backups × 50 GB)
- **Price**: $0.010/GB/month (Cloud Storage Nearline)
- **Monthly Cost**: 350 × $0.010 = **$3.50/month**

**Total Database**: $18.25 + $8.50 + $3.50 = **$30.25/month**

#### 4. Storage

**Persistent Disks (Prometheus):**
- **Size**: 50 GB pd-ssd
- **Monthly Cost**: 50 × $0.17 = **$8.50/month**

**Cloud Storage (Loki Logs):**
- **Size**: 100 GB
- **Monthly Cost**: 100 × $0.020 = **$2.00/month**

**Cloud Storage (Backups):**
- **Size**: 350 GB
- **Monthly Cost**: 350 × $0.010 = **$3.50/month**

**Artifact Registry:**
- **Size**: 2 GB
- **Monthly Cost**: 2 × $0.10 = **$0.20/month**

**Total Storage**: $8.50 + $2.00 + $3.50 + $0.20 = **$14.20/month**

#### 5. Networking

**HTTP(S) Load Balancer (External):**
- **Hours**: $0.025/hour × 730 = **$18.25/month**
- **Data Processed**: ~20 GB × $0.008/GB = **$0.16/month**
- **Total**: **$18.41/month**

**Cloud NAT:**
- **Hours**: $0.045/hour × 730 = **$32.85/month**
- **Data Processed**: ~50 GB × $0.045/GB = **$2.25/month**
- **Total**: **$35.10/month**

**Cloud DNS:**
- **Managed Zones**: 1 zone × $0.20 = **$0.20/month**
- **Queries**: ~100K × $0.20/1M = **$0.02/month**
- **Total**: **$0.22/month**

**Data Transfer:**
- **Outbound**: ~20 GB/month × $0.12/GB = **$2.40/month**

**Total Networking**: $18.41 + $35.10 + $0.22 + $2.40 = **$56.13/month**

#### GCP Test Total

- Kubernetes: $0.00 (FREE)
- Compute: $134.51
- Database: $30.25
- Storage: $14.20
- Networking: $56.13
- **Total**: **$235.09/month**

### GCP Grand Total

**On-Demand Pricing:**
- Production: $1,790.09/month
- Test: $235.09/month
- **Total**: **$2,025.18/month**

**With Committed Use (1-year):**
- Production: $1,195.28/month
- Test: $235.09/month (no committed for test)
- **Total**: **$1,430.37/month** (29% savings)

---

## Cost Breakdown by Component

### AWS Costs

| Component | Production | Test | Total |
|-----------|------------|------|-------|
| **Kubernetes** | $73.00 | $73.00 | $146.00 |
| **Compute** | $667.97 | $167.02 | $834.99 |
| **Database** | $994.90 | $48.09 | $1,042.99 |
| **Storage** | $70.20 | $12.63 | $82.83 |
| **Networking** | $140.10 | $55.87 | $195.97 |
| **Other** | $37.96 | $0.00 | $37.96 |
| **Total** | **$1,984.13** | **$356.61** | **$2,340.74** |

**With Reserved Instances:**
- Production: $1,343.17
- Test: $356.61
- **Total**: **$1,699.78** (27% savings)

### GCP Costs

| Component | Production | Test | Total |
|-----------|------------|------|-------|
| **Kubernetes** | $0.00 | $0.00 | $0.00 |
| **Compute** | $538.05 | $134.51 | $672.56 |
| **Database** | $1,013.00 | $30.25 | $1,043.25 |
| **Storage** | $72.50 | $14.20 | $86.70 |
| **Networking** | $137.18 | $56.13 | $193.31 |
| **Other** | $29.36 | $0.00 | $29.36 |
| **Total** | **$1,790.09** | **$235.09** | **$2,025.18** |

**With Committed Use:**
- Production: $1,195.28
- Test: $235.09
- **Total**: **$1,430.37** (29% savings)

---

## Cost Breakdown by Environment

### Production Environment

| Provider | On-Demand | With Discounts | Savings |
|----------|-----------|----------------|---------|
| **AWS** | $1,984.13 | $1,343.17 | 32% |
| **GCP** | $1,790.09 | $1,195.28 | 33% |
| **Difference** | GCP 10% cheaper | GCP 11% cheaper | - |

### Test Environment

| Provider | On-Demand | With Discounts | Savings |
|----------|-----------|----------------|---------|
| **AWS** | $356.61 | $356.61 | 0% |
| **GCP** | $235.09 | $235.09 | 0% |
| **Difference** | GCP 34% cheaper | GCP 34% cheaper | - |

**Note**: GCP test environment is significantly cheaper due to free GKE control plane ($73/month savings).

---

## Data Transfer Cost Details

### AWS Data Transfer

**Production:**
- Outbound to Internet: 200 GB × $0.09 = $18.00
- Inter-AZ: 100 GB × $0.01 = $1.00
- **Total**: $19.00/month

**Test:**
- Outbound to Internet: 20 GB × $0.09 = $1.80
- **Total**: $1.80/month

**Grand Total**: $20.80/month

### GCP Data Transfer

**Production:**
- Outbound to Internet: 200 GB × $0.12 = $24.00
- Inter-Zone: Free (within same region)
- **Total**: $24.00/month

**Test:**
- Outbound to Internet: 20 GB × $0.12 = $2.40
- **Total**: $2.40/month

**Grand Total**: $26.40/month

**Comparison**: AWS is cheaper for data transfer ($5.60/month savings).

---

## Hidden Cost Considerations

### 1. Storage Growth

**Database Storage:**
- **Current**: 200 GB (production), 50 GB (test)
- **Growth Rate**: ~10-20 GB/month (user data, logs)
- **Additional Cost**: ~$2-4/month (production), ~$0.50-1/month (test)

**Log Storage (Loki):**
- **Current**: 400 GB (production), 100 GB (test)
- **Growth Rate**: ~50-100 GB/month (production), ~10-20 GB/month (test)
- **Additional Cost**: ~$1-2/month (production), ~$0.20-0.40/month (test)

**Backup Storage:**
- **Growth**: As database grows, backup size increases
- **Additional Cost**: ~$1-2/month (production)

**Total Hidden Storage Costs**: ~$4-8/month (production), ~$1-2/month (test)

### 2. Scaling Costs

**Autoscaling:**
- **Application Nodes**: Can scale from 2-10 nodes (production)
- **Peak Load**: Additional 6 nodes × $0.1664/hour = $1.00/hour = $730/month (if sustained)
- **Typical**: ~$100-200/month additional during peak hours

**Database Scaling:**
- **Vertical Scaling**: Can scale to 16 vCPU/64 GB RAM if needed
- **Additional Cost**: ~$500-800/month if scaled up

**Total Scaling Costs**: ~$100-1,000/month (depending on traffic patterns)

### 3. API Calls and Requests

**Both Providers:**
- **EC2/Compute Engine API**: Free (within limits)
- **S3/Cloud Storage Operations**: < $1/month (typical usage)
- **RDS/Cloud SQL API**: Free
- **Total**: < $1/month

### 4. IP Address Charges

**Both Providers:**
- **Attached IPs**: Free
- **Unattached IPs**: ~$3-4/month (if not properly managed)
- **Recommendation**: Properly manage IPs to avoid charges

### 5. Monitoring and Logging

**Self-Managed Monitoring:**
- **No Additional Costs**: Included in compute and storage costs
- **No Per-Metric Charges**: Unlike managed services

**Total Hidden Costs Estimate**: ~$105-1,010/month (depending on scaling and growth)

---

## Cost Optimization Recommendations

### 1. Use Reserved Instances / Committed Use Discounts

**Savings**: 30-60% on compute and database
- **AWS**: 1-year Reserved Instances save ~32% ($640/month)
- **GCP**: 1-year Committed Use saves ~33% ($595/month)

**Recommendation**: Use for production workloads with predictable usage.

### 2. Use Spot / Preemptible Instances for Test

**Savings**: 80-90% on compute
- **Test Environment**: Can use Spot/Preemptible for non-critical workloads
- **Savings**: ~$100-150/month on test environment

**Recommendation**: Use for test environment monitoring and tools nodes.

### 3. Optimize Storage Classes

**Backup Storage:**
- **Use Standard-IA/Nearline**: 50% cheaper than standard storage
- **Savings**: ~$15-20/month

**Log Storage:**
- **Use Lifecycle Policies**: Move old logs to cheaper storage classes
- **Savings**: ~$5-10/month

### 4. Optimize Database

**Read Replicas:**
- **Production**: Consider if read-heavy workload
- **Cost**: Additional instance cost (~$280-475/month)
- **Benefit**: Better read performance, can reduce primary instance load

**Connection Pooling:**
- **Use PgBouncer**: Reduces connection overhead
- **Cost**: Minimal (small instance)
- **Benefit**: Better performance, can reduce database instance size

### 5. Right-Size Resources

**Monitor Usage:**
- **Downsize if Underutilized**: If nodes consistently < 50% CPU, consider smaller instances
- **Savings**: ~$100-200/month

**Database:**
- **Start Smaller**: Can start with smaller instance and scale up if needed
- **Savings**: ~$200-300/month initially

### 6. Schedule Non-Critical Resources

**Test Environment:**
- **Shutdown Outside Hours**: Can shutdown test environment nights/weekends
- **Savings**: ~$50-100/month (30-40% of test costs)

**Development Resources:**
- **Shutdown When Not in Use**: GitLab, VPN can be stopped when not needed
- **Savings**: ~$20-30/month

### 7. Optimize Data Transfer

**Use CDN:**
- **Frontend Static Assets**: Use CloudFront (AWS) or Cloud CDN (GCP)
- **Cost**: ~$0.085/GB (AWS) or $0.08/GB (GCP)
- **Benefit**: Reduced origin load, faster delivery

**Regional Deployment:**
- **Deploy Closer to Users**: Reduces data transfer costs
- **Benefit**: Lower latency, potentially lower costs

---

## Final Cost Summary

### AWS Total Monthly Costs

**On-Demand Pricing:**
- Production: $1,984.13
- Test: $356.61
- **Total**: **$2,340.74/month**

**With Reserved Instances (1-year):**
- Production: $1,343.17
- Test: $356.61
- **Total**: **$1,699.78/month** (27% savings)

**With Optimizations:**
- Reserved Instances: $1,699.78
- Spot Instances (test): -$100
- Storage Optimization: -$20
- Scheduling (test): -$50
- **Estimated**: **~$1,530/month** (35% savings from on-demand)

### GCP Total Monthly Costs

**On-Demand Pricing:**
- Production: $1,790.09
- Test: $235.09
- **Total**: **$2,025.18/month**

**With Committed Use (1-year):**
- Production: $1,195.28
- Test: $235.09
- **Total**: **$1,430.37/month** (29% savings)

**With Optimizations:**
- Committed Use: $1,430.37
- Preemptible VMs (test): -$80
- Storage Optimization: -$15
- Scheduling (test): -$30
- **Estimated**: **~$1,305/month** (36% savings from on-demand)

### Cost Comparison

| Scenario | AWS | GCP | Difference |
|----------|-----|-----|------------|
| **On-Demand** | $2,340.74 | $2,025.18 | GCP 13% cheaper |
| **With Discounts** | $1,699.78 | $1,430.37 | GCP 16% cheaper |
| **With Optimizations** | ~$1,530 | ~$1,305 | GCP 15% cheaper |

**Winner**: **GCP** is consistently 13-16% cheaper due to:
1. Free GKE control plane ($146/month savings)
2. Lower compute costs (10-20% cheaper)
3. Lower storage costs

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

---

## Notes

- All costs are estimates based on current pricing (2026-01-10)
- Prices may vary by region (US East/Central used for calculations)
- Actual costs will depend on actual usage patterns
- Reserved Instances / Committed Use require 1-3 year commitments
- Spot / Preemptible instances can be interrupted (not suitable for all workloads)
- Hidden costs (scaling, growth) should be monitored and budgeted
- Cost optimization should be an ongoing process

---

**Document Prepared By**: Cloud Cartographer Project Team  
**Date**: 2026-01-10  
**Status**: Complete - Ready for Risk Assessment Phase
