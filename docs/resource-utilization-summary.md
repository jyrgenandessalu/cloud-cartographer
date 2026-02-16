# Resource Utilization Summary - Baseline Measurements

**Measurement Date**: 2026-01-10  
**Duration**: 30 minutes  
**Measurement Interval**: 30 seconds  
**Total Measurements**: 60  
**Environment**: Local development (Docker Desktop on Windows/WSL2)

## Measurement Methodology

- **Tool**: Automated script (`scripts/collect-metrics.py`)
- **Data Source**: Docker stats (CPU, RAM, Network) + Prometheus (Database metrics)
- **Conditions**: Baseline - no external load, only monitoring stack running
- **Measurement Approach**: Continuous sampling every 30 seconds over 30 minutes

## CPU Usage Summary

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

## RAM Usage Summary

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

## Network Traffic Summary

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

## Database Performance Summary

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

## Disk I/O Patterns

*Note: Disk I/O metrics not collected in baseline. To be measured during load testing.*

## Performance Bottlenecks Identified

### Baseline (No Load)
- **No significant bottlenecks** at idle
- Database CPU usage (5.4% avg) is highest but still very low
- All components well within resource limits
- Network traffic is primarily monitoring-related

### Expected Bottlenecks Under Load
- **Database**: Likely to be the bottleneck under load (highest baseline CPU)
- **Backend**: May need more CPU/RAM under concurrent user load
- **Network**: External traffic will increase significantly with user load

## Load Test Results

### Normal Load Test (10 Concurrent Users)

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

### Peak Load Test (1000 Concurrent Users)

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

## Performance Comparison: Baseline vs Load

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

## Next Steps

1. ✅ **Baseline measurements complete**
2. ✅ **Load tests complete**
3. **Measure resource usage during load tests** (run metrics collection during load test)
4. **Document findings** in Infrastructure Analysis Report
5. **Identify scaling requirements** based on peak load performance

## Notes

- Measurements taken with no external user traffic
- Monitoring stack overhead is included in measurements
- Database size will grow with user registrations and sessions
- Network traffic will increase significantly with actual user load
- These baseline metrics will be used to size cloud resources
