#!/bin/bash
# View XMR Mining Pro logs

echo "📋 XMR Mining Pro - Log Viewer"
echo "=============================="
echo ""
echo "Select logs to view:"
echo "1. Miner (XMRig)"
echo "2. Telegram Bot"
echo "3. Prometheus Exporter"
echo "4. All containers"
echo ""
read -p "Choice (1-4): " choice

case $choice in
    1)
        echo "📊 Miner logs (Ctrl+C to exit):"
        docker logs -f xmr-miner
        ;;
    2)
        echo "💬 Telegram Bot logs (Ctrl+C to exit):"
        docker logs -f xmr-telegram-bot
        ;;
    3)
        echo "📈 Exporter logs (Ctrl+C to exit):"
        docker logs -f xmr-exporter
        ;;
    4)
        if command -v docker-compose &> /dev/null; then
            docker-compose logs -f
        else
            docker compose logs -f
        fi
        ;;
    *)
        echo "Invalid choice"
        exit 1
        ;;
esac
