#!/bin/bash

# Load Testing Script for Cloud Cartographer
# This script simulates traffic to measure baseline performance

BASE_URL="${BASE_URL:-http://localhost:8080}"
CONCURRENT_USERS="${CONCURRENT_USERS:-10}"
REQUESTS_PER_USER="${REQUESTS_PER_USER:-100}"
TEST_DURATION="${TEST_DURATION:-60}"

echo "=========================================="
echo "Cloud Cartographer - Load Testing Script"
echo "=========================================="
echo "Base URL: $BASE_URL"
echo "Concurrent Users: $CONCURRENT_USERS"
echo "Requests per User: $REQUESTS_PER_USER"
echo "Test Duration: ${TEST_DURATION}s"
echo "=========================================="
echo ""

# Check if required tools are available
command -v curl >/dev/null 2>&1 || { echo "Error: curl is required but not installed."; exit 1; }

# Function to make API requests
make_request() {
    local endpoint=$1
    local method=$2
    local data=$3
    
    if [ "$method" = "GET" ]; then
        curl -s -w "\n%{http_code}\n%{time_total}\n" -X GET "$BASE_URL$endpoint" \
            -H "Content-Type: application/json" \
            -H "Cookie: session=test" 2>/dev/null
    else
        curl -s -w "\n%{http_code}\n%{time_total}\n" -X "$method" "$BASE_URL$endpoint" \
            -H "Content-Type: application/json" \
            -d "$data" 2>/dev/null
    fi
}

# Function to simulate a user session
simulate_user() {
    local user_id=$1
    local email="user${user_id}@test.com"
    local password="password${user_id}"
    local name="Test User ${user_id}"
    
    local success=0
    local failed=0
    local total_time=0
    
    # Register user
    local register_data="{\"email\":\"$email\",\"password\":\"$password\",\"name\":\"$name\"}"
    local register_response=$(make_request "/api/register" "POST" "$register_data")
    local register_code=$(echo "$register_response" | tail -n 2 | head -n 1)
    
    if [ "$register_code" = "200" ] || [ "$register_code" = "201" ]; then
        success=$((success + 1))
    else
        failed=$((failed + 1))
    fi
    
    # Login
    local login_data="{\"email\":\"$email\",\"password\":\"$password\"}"
    local login_response=$(make_request "/api/login" "POST" "$login_data")
    local login_code=$(echo "$login_response" | tail -n 2 | head -n 1)
    local login_time=$(echo "$login_response" | tail -n 1)
    
    # Extract session cookie if login successful
    local session_cookie=$(echo "$login_response" | grep -i "set-cookie" | cut -d' ' -f2)
    
    if [ "$login_code" = "200" ]; then
        success=$((success + 1))
        total_time=$(echo "$total_time + $login_time" | bc)
    else
        failed=$((failed + 1))
    fi
    
    # Make multiple session requests
    for i in $(seq 1 $REQUESTS_PER_USER); do
        local ping_response=$(make_request "/api/ping" "GET" "")
        local ping_code=$(echo "$ping_response" | tail -n 2 | head -n 1)
        local ping_time=$(echo "$ping_response" | tail -n 1)
        
        if [ "$ping_code" = "200" ]; then
            success=$((success + 1))
            total_time=$(echo "$total_time + $ping_time" | bc)
        else
            failed=$((failed + 1))
        fi
        
        # Small delay between requests
        sleep 0.1
    done
    
    echo "$user_id:$success:$failed:$total_time"
}

# Run load test
echo "Starting load test..."
echo ""

start_time=$(date +%s)
pids=()

# Start concurrent users
for i in $(seq 1 $CONCURRENT_USERS); do
    simulate_user $i > "/tmp/loadtest_user_${i}.log" 2>&1 &
    pids+=($!)
done

# Wait for all processes to complete
for pid in "${pids[@]}"; do
    wait $pid
done

end_time=$(date +%s)
duration=$((end_time - start_time))

# Aggregate results
total_success=0
total_failed=0
total_time=0
total_requests=0

for i in $(seq 1 $CONCURRENT_USERS); do
    if [ -f "/tmp/loadtest_user_${i}.log" ]; then
        result=$(cat "/tmp/loadtest_user_${i}.log")
        user_success=$(echo "$result" | cut -d':' -f2)
        user_failed=$(echo "$result" | cut -d':' -f3)
        user_time=$(echo "$result" | cut -d':' -f4)
        
        total_success=$((total_success + user_success))
        total_failed=$((total_failed + user_failed))
        total_time=$(echo "$total_time + $user_time" | bc)
        total_requests=$((total_requests + user_success + user_failed))
    fi
done

# Calculate averages
if [ $total_requests -gt 0 ]; then
    avg_time=$(echo "scale=4; $total_time / $total_success" | bc)
    success_rate=$(echo "scale=2; ($total_success * 100) / $total_requests" | bc)
    requests_per_sec=$(echo "scale=2; $total_requests / $duration" | bc)
else
    avg_time=0
    success_rate=0
    requests_per_sec=0
fi

# Print results
echo "=========================================="
echo "Load Test Results"
echo "=========================================="
echo "Duration: ${duration}s"
echo "Total Requests: $total_requests"
echo "Successful: $total_success"
echo "Failed: $total_failed"
echo "Success Rate: ${success_rate}%"
echo "Average Response Time: ${avg_time}s"
echo "Requests per Second: $requests_per_sec"
echo "=========================================="

# Cleanup
rm -f /tmp/loadtest_user_*.log

