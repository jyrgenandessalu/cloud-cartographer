#!/bin/bash
# Phase 1 Automated Workflow
# Runs baseline measurements and load tests

echo "=========================================="
echo "Cloud Cartographer - Phase 1 Automation"
echo "=========================================="
echo ""

# Check if services are running
echo "Checking services..."
if ! docker compose ps | grep -q "Up"; then
    echo "⚠️  Services not running. Starting..."
    docker compose up -d
    sleep 10
fi

echo "✅ Services running"
echo ""

# Step 1: Baseline metrics (30 minutes)
echo "Step 1: Collecting baseline metrics (30 minutes)..."
echo "This will run in the background. Check metrics_baseline_*.json when done."
python scripts/collect-metrics.py &
BASELINE_PID=$!

# Step 2: Normal load test
echo ""
echo "Step 2: Running normal load test..."
python scripts/load-test.py --url http://localhost:8080 --users 10 --requests 100

# Step 3: Peak load test
echo ""
echo "Step 3: Running peak load test (1000 users)..."
python scripts/load-test.py --url http://localhost:8080 --peak

echo ""
echo "=========================================="
echo "Phase 1 automation complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Wait for baseline metrics to finish (30 min)"
echo "2. Review metrics_baseline_*.json"
echo "3. Document findings in resource utilization tables"
