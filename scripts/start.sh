#!/bin/bash
# Start XMR Mining Pro

set -e

echo "🎯 Starting XMR Mining Pro..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found!"
    echo "   Run: ./scripts/setup.sh first"
    exit 1
fi

# Source environment
source .env

# Validate required variables
if [ -z "$XMR_WALLET" ] || [ "$XMR_WALLET" = "YOUR_MONERO_WALLET_ADDRESS_HERE" ]; then
    echo "❌ Error: XMR_WALLET not configured!"
    echo "   Run: ./scripts/setup.sh"
    exit 1
fi

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker not found!"
    echo "   Install from: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check Docker Compose
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Error: Docker Compose not found!"
    exit 1
fi

# Enable huge pages on Linux for better performance
if [ "$(uname)" = "Linux" ]; then
    echo "🔧 Configuring system for optimal mining..."
    echo "   (May require sudo password)"

    # Check if we can use sudo
    if command -v sudo &> /dev/null; then
        sudo sysctl -w vm.nr_hugepages=1280 || echo "   ⚠️  Could not enable huge pages (optional)"
    fi
fi

echo "🚀 Building and starting containers..."
echo ""

# Start with docker-compose or docker compose
if command -v docker-compose &> /dev/null; then
    docker-compose up -d --build
else
    docker compose up -d --build
fi

echo ""
echo "✅ Mining operation started!"
echo ""
echo "📊 Access Points:"
echo "   • Grafana Dashboard: http://localhost:3000 (admin/admin)"
echo "   • Prometheus: http://localhost:9091"
echo "   • XMRig API: http://localhost:8080 (internal)"
echo ""
echo "💬 Telegram Bot:"
echo "   • Open your bot on Telegram"
echo "   • Send: /start"
echo "   • Send: /stats for current status"
echo ""
echo "📋 Useful Commands:"
echo "   • View logs: ./scripts/logs.sh"
echo "   • Check status: ./scripts/status.sh"
echo "   • Stop mining: ./scripts/stop.sh"
echo ""
echo "🎯 Happy mining! Your hashrate will appear in ~30 seconds"
