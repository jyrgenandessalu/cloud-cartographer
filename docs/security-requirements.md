# Security Requirements Documentation

## Authentication & Access Management

### Service-to-Service Authentication

#### Backend → Database
- **Method**: Username/password authentication
- **Storage**: Kubernetes Secrets (encrypted at rest)
- **Rotation**: Password rotation every 90 days (recommended)
- **Connection**: 
  - Local: Plain connection (development only)
  - Production: TLS/SSL required
- **Credentials**:
  - Username: `postgres` (or custom service account)
  - Password: Strong password (16+ characters, stored in secrets)
  - Database: `postgres` (or environment-specific database)

#### Monitoring → Application Components
- **Prometheus → Exporters**:
  - **Method**: HTTP basic authentication (optional)
  - **Access**: Service-to-service within cluster
  - **Network**: Private network only
- **Grafana → Prometheus**:
  - **Method**: Service account or API key
  - **Access**: Read-only metrics queries
- **Postgres Exporter → Database**:
  - **Method**: Database credentials (same as backend)
  - **Access**: Read-only queries for metrics
  - **Permissions**: Limited to metrics-related tables/views

#### Future Cloud Services
- **Kubernetes Pods → Cloud Services**:
  - **AWS**: IAM Roles for Service Accounts (IRSA)
  - **GCP**: Workload Identity (service account binding)
  - **Principle**: Least privilege access
  - **Example**: Backend pod needs S3 read access for configs

### User Access Management

#### Frontend (Public Access)
- **Access**: Public internet (HTTPS required)
- **Authentication**: 
  - User registration: `POST /api/register`
  - User login: `POST /api/login` (returns JWT)
  - Session validation: `GET /api/session` (requires JWT)
- **Authorization**: JWT-based token validation
- **CORS**: Configured for specific origins only

#### Backend API (Public Access)
- **Access**: Public internet via load balancer (HTTPS required)
- **Authentication**: 
  - JWT token in Authorization header or cookie
  - Token validation on protected endpoints
- **Endpoints**:
  - Public: `/api/ping`, `/api/login`, `/api/register`
  - Protected: `/api/session` (requires valid JWT)
- **Rate Limiting**: Recommended (to prevent abuse)

#### Monitoring Stack (Private Access)
- **Prometheus**:
  - **Access**: VPN only (internal network)
  - **Authentication**: Basic auth or IAM-based
  - **Port**: 9090 (internal load balancer)
- **Grafana**:
  - **Access**: VPN only (internal network)
  - **Authentication**: 
    - Admin: Username/password (change default)
    - Users: LDAP/OAuth integration (optional)
  - **Port**: 3001 (internal load balancer)
- **Loki**: 
  - **Access**: Internal only (Promtail, Grafana)
  - **Port**: 3100 (no external access)

#### Database (No Direct Access)
- **Access**: Backend pods only
- **Authentication**: Username/password
- **Network**: Private subnet, no public IP
- **Admin Access**: Via VPN → Bastion host → Database (if needed)

### IAM Best Practices

#### AWS IAM Structure

**Separate Accounts:**
- **Test Account**: Test environment resources
- **Production Account**: Production environment resources
- **Shared Account**: Container registry, GitLab, VPN

**IAM Roles:**
- **Kubernetes Service Accounts** → IAM Roles (IRSA)
  - Backend pods: Read S3 configs, write CloudWatch logs
  - Monitoring pods: Read CloudWatch metrics (if needed)
- **Node Group Roles**:
  - EC2 instance role: ECR pull, CloudWatch logs, VPC access
- **User Roles**:
  - Developers: Read-only access to test environment
  - Admins: Full access to test, limited access to production
  - CI/CD: Deploy access to test and production

**Policies:**
- **Least Privilege**: Minimum required permissions
- **Resource-based**: Limit to specific resources (tags)
- **Condition-based**: Time-based, IP-based restrictions

#### GCP IAM Structure

**Separate Projects:**
- **Test Project**: Test environment resources
- **Production Project**: Production environment resources
- **Shared Project**: Container registry, GitLab, VPN

**Service Accounts:**
- **Workload Identity**: Kubernetes service accounts → GCP service accounts
  - Backend pods: Read Cloud Storage configs
  - Monitoring pods: Read Cloud Monitoring metrics
- **Node Service Accounts**:
  - GKE nodes: Artifact Registry pull, Cloud Logging, VPC access
- **User Accounts**:
  - Developers: Viewer access to test project
  - Admins: Editor access to test, limited access to production
  - CI/CD: Service account with deployment permissions

**Roles:**
- **Predefined Roles**: Use GCP predefined roles where possible
- **Custom Roles**: Create custom roles for specific needs
- **Resource Hierarchy**: Use folder/project structure for access control

### RBAC (Role-Based Access Control)

#### Kubernetes RBAC

**Service Accounts:**
- **Backend Service Account**: 
  - Permissions: Read secrets, read configmaps
  - Namespace: application namespace
- **Monitoring Service Account**:
  - Permissions: Read pods, read services (for service discovery)
  - Namespace: monitoring namespace

**User Roles:**
- **Developers**: 
  - Read access to test namespace
  - No access to production namespace
- **Admins**: 
  - Full access to test namespace
  - Limited access to production namespace (read-only monitoring)
- **CI/CD**:
  - Deploy access to test and production namespaces
  - Read access to secrets (for image pull)

## Network Security

### Data-in-Transit Protection

#### TLS/HTTPS Requirements

**Frontend (Public):**
- **Protocol**: HTTPS (TLS 1.2+)
- **Port**: 443
- **Certificates**: 
  - AWS: ACM (Amazon Certificate Manager)
  - GCP: Google-managed certificates
  - Let's Encrypt (alternative)
- **Certificate Renewal**: Automatic (managed certificates)
- **Cipher Suites**: Modern, secure ciphers only
- **HSTS**: Enable HTTP Strict Transport Security

**Backend API (Public):**
- **Protocol**: HTTPS (TLS 1.2+)
- **Port**: 443 (via load balancer)
- **Certificates**: Same as frontend
- **mTLS**: Optional for service-to-service (if needed)

**Database (Internal):**
- **Protocol**: TLS/SSL
- **Port**: 5432
- **Certificates**: 
  - AWS RDS: RDS-managed certificates
  - GCP Cloud SQL: Cloud SQL-managed certificates
- **Requirement**: TLS required in production (enforce SSL mode)

**Internal Services:**
- **Monitoring**: HTTPS recommended (TLS 1.2+)
- **Service Mesh**: Optional (Istio, Linkerd) for mTLS between pods

### Security Groups / Firewall Rules

#### AWS Security Groups

**Frontend Security Group:**
```
Inbound:
  - Port 80: 0.0.0.0/0 (HTTP redirect to HTTPS)
  - Port 443: 0.0.0.0/0 (HTTPS from internet)
Outbound:
  - Port 8080: Backend Security Group (API calls)
  - Port 443: 0.0.0.0/0 (external APIs if needed)
```

**Backend Security Group:**
```
Inbound:
  - Port 8080: Frontend Security Group only (API requests)
Outbound:
  - Port 5432: Database Security Group (database queries)
  - Port 443: 0.0.0.0/0 (external APIs if needed)
```

**Database Security Group:**
```
Inbound:
  - Port 5432: Backend Security Group only (database queries)
  - Port 5432: Postgres Exporter Security Group (metrics)
Outbound:
  - None (or specific if needed)
```

**Monitoring Security Group:**
```
Inbound:
  - Port 9090: VPN CIDR only (Prometheus access)
  - Port 3001: VPN CIDR only (Grafana access)
Outbound:
  - Port 5432: Database Security Group (Postgres Exporter)
  - Port 443: 0.0.0.0/0 (external APIs if needed)
```

#### GCP Firewall Rules

**Frontend Firewall Rule:**
```
Name: allow-frontend-https
Direction: Ingress
Source: 0.0.0.0/0
Ports: 80, 443
Target Tags: frontend
```

**Backend Firewall Rule:**
```
Name: allow-backend-from-frontend
Direction: Ingress
Source: frontend-tag
Ports: 8080
Target Tags: backend
```

**Database Firewall Rule:**
```
Name: allow-db-from-backend
Direction: Ingress
Source: backend-tag
Ports: 5432
Target Tags: database
```

**Monitoring Firewall Rule:**
```
Name: allow-monitoring-from-vpn
Direction: Ingress
Source: VPN CIDR
Ports: 9090, 3001
Target Tags: monitoring
```

### VPN Requirements

#### Purpose
- Access private services (Prometheus, Grafana)
- Database administration (if needed)
- Kubernetes cluster management
- Secure access to internal resources

#### VPN Options

**AWS Client VPN:**
- **Type**: Managed VPN service
- **Protocol**: OpenVPN
- **Authentication**: 
  - Certificate-based (mutual TLS)
  - Active Directory integration (optional)
- **Cost**: ~$0.10 per hour + data transfer
- **Pros**: Managed, easy setup, integrates with AWS
- **Cons**: Higher cost, AWS-specific

**Self-Managed Wireguard:**
- **Type**: Self-hosted VPN server
- **Protocol**: Wireguard (modern, fast)
- **Authentication**: Public key cryptography
- **Cost**: EC2 instance cost (~$10-20/month)
- **Pros**: Lower cost, open-source, fast
- **Cons**: Requires management, setup complexity

**Third-Party VPN:**
- **Options**: OpenVPN Access Server, Tailscale
- **Cost**: Varies
- **Pros**: Managed service, cross-cloud
- **Cons**: Additional vendor dependency

#### VPN Configuration

**Network Access:**
- **CIDR**: Dedicated VPN subnet (e.g., 10.0.100.0/24)
- **Routes**: 
  - Private subnets (10.0.0.0/16)
  - Kubernetes pod network (if needed)
- **DNS**: Private DNS zone resolution

**Access Control:**
- **Users**: IAM-based authentication
- **Permissions**: Least privilege (read-only for developers)
- **Audit**: Log all VPN connections

**Security:**
- **Encryption**: Strong encryption (AES-256)
- **Key Rotation**: Regular key rotation (90 days)
- **MFA**: Multi-factor authentication (recommended)

### Network Segmentation

#### Subnet Architecture

**Public Subnets:**
- **Purpose**: Internet-facing resources
- **Resources**: 
  - External load balancer
  - Frontend pods (if needed)
  - NAT Gateway
- **Internet Gateway**: Required
- **Route Table**: Routes to internet gateway

**Private Subnets:**
- **Purpose**: Internal resources
- **Resources**: 
  - Backend pods
  - Database (if in VPC)
  - Monitoring stack
  - Internal load balancers
- **NAT Gateway**: Required for outbound internet access
- **Route Table**: Routes to NAT gateway

**Database Subnet (Isolated):**
- **Purpose**: Database isolation
- **Resources**: 
  - Database instances
  - Database read replicas
- **Access**: Backend security group only
- **No Internet**: No NAT gateway (fully isolated)

#### Network Policies (Kubernetes)

**Frontend Namespace:**
```yaml
Allow:
  - Egress to Backend namespace (port 8080)
  - Egress to internet (port 443)
Deny:
  - All other traffic
```

**Backend Namespace:**
```yaml
Allow:
  - Ingress from Frontend namespace (port 8080)
  - Egress to Database (port 5432)
  - Egress to internet (port 443)
Deny:
  - All other traffic
```

**Monitoring Namespace:**
```yaml
Allow:
  - Egress to all namespaces (for scraping)
  - Ingress from VPN (ports 9090, 3001)
Deny:
  - Ingress from application namespaces
```

## Encryption Requirements

### Data at Rest Encryption

#### Database Encryption
- **Requirement**: Encryption enabled
- **Method**: 
  - AWS: RDS encryption (AES-256) using AWS KMS
  - GCP: Cloud SQL encryption using Cloud KMS
- **Key Management**: 
  - AWS: AWS KMS (customer-managed key recommended)
  - GCP: Cloud KMS (customer-managed key recommended)
- **Scope**: 
  - Database storage
  - Automated backups
  - Read replicas
  - Snapshots

#### Storage Volume Encryption
- **EBS Volumes (AWS)**: 
  - Encryption: Enabled by default (or explicit)
  - Method: AES-256
  - Key: AWS KMS (customer-managed or AWS-managed)
- **Persistent Disks (GCP)**: 
  - Encryption: Enabled by default
  - Method: AES-256
  - Key: Google-managed or customer-managed (Cloud KMS)

#### Object Storage Encryption
- **S3 (AWS)**: 
  - Encryption: AES-256 (SSE-S3) or KMS (SSE-KMS)
  - Buckets: Logs, backups, artifacts
- **Cloud Storage (GCP)**: 
  - Encryption: Google-managed encryption (default)
  - Option: Customer-managed encryption keys (CMEK)

#### Container Registry Encryption
- **ECR (AWS)**: Encryption at rest (AES-256)
- **Artifact Registry (GCP)**: Encryption at rest (default)

### Data in Transit Encryption

#### Application Traffic
- **Frontend → Users**: HTTPS (TLS 1.2+)
- **Backend → Users**: HTTPS (TLS 1.2+)
- **Frontend → Backend**: HTTPS (TLS 1.2+)

#### Database Traffic
- **Backend → Database**: TLS/SSL required
- **Postgres Exporter → Database**: TLS/SSL required
- **Connection String**: `sslmode=require` (production)

#### Internal Service Traffic
- **Monitoring**: HTTPS recommended
- **Service Mesh**: mTLS for pod-to-pod communication (optional)

#### VPN Traffic
- **VPN → Cloud**: Encrypted tunnel (AES-256)
- **Protocol**: OpenVPN, Wireguard, or IPSec

## Cloud vs On-Premises Security Challenges

### Security Challenges in Cloud Migration

Migrating from on-premises infrastructure to the cloud introduces unique security challenges that differ from traditional on-premises security models. Understanding these challenges is crucial for a secure migration.

#### 1. Shared Responsibility Model

**Challenge**: Cloud providers follow a "shared responsibility" model where security is divided between the provider and the customer.

**On-Premises**:
- **Full Control**: You are responsible for ALL security (physical, network, OS, application)
- **Isolation**: Complete physical and network isolation
- **Visibility**: Direct access to all infrastructure

**Cloud**:
- **Provider Responsibility**: Physical security, infrastructure security, hypervisor security
- **Customer Responsibility**: OS security, application security, data encryption, access control
- **Shared Responsibility**: Network security, identity management

**Our Approach**:
- **Provider Handles**: Physical data center security, infrastructure hardening
- **We Handle**: Application security, IAM policies, encryption keys, network segmentation
- **Shared**: Network security groups, firewall rules

#### 2. Network Security Complexity

**Challenge**: Cloud networks are more complex with multiple layers (VPC, subnets, security groups, load balancers).

**On-Premises**:
- **Simple Network**: Direct physical connections, simple firewall rules
- **Physical Security**: Network isolation through physical separation
- **Direct Control**: Direct access to network equipment

**Cloud**:
- **Virtual Networks**: VPCs, subnets, security groups, network ACLs
- **Multiple Layers**: Internet Gateway, NAT Gateway, Load Balancers, VPN
- **Complex Rules**: Security groups, firewall rules, route tables

**Our Approach**:
- **Network Segmentation**: Separate VPCs for test, production, shared resources
- **Security Groups**: Least privilege access (only required ports)
- **Private Subnets**: No public IPs for internal services
- **VPN Access**: Secure access to private resources

#### 3. Identity and Access Management (IAM)

**Challenge**: Cloud IAM is more complex with roles, policies, and service accounts.

**On-Premises**:
- **Simple Auth**: Username/password, LDAP/Active Directory
- **Direct Access**: SSH/RDP to servers
- **Limited Roles**: Basic user/admin roles

**Cloud**:
- **Complex IAM**: Roles, policies, service accounts, federated identity
- **Least Privilege**: Granular permissions required
- **Service-to-Service**: IAM roles for service accounts (IRSA, Workload Identity)

**Our Approach**:
- **Separate Accounts**: Test, production, shared resource accounts
- **IAM Roles**: Service accounts with minimal required permissions
- **MFA**: Multi-factor authentication for all admin access
- **Regular Audits**: Review and rotate access credentials

#### 4. Data Encryption and Key Management

**Challenge**: Encryption requirements are more complex in cloud with key management services.

**On-Premises**:
- **Simple Encryption**: Full disk encryption, database encryption
- **Key Storage**: Keys stored on-premises (secure vault)
- **Direct Control**: Complete control over encryption keys

**Cloud**:
- **Multiple Encryption Points**: At rest, in transit, in use
- **Key Management**: Cloud KMS (AWS KMS, GCP Cloud KMS)
- **Key Rotation**: Automated key rotation required
- **Compliance**: Encryption requirements for compliance (GDPR, HIPAA)

**Our Approach**:
- **Encryption at Rest**: All storage encrypted (database, volumes, object storage)
- **Encryption in Transit**: TLS 1.2+ for all communications
- **Key Management**: Customer-managed keys (CMK) for sensitive data
- **Key Rotation**: Automated rotation every 90 days

#### 5. Compliance and Regulatory Requirements

**Challenge**: Cloud compliance requires understanding provider certifications and customer responsibilities.

**On-Premises**:
- **Full Control**: You control all compliance aspects
- **Audits**: Direct access for compliance audits
- **Data Location**: Data stays on-premises

**Cloud**:
- **Provider Certifications**: SOC 2, ISO 27001, PCI DSS (provider handles)
- **Customer Compliance**: Application-level compliance (we handle)
- **Data Residency**: Data may be stored in different regions
- **Audit Access**: Cloud provider audit logs and reports

**Our Approach**:
- **Compliance Mapping**: Map requirements to cloud services
- **Data Residency**: Ensure data stays in required regions
- **Audit Logs**: Enable CloudTrail/Cloud Audit Logs
- **Regular Reviews**: Quarterly compliance reviews

#### 6. Visibility and Monitoring

**Challenge**: Cloud environments require different monitoring approaches than on-premises.

**On-Premises**:
- **Direct Monitoring**: Direct access to servers, network equipment
- **Simple Logs**: Log files on servers
- **Network Monitoring**: Direct network packet capture

**Cloud**:
- **Distributed Systems**: Services across multiple regions, availability zones
- **Cloud-Native Monitoring**: CloudWatch, Cloud Monitoring, Prometheus
- **Log Aggregation**: Centralized logging (CloudWatch Logs, Loki)
- **Network Monitoring**: VPC Flow Logs, network insights

**Our Approach**:
- **Centralized Monitoring**: Prometheus, Grafana for application metrics
- **Log Aggregation**: Loki for centralized log storage (1-year retention)
- **Cloud Monitoring**: CloudWatch/Cloud Monitoring for infrastructure
- **Alerting**: Multi-level alerts for security events

#### 7. Incident Response

**Challenge**: Cloud incident response requires different procedures than on-premises.

**On-Premises**:
- **Direct Access**: Physical access to servers for investigation
- **Network Isolation**: Disconnect from network easily
- **Forensics**: Direct access to disk images, memory dumps

**Cloud**:
- **Remote Access**: VPN access required for private resources
- **Network Isolation**: Security groups, network ACLs for isolation
- **Forensics**: Cloud provider tools (VPC Flow Logs, CloudTrail)
- **Data Export**: May need to export data for analysis

**Our Approach**:
- **Incident Response Plan**: Documented procedures for cloud incidents
- **Access Procedures**: VPN access for security team
- **Log Retention**: 1-year log retention for forensics
- **Regular Drills**: Quarterly incident response drills

### Security Best Practices for Cloud Migration

1. **Start with Security**: Design security into architecture from the beginning
2. **Least Privilege**: Grant minimum required permissions
3. **Defense in Depth**: Multiple security layers (network, application, data)
4. **Encryption Everywhere**: Encrypt data at rest and in transit
5. **Regular Audits**: Review security configurations regularly
6. **Automation**: Use Infrastructure as Code for consistent security
7. **Monitoring**: Continuous security monitoring and alerting
8. **Training**: Train team on cloud security best practices

### Comparison Summary

| Aspect | On-Premises | Cloud | Our Approach |
|--------|-------------|-------|--------------|
| **Physical Security** | Your responsibility | Provider handles | Trust provider certifications |
| **Network Security** | Simple firewall | Complex (VPC, security groups) | Network segmentation, security groups |
| **Access Control** | Simple (SSH/RDP) | Complex (IAM, roles) | IAM with least privilege |
| **Encryption** | Full disk encryption | Multiple layers (at rest, in transit) | Encrypt everything |
| **Compliance** | Full control | Shared responsibility | Map requirements, use provider certs |
| **Monitoring** | Direct server access | Cloud-native tools | Prometheus, Grafana, CloudWatch |
| **Incident Response** | Physical access | Remote access (VPN) | Documented procedures, VPN access |

**Key Insight**: Cloud security requires a shift from physical security to logical security (IAM, encryption, network segmentation), with shared responsibility between provider and customer. Proper planning and implementation of cloud security best practices can result in better security than on-premises.

## Cloud Security Mechanisms Explained

### Understanding Different Cloud Security Mechanisms

Cloud providers offer various security mechanisms, each serving different purposes. Understanding when and how to use them is crucial for secure cloud deployments.

#### 1. Identity and Access Management (IAM)

**What It Is**: System for managing user identities, roles, and permissions in the cloud.

**How It Works**:
- **Users**: Individual accounts (developers, admins)
- **Roles**: Collections of permissions (read-only, admin, developer)
- **Policies**: JSON documents defining what actions are allowed/denied
- **Service Accounts**: Non-human identities for applications/services

**When to Use**:
- **User Access**: Grant developers access to test environment
- **Service Access**: Allow backend pods to read S3 buckets
- **Admin Access**: Restrict production access to senior engineers

**Our Implementation**:
- Separate IAM roles for test, production, shared resources
- Service accounts for Kubernetes pods (IRSA for AWS, Workload Identity for GCP)
- Least privilege: Minimum required permissions only

**Example**: Backend pod needs to read config from S3. Instead of storing AWS credentials, we use IAM Role for Service Account (IRSA) to grant the pod temporary credentials.

#### 2. Security Groups / Firewall Rules

**What It Is**: Virtual firewalls that control inbound and outbound traffic to resources.

**How It Works**:
- **Security Groups (AWS)**: Stateful firewall rules attached to resources
- **Firewall Rules (GCP)**: Network-level firewall rules
- **Rules**: Allow/deny traffic based on port, protocol, source IP

**When to Use**:
- **Network Segmentation**: Isolate services (database only accessible from backend)
- **Public Access Control**: Allow HTTPS (443) from internet, deny other ports
- **Internal Communication**: Allow communication between services

**Our Implementation**:
- Frontend: Allow 80, 443 from internet
- Backend: Allow 8080 from load balancer only
- Database: Allow 5432 from backend only
- Monitoring: Allow 9090, 3001 from VPN only

**Example**: Database security group only allows PostgreSQL (port 5432) traffic from backend security group, blocking all other access.

#### 3. Virtual Private Cloud (VPC) / Virtual Network

**What It Is**: Isolated virtual network in the cloud, logically separated from other networks.

**How It Works**:
- **VPC (AWS) / VNet (Azure) / VPC (GCP)**: Isolated network environment
- **Subnets**: Logical divisions within VPC (public/private)
- **Route Tables**: Control traffic routing between subnets
- **Internet Gateway**: Provides internet access to public subnets
- **NAT Gateway**: Provides outbound internet for private subnets

**When to Use**:
- **Network Isolation**: Separate test and production environments
- **Private Resources**: Keep database and monitoring in private subnets
- **Public Resources**: Frontend and load balancers in public subnets

**Our Implementation**:
- Separate VPCs for test, production, shared resources
- Public subnets: Frontend, load balancers
- Private subnets: Backend, database, monitoring
- NAT Gateway for outbound internet from private subnets

**Example**: Database is in a private subnet with no internet gateway, ensuring it's only accessible from within the VPC.

#### 4. Encryption

**What It Is**: Converting data into unreadable format to protect it from unauthorized access.

**How It Works**:
- **Encryption at Rest**: Data encrypted when stored (database, volumes, object storage)
- **Encryption in Transit**: Data encrypted when transmitted (TLS/SSL)
- **Key Management**: Encryption keys managed by KMS (Key Management Service)

**When to Use**:
- **Sensitive Data**: Always encrypt databases, backups, logs
- **Compliance**: Required for GDPR, HIPAA, PCI DSS
- **Data in Transit**: Always use TLS/HTTPS for external communications

**Our Implementation**:
- Database: Encryption at rest (AWS KMS, GCP Cloud KMS)
- Storage: All volumes and object storage encrypted
- Network: TLS 1.2+ for all external communications
- Backups: Encrypted backups stored in S3/Cloud Storage

**Example**: Database stores user passwords. Encryption at rest ensures that even if someone gains physical access to storage, data is unreadable without encryption keys.

#### 5. VPN (Virtual Private Network)

**What It Is**: Encrypted tunnel connecting your network to cloud resources.

**How It Works**:
- **Site-to-Site VPN**: Connect on-premises network to cloud
- **Client VPN**: Individual users connect to cloud resources
- **Encryption**: All traffic encrypted (AES-256)
- **Authentication**: IAM-based or certificate-based

**When to Use**:
- **Private Access**: Access private resources (monitoring, database admin)
- **Secure Connection**: Encrypt all traffic between client and cloud
- **Compliance**: Meet requirements for secure remote access

**Our Implementation**:
- Client VPN for developers to access Prometheus, Grafana
- Site-to-Site VPN for on-premises integration (if needed)
- IAM-based authentication
- TLS/IPSEC encryption

**Example**: Developer connects via VPN to access Grafana dashboard. All traffic is encrypted, and access is authenticated via IAM.

#### 6. Secrets Management

**What It Is**: Secure storage and management of sensitive information (passwords, API keys, certificates).

**How It Works**:
- **AWS Secrets Manager / GCP Secret Manager**: Managed service for secrets
- **Kubernetes Secrets**: Encrypted storage in Kubernetes
- **Rotation**: Automatic secret rotation
- **Access Control**: IAM-based access to secrets

**When to Use**:
- **Database Credentials**: Store database passwords securely
- **API Keys**: Store third-party API keys
- **Certificates**: Store TLS certificates
- **Any Sensitive Data**: Passwords, tokens, keys

**Our Implementation**:
- Kubernetes Secrets for database credentials
- Cloud Secret Manager for API keys
- Automatic rotation every 90 days
- IAM-based access control

**Example**: Database password stored in Kubernetes Secret. Pods access it via mounted volume, and secret is encrypted at rest. Password rotates automatically every 90 days.

#### 7. Network Access Control Lists (NACLs)

**What It Is**: Stateless firewall rules at subnet level (additional layer to security groups).

**How It Works**:
- **Stateless**: Each rule evaluated independently (unlike stateful security groups)
- **Subnet Level**: Applied to all resources in subnet
- **Rules**: Allow/deny traffic based on IP, port, protocol

**When to Use**:
- **Additional Layer**: Defense in depth (security groups + NACLs)
- **Subnet-Level Control**: Apply rules to entire subnet
- **Compliance**: Meet requirements for network segmentation

**Our Implementation**:
- NACLs as additional security layer
- Deny all by default, allow only required traffic
- Complement security groups (not replace)

**Example**: Private subnet NACL denies all inbound traffic from internet, allowing only traffic from public subnet (load balancer).

#### 8. Web Application Firewall (WAF)

**What It Is**: Firewall that filters HTTP/HTTPS traffic based on rules (SQL injection, XSS protection).

**How It Works**:
- **Rule-Based Filtering**: Block traffic matching attack patterns
- **Managed Rules**: Pre-configured rules for common attacks
- **Custom Rules**: Define custom filtering rules
- **Rate Limiting**: Limit requests per IP

**When to Use**:
- **Public-Facing Applications**: Protect frontend and API from attacks
- **Compliance**: Required for PCI DSS (if handling payments)
- **DDoS Protection**: Mitigate distributed denial-of-service attacks

**Our Implementation**:
- WAF in front of load balancer
- Managed rules for OWASP Top 10
- Rate limiting for API endpoints
- Custom rules for application-specific protection

**Example**: WAF blocks SQL injection attempts by detecting SQL patterns in request parameters, protecting backend API.

### Security Mechanism Selection Guide

| Mechanism | Use Case | Our Implementation |
|-----------|----------|-------------------|
| **IAM** | Access control | Separate roles for test/prod, service accounts for pods |
| **Security Groups** | Network firewall | Least privilege rules for each service |
| **VPC** | Network isolation | Separate VPCs for environments, public/private subnets |
| **Encryption** | Data protection | Encrypt at rest and in transit, KMS for key management |
| **VPN** | Secure access | Client VPN for monitoring access |
| **Secrets Management** | Credential storage | Kubernetes Secrets, automatic rotation |
| **NACLs** | Subnet-level firewall | Additional layer for defense in depth |
| **WAF** | Application protection | Protect frontend and API from attacks |

**Key Insight**: Use multiple security mechanisms in layers (defense in depth). IAM controls access, security groups control network traffic, encryption protects data, VPN provides secure access. Each mechanism addresses different aspects of security.

## Security Compliance

### No Public IPs Policy

**Resources that MUST NOT have public IPs:**
- Kubernetes control plane
- Kubernetes nodes (worker nodes)
- Database instances
- Internal load balancers
- Monitoring services (Prometheus, Grafana)

**Resources that CAN have public IPs:**
- External load balancers (for frontend/backend)
- NAT Gateways (for outbound internet access)
- VPN endpoints (if using AWS Client VPN)

### Security Monitoring

#### Logging
- **CloudTrail (AWS) / Cloud Audit Logs (GCP)**: All API calls logged
- **VPC Flow Logs**: Network traffic logging
- **Application Logs**: Centralized in Loki (1-year retention)
- **Security Events**: Alert on suspicious activity

#### Monitoring
- **Failed Login Attempts**: Alert on multiple failures
- **Unauthorized Access Attempts**: Alert on security group violations
- **Certificate Expiration**: Alert before expiration
- **Unusual Traffic Patterns**: Alert on anomalies

### Security Best Practices Summary

1. **Separate Accounts/Projects**: Test, Production, Shared
2. **Least Privilege**: Minimum required permissions
3. **Encryption**: All data at rest and in transit
4. **No Public IPs**: For control plane, nodes, database
5. **VPN Access**: For private services
6. **TLS Everywhere**: HTTPS for all public-facing services
7. **Regular Updates**: Keep all components updated
8. **Security Scanning**: Container image scanning, vulnerability scanning
9. **Backup Encryption**: Encrypted backups
10. **Access Auditing**: Log all access attempts

## Notes

- Security requirements are based on best practices and project requirements
- Some requirements may vary based on compliance needs (HIPAA, PCI-DSS, etc.)
- Security should be implemented in layers (defense in depth)
- Regular security audits and penetration testing recommended
- Security configurations should be tested in test environment before production
