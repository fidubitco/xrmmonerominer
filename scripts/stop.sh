#!/bin/bash
# Stop XMR Mining Pro

echo "🛑 Stopping XMR Mining Pro..."

if command -v docker-compose &> /dev/null; then
    docker-compose down
else
    docker compose down
fi

echo "✅ Mining stopped successfully"
echo ""
echo "💾 Your mining data is preserved in Docker volumes"
echo "   To start again: ./scripts/start.sh"
