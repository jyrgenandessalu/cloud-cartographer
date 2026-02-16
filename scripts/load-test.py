#!/usr/bin/env python3
"""
Load Testing Script for Cloud Cartographer
Simulates traffic to measure baseline performance metrics
"""

import requests
import time
import threading
import statistics
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List
import argparse
import sys

class LoadTester:
    def __init__(self, base_url: str, concurrent_users: int = 10, requests_per_user: int = 100):
        self.base_url = base_url.rstrip('/')
        self.concurrent_users = concurrent_users
        self.requests_per_user = requests_per_user
        self.results = {
            'success': 0,
            'failed': 0,
            'response_times': [],
            'status_codes': {}
        }
        self.lock = threading.Lock()
    
    def make_request(self, method: str, endpoint: str, data: dict = None, cookies: dict = None) -> tuple:
        """Make HTTP request and return (status_code, response_time, success)"""
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()
        
        try:
            if method == 'GET':
                response = requests.get(url, cookies=cookies, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, cookies=cookies, timeout=10)
            else:
                return (0, 0, False)
            
            response_time = time.time() - start_time
            success = 200 <= response.status_code < 300
            
            return (response.status_code, response_time, success)
        except Exception as e:
            response_time = time.time() - start_time
            return (0, response_time, False)
    
    def simulate_user(self, user_id: int) -> Dict:
        """Simulate a single user session"""
        email = f"user{user_id}@test.com"
        password = f"password{user_id}"
        name = f"Test User {user_id}"
        
        user_results = {
            'success': 0,
            'failed': 0,
            'response_times': [],
            'status_codes': {}
        }
        cookies = {}
        
        # Register user
        register_data = {"email": email, "password": password, "name": name}
        status, resp_time, success = self.make_request('POST', '/api/register', register_data)
        user_results['response_times'].append(resp_time)
        user_results['status_codes'][status] = user_results['status_codes'].get(status, 0) + 1
        if success:
            user_results['success'] += 1
        else:
            user_results['failed'] += 1
        
        # Login
        login_data = {"email": email, "password": password}
        status, resp_time, success = self.make_request('POST', '/api/login', login_data)
        user_results['response_times'].append(resp_time)
        user_results['status_codes'][status] = user_results['status_codes'].get(status, 0) + 1
        if success:
            user_results['success'] += 1
            # Extract session cookie (simplified - in real scenario, parse Set-Cookie header)
        else:
            user_results['failed'] += 1
        
        # Make multiple ping requests
        for _ in range(self.requests_per_user):
            status, resp_time, success = self.make_request('GET', '/api/ping', cookies=cookies)
            user_results['response_times'].append(resp_time)
            user_results['status_codes'][status] = user_results['status_codes'].get(status, 0) + 1
            if success:
                user_results['success'] += 1
            else:
                user_results['failed'] += 1
            
            # Small delay between requests
            time.sleep(0.1)
        
        # Update global results
        with self.lock:
            self.results['success'] += user_results['success']
            self.results['failed'] += user_results['failed']
            self.results['response_times'].extend(user_results['response_times'])
            for status, count in user_results['status_codes'].items():
                self.results['status_codes'][status] = self.results['status_codes'].get(status, 0) + count
        
        return user_results
    
    def run(self) -> Dict:
        """Run the load test"""
        print("=" * 50)
        print("Cloud Cartographer - Load Testing")
        print("=" * 50)
        print(f"Base URL: {self.base_url}")
        print(f"Concurrent Users: {self.concurrent_users}")
        print(f"Requests per User: {self.requests_per_user}")
        print(f"Total Requests: {self.concurrent_users * (self.requests_per_user + 2)}")
        print("=" * 50)
        print("\nStarting load test...\n")
        
        start_time = time.time()
        
        # Run concurrent users
        with ThreadPoolExecutor(max_workers=self.concurrent_users) as executor:
            futures = [executor.submit(self.simulate_user, i) for i in range(1, self.concurrent_users + 1)]
            for future in futures:
                future.result()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Calculate statistics
        total_requests = self.results['success'] + self.results['failed']
        success_rate = (self.results['success'] / total_requests * 100) if total_requests > 0 else 0
        requests_per_sec = total_requests / duration if duration > 0 else 0
        
        response_times = self.results['response_times']
        avg_response_time = statistics.mean(response_times) if response_times else 0
        median_response_time = statistics.median(response_times) if response_times else 0
        p95_response_time = statistics.quantiles(response_times, n=20)[18] if len(response_times) >= 20 else 0
        p99_response_time = statistics.quantiles(response_times, n=100)[98] if len(response_times) >= 100 else 0
        min_response_time = min(response_times) if response_times else 0
        max_response_time = max(response_times) if response_times else 0
        
        results = {
            'duration': duration,
            'total_requests': total_requests,
            'success': self.results['success'],
            'failed': self.results['failed'],
            'success_rate': success_rate,
            'requests_per_sec': requests_per_sec,
            'avg_response_time': avg_response_time,
            'median_response_time': median_response_time,
            'p95_response_time': p95_response_time,
            'p99_response_time': p99_response_time,
            'min_response_time': min_response_time,
            'max_response_time': max_response_time,
            'status_codes': self.results['status_codes']
        }
        
        # Print results
        print("=" * 50)
        print("Load Test Results")
        print("=" * 50)
        print(f"Duration: {duration:.2f}s")
        print(f"Total Requests: {total_requests}")
        print(f"Successful: {self.results['success']}")
        print(f"Failed: {self.results['failed']}")
        print(f"Success Rate: {success_rate:.2f}%")
        print(f"\nResponse Times:")
        print(f"  Average: {avg_response_time*1000:.2f}ms")
        print(f"  Median: {median_response_time*1000:.2f}ms")
        print(f"  P95: {p95_response_time*1000:.2f}ms")
        print(f"  P99: {p99_response_time*1000:.2f}ms")
        print(f"  Min: {min_response_time*1000:.2f}ms")
        print(f"  Max: {max_response_time*1000:.2f}ms")
        print(f"\nThroughput: {requests_per_sec:.2f} requests/second")
        print(f"\nStatus Codes: {dict(self.results['status_codes'])}")
        print("=" * 50)
        
        return results

def main():
    parser = argparse.ArgumentParser(description='Load testing script for Cloud Cartographer')
    parser.add_argument('--url', default='http://localhost:8080', help='Base URL of the API')
    parser.add_argument('--users', type=int, default=10, help='Number of concurrent users')
    parser.add_argument('--requests', type=int, default=100, help='Requests per user')
    parser.add_argument('--peak', action='store_true', help='Run peak load test (1000 concurrent users)')
    
    args = parser.parse_args()
    
    if args.peak:
        concurrent_users = 1000
        requests_per_user = 50
        print("Running PEAK load test (1000 concurrent users)...")
    else:
        concurrent_users = args.users
        requests_per_user = args.requests
    
    tester = LoadTester(args.url, concurrent_users, requests_per_user)
    results = tester.run()
    
    # Exit with error code if failure rate is too high
    if results['success_rate'] < 95:
        print("\n⚠️  Warning: Success rate below 95%")
        sys.exit(1)

if __name__ == '__main__':
    main()

