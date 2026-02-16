#!/usr/bin/env python3
"""
Automated Metrics Collection Script
Collects baseline performance metrics from Prometheus
"""

import requests
import time
import json
from datetime import datetime
from typing import Dict, List

PROMETHEUS_URL = "http://localhost:9090"
DURATION_MINUTES = 30
INTERVAL_SECONDS = 30
USE_DOCKER_STATS = True  # Use Docker stats directly since Prometheus doesn't have container metrics

def query_prometheus(query: str) -> Dict:
    """Query Prometheus API"""
    try:
        response = requests.get(
            f"{PROMETHEUS_URL}/api/v1/query",
            params={"query": query},
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error querying Prometheus: {e}")
        return {"status": "error", "data": {"result": []}}

def get_container_metrics(container_name: str) -> Dict:
    """Get CPU and RAM metrics for a container using Docker stats directly"""
    metrics = {}
    
    try:
        import subprocess
        # Get Docker stats for the container
        result = subprocess.run(
            ["docker", "stats", "--no-stream", "--format", "{{.CPUPerc}}\t{{.MemUsage}}", container_name],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            parts = result.stdout.strip().split('\t')
            if len(parts) >= 2:
                cpu_str = parts[0].replace('%', '').strip()
                mem_str = parts[1].split('/')[0].strip()
                try:
                    if cpu_str:
                        metrics["cpu_percent"] = round(float(cpu_str), 2)
                    # Parse memory (e.g., "50MiB" or "1.5GiB")
                    if mem_str:
                        if 'GiB' in mem_str:
                            mem_value = float(mem_str.replace('GiB', '').strip()) * 1024
                        elif 'MiB' in mem_str:
                            mem_value = float(mem_str.replace('MiB', '').strip())
                        elif 'KiB' in mem_str:
                            mem_value = float(mem_str.replace('KiB', '').strip()) / 1024
                        elif 'B' in mem_str:
                            mem_value = float(mem_str.replace('B', '').strip()) / 1024 / 1024
                        else:
                            mem_value = float(mem_str) / 1024 / 1024
                        metrics["ram_mb"] = round(mem_value, 2)
                except (ValueError, AttributeError) as e:
                    pass
    except Exception as e:
        pass
    
    return metrics

def get_network_metrics(container_name: str) -> Dict:
    """Get network traffic metrics using Docker stats"""
    metrics = {}
    
    try:
        import subprocess
        result = subprocess.run(
            ["docker", "stats", "--no-stream", "--format", "{{.NetIO}}", container_name],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            net_io = result.stdout.strip()
            # Format: "1.5MB / 500KB" or "1.2GiB / 300MiB"
            if '/' in net_io:
                rx_str, tx_str = net_io.split('/', 1)
                rx_str = rx_str.strip()
                tx_str = tx_str.strip()
                
                # Parse RX
                try:
                    if 'GiB' in rx_str or 'GB' in rx_str:
                        rx_value = float(rx_str.replace('GiB', '').replace('GB', '').strip()) * 1024
                    elif 'MiB' in rx_str or 'MB' in rx_str:
                        rx_value = float(rx_str.replace('MiB', '').replace('MB', '').strip())
                    elif 'KiB' in rx_str or 'KB' in rx_str:
                        rx_value = float(rx_str.replace('KiB', '').replace('KB', '').strip()) / 1024
                    else:
                        rx_value = float(rx_str.replace('B', '').strip()) / 1024 / 1024
                    metrics["network_rx_mbps"] = round(rx_value, 4)
                except (ValueError, AttributeError):
                    metrics["network_rx_mbps"] = 0
                
                # Parse TX
                try:
                    if 'GiB' in tx_str or 'GB' in tx_str:
                        tx_value = float(tx_str.replace('GiB', '').replace('GB', '').strip()) * 1024
                    elif 'MiB' in tx_str or 'MB' in tx_str:
                        tx_value = float(tx_str.replace('MiB', '').replace('MB', '').strip())
                    elif 'KiB' in tx_str or 'KB' in tx_str:
                        tx_value = float(tx_str.replace('KiB', '').replace('KB', '').strip()) / 1024
                    else:
                        tx_value = float(tx_str.replace('B', '').strip()) / 1024 / 1024
                    metrics["network_tx_mbps"] = round(tx_value, 4)
                except (ValueError, AttributeError):
                    metrics["network_tx_mbps"] = 0
            else:
                metrics["network_rx_mbps"] = 0
                metrics["network_tx_mbps"] = 0
        else:
            metrics["network_rx_mbps"] = 0
            metrics["network_tx_mbps"] = 0
    except Exception:
        metrics["network_rx_mbps"] = 0
        metrics["network_tx_mbps"] = 0
    
    return metrics

def get_database_metrics() -> Dict:
    """Get PostgreSQL database metrics"""
    metrics = {}
    
    # Active connections
    conn_query = 'pg_stat_database_numbackends{datname="postgres"}'
    conn_result = query_prometheus(conn_query)
    if conn_result.get("status") == "success" and conn_result["data"]["result"]:
        conn_value = float(conn_result["data"]["result"][0]["value"][1])
        metrics["active_connections"] = int(conn_value)
    
    # Database size (MB)
    size_query = 'pg_database_size_bytes{datname="postgres"} / 1024 / 1024'
    size_result = query_prometheus(size_query)
    if size_result.get("status") == "success" and size_result["data"]["result"]:
        size_value = float(size_result["data"]["result"][0]["value"][1])
        metrics["db_size_mb"] = round(size_value, 2)
    
    return metrics

def collect_metrics() -> List[Dict]:
    """Collect metrics over time"""
    containers = [
        "cloud-cartographer-frontend-1",
        "cloud-cartographer-backend-1",
        "cloud-cartographer-db-1",
        "prometheus",
        "grafana",
        "loki"
    ]
    
    measurements = []
    iterations = (DURATION_MINUTES * 60) // INTERVAL_SECONDS
    
    print(f"Collecting metrics for {DURATION_MINUTES} minutes (every {INTERVAL_SECONDS}s)...")
    print(f"Total measurements: {iterations}")
    print("=" * 60)
    
    for i in range(iterations):
        timestamp = datetime.now().isoformat()
        measurement = {
            "timestamp": timestamp,
            "iteration": i + 1,
            "containers": {}
        }
        
        for container in containers:
            short_name = container.replace("cloud-cartographer-", "").replace("-1", "")
            print(f"[{i+1}/{iterations}] Collecting {short_name}...", end="\r")
            
            container_metrics = get_container_metrics(container)
            network_metrics = get_network_metrics(container)
            
            measurement["containers"][container] = {
                **container_metrics,
                **network_metrics
            }
        
        # Database metrics
        db_metrics = get_database_metrics()
        measurement["database"] = db_metrics
        
        measurements.append(measurement)
        
        if i < iterations - 1:
            time.sleep(INTERVAL_SECONDS)
    
    print("\n" + "=" * 60)
    print("Collection complete!")
    
    return measurements

def calculate_statistics(measurements: List[Dict]) -> Dict:
    """Calculate average and peak values"""
    stats = {
        "containers": {},
        "database": {}
    }
    
    # Collect all values for each container
    container_data = {}
    for measurement in measurements:
        for container, metrics in measurement["containers"].items():
            if container not in container_data:
                container_data[container] = {
                    "cpu": [],
                    "ram": [],
                    "network_rx": [],
                    "network_tx": []
                }
            
            if "cpu_percent" in metrics:
                container_data[container]["cpu"].append(metrics["cpu_percent"])
            if "ram_mb" in metrics:
                container_data[container]["ram"].append(metrics["ram_mb"])
            if "network_rx_mbps" in metrics:
                container_data[container]["network_rx"].append(metrics["network_rx_mbps"])
            if "network_tx_mbps" in metrics:
                container_data[container]["network_tx"].append(metrics["network_tx_mbps"])
    
    # Calculate stats for each container
    for container, data in container_data.items():
        stats["containers"][container] = {
            "cpu": {
                "average": round(sum(data["cpu"]) / len(data["cpu"]), 2) if data["cpu"] else 0,
                "peak": round(max(data["cpu"]), 2) if data["cpu"] else 0,
                "min": round(min(data["cpu"]), 2) if data["cpu"] else 0
            },
            "ram": {
                "average": round(sum(data["ram"]) / len(data["ram"]), 2) if data["ram"] else 0,
                "peak": round(max(data["ram"]), 2) if data["ram"] else 0,
                "min": round(min(data["ram"]), 2) if data["ram"] else 0
            },
            "network_rx": {
                "average": round(sum(data["network_rx"]) / len(data["network_rx"]), 4) if data["network_rx"] else 0,
                "peak": round(max(data["network_rx"]), 4) if data["network_rx"] else 0
            },
            "network_tx": {
                "average": round(sum(data["network_tx"]) / len(data["network_tx"]), 4) if data["network_tx"] else 0,
                "peak": round(max(data["network_tx"]), 4) if data["network_tx"] else 0
            }
        }
    
    # Database stats
    db_connections = [m["database"].get("active_connections", 0) for m in measurements if "database" in m]
    db_sizes = [m["database"].get("db_size_mb", 0) for m in measurements if "database" in m]
    
    stats["database"] = {
        "connections": {
            "average": round(sum(db_connections) / len(db_connections), 2) if db_connections else 0,
            "peak": max(db_connections) if db_connections else 0
        },
        "size_mb": {
            "current": db_sizes[-1] if db_sizes else 0,
            "growth": round(db_sizes[-1] - db_sizes[0], 2) if len(db_sizes) > 1 else 0
        }
    }
    
    return stats

def print_summary(stats: Dict):
    """Print formatted summary"""
    print("\n" + "=" * 60)
    print("RESOURCE UTILIZATION SUMMARY")
    print("=" * 60)
    
    print("\n📊 CPU Usage (%):")
    print(f"{'Container':<35} {'Average':<12} {'Peak':<12} {'Min':<12}")
    print("-" * 70)
    for container, data in stats["containers"].items():
        name = container.replace("cloud-cartographer-", "").replace("-1", "")
        print(f"{name:<35} {data['cpu']['average']:<12} {data['cpu']['peak']:<12} {data['cpu']['min']:<12}")
    
    print("\n💾 RAM Usage (MB):")
    print(f"{'Container':<35} {'Average':<12} {'Peak':<12} {'Min':<12}")
    print("-" * 70)
    for container, data in stats["containers"].items():
        name = container.replace("cloud-cartographer-", "").replace("-1", "")
        print(f"{name:<35} {data['ram']['average']:<12} {data['ram']['peak']:<12} {data['ram']['min']:<12}")
    
    print("\n🌐 Network Traffic (MB/s):")
    print(f"{'Container':<35} {'RX Avg':<12} {'RX Peak':<12} {'TX Avg':<12} {'TX Peak':<12}")
    print("-" * 90)
    for container, data in stats["containers"].items():
        name = container.replace("cloud-cartographer-", "").replace("-1", "")
        print(f"{name:<35} {data['network_rx']['average']:<12} {data['network_rx']['peak']:<12} {data['network_tx']['average']:<12} {data['network_tx']['peak']:<12}")
    
    print("\n🗄️  Database Metrics:")
    print(f"Active Connections - Average: {stats['database']['connections']['average']}, Peak: {stats['database']['connections']['peak']}")
    print(f"Database Size - Current: {stats['database']['size_mb']['current']} MB, Growth: {stats['database']['size_mb']['growth']} MB")
    print("=" * 60)

def main():
    print("=" * 60)
    print("Cloud Cartographer - Automated Metrics Collection")
    print("=" * 60)
    print(f"Prometheus URL: {PROMETHEUS_URL}")
    print(f"Duration: {DURATION_MINUTES} minutes")
    print(f"Interval: {INTERVAL_SECONDS} seconds")
    print("\nMake sure Prometheus is running and accessible!")
    print("Press Ctrl+C to stop early\n")
    
    try:
        # Test Prometheus connection
        test = query_prometheus("up")
        if test.get("status") != "success":
            print("❌ Cannot connect to Prometheus. Is it running?")
            return
        
        # Collect metrics
        measurements = collect_metrics()
        
        # Calculate statistics
        stats = calculate_statistics(measurements)
        
        # Print summary
        print_summary(stats)
        
        # Save to file
        output_file = f"metrics_baseline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump({
                "summary": stats,
                "raw_measurements": measurements
            }, f, indent=2)
        
        print(f"\n✅ Results saved to: {output_file}")
        print("\nNext steps:")
        print("1. Review the summary above")
        print("2. Run load tests: python scripts/load-test.py --url http://localhost:8080 --users 10")
        print("3. Document findings in resource utilization tables")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Collection interrupted by user")
        print("Partial data may be available")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
