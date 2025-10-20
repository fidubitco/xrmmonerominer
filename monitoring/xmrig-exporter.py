#!/usr/bin/env python3
"""
XMRig Prometheus Exporter
Converts XMRig API to Prometheus metrics
"""

import time
import requests
from prometheus_client import start_http_server, Gauge
import os

# Configuration
XMRIG_API_URL = os.getenv('XMRIG_API_URL', 'http://miner:8080')
EXPORTER_PORT = int(os.getenv('EXPORTER_PORT', '9090'))
SCRAPE_INTERVAL = int(os.getenv('SCRAPE_INTERVAL', '15'))

# Define Prometheus metrics
hashrate_current = Gauge('xmrig_hashrate_current', 'Current hashrate in H/s')
hashrate_1m = Gauge('xmrig_hashrate_1m', '1 minute average hashrate')
hashrate_15m = Gauge('xmrig_hashrate_15m', '15 minute average hashrate')
shares_accepted = Gauge('xmrig_shares_accepted_total', 'Total accepted shares')
shares_rejected = Gauge('xmrig_shares_rejected_total', 'Total rejected shares')
uptime_seconds = Gauge('xmrig_uptime_seconds', 'Miner uptime in seconds')
cpu_threads = Gauge('xmrig_cpu_threads', 'Number of CPU threads')

def fetch_xmrig_stats():
    """Fetch stats from XMRig API"""
    try:
        headers = {"Authorization": "Bearer fiduminer2024"}
        response = requests.get(f"{XMRIG_API_URL}/1/summary", headers=headers, timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"Error fetching XMRig stats: {e}")
        return None

def update_metrics():
    """Update Prometheus metrics from XMRig"""
    stats = fetch_xmrig_stats()

    if not stats:
        return

    # Extract hashrate
    hashrate = stats.get('hashrate', {})
    hashrate_total = hashrate.get('total', [0, 0, 0])

    if len(hashrate_total) >= 3:
        hashrate_current.set(hashrate_total[0] or 0)
        hashrate_1m.set(hashrate_total[1] or 0)
        hashrate_15m.set(hashrate_total[2] or 0)

    # Extract shares
    results = stats.get('results', {})
    accepted = results.get('shares_good', 0)
    total_shares = results.get('shares_total', 0)
    rejected = total_shares - accepted

    shares_accepted.set(accepted)
    shares_rejected.set(rejected)

    # Extract uptime
    uptime = stats.get('uptime', 0)
    uptime_seconds.set(uptime)

    # Extract CPU info
    cpu = stats.get('cpu', {})
    threads_data = cpu.get('threads', 0)
    # Handle both int and list types
    threads = threads_data if isinstance(threads_data, int) else len(threads_data) if threads_data else 0
    cpu_threads.set(threads)

    current_hashrate = hashrate_total[0] if hashrate_total and len(hashrate_total) > 0 else 0
    print(f"✅ Metrics updated - Hashrate: {current_hashrate:.2f} H/s, Shares: {accepted}/{total_shares}")

def main():
    """Main exporter loop"""
    print(f"🎯 Starting XMRig Prometheus Exporter on port {EXPORTER_PORT}")
    print(f"📡 Monitoring XMRig at: {XMRIG_API_URL}")

    # Start Prometheus HTTP server
    start_http_server(EXPORTER_PORT)
    print(f"✅ Exporter started at http://0.0.0.0:{EXPORTER_PORT}/metrics")

    # Continuous metric updates
    while True:
        update_metrics()
        time.sleep(SCRAPE_INTERVAL)

if __name__ == '__main__':
    main()
