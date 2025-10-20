#!/bin/bash
# Check XMR Mining Pro status

echo "📊 XMR Mining Pro - Status Report"
echo "=================================="
echo ""

# Check if containers are running
if command -v docker-compose &> /dev/null; then
    COMPOSE_CMD="docker-compose"
else
    COMPOSE_CMD="docker compose"
fi

echo "🐳 Container Status:"
$COMPOSE_CMD ps

echo ""
echo "⚡ Current Hashrate:"
curl -s http://localhost:8080/1/summary 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    hashrate = data.get('hashrate', {}).get('total', [0, 0, 0])
    print(f'   Current: {hashrate[0]:.2f} H/s')
    print(f'   1m avg:  {hashrate[1]:.2f} H/s')
    print(f'   15m avg: {hashrate[2]:.2f} H/s')
    results = data.get('results', {})
    accepted = results.get('shares_good', 0)
    total = results.get('shares_total', 0)
    print(f'   Shares:  {accepted}/{total} accepted')
except:
    print('   ⚠️  Miner not responding (may still be starting...)')
" || echo "   ⚠️  Unable to fetch hashrate (Python 3 required)"

echo ""
echo "🌐 Access Points:"
echo "   • Grafana: http://localhost:3000"
echo "   • Prometheus: http://localhost:9091"
echo ""
echo "💡 Tips:"
echo "   • View live logs: ./scripts/logs.sh"
echo "   • Stop mining: ./scripts/stop.sh"
