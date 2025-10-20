#!/bin/bash
# FIDUMINER - Verification Script

echo "🔍 FIDUMINER - Verificación Completa del Sistema"
echo "================================================"
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

cd /Users/usuario/xmr-mining-pro

# 1. Check containers
echo "🐳 Estado de Contenedores:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

CONTAINERS=("xmr-miner" "xmr-telegram-bot" "xmr-exporter" "xmr-prometheus" "xmr-grafana")
ALL_RUNNING=true

for container in "${CONTAINERS[@]}"; do
    if docker ps --format '{{.Names}}' | grep -q "^${container}$"; then
        echo -e "${GREEN}✅${NC} $container - Running"
    else
        echo -e "${RED}❌${NC} $container - NOT running"
        ALL_RUNNING=false
    fi
done

echo ""

# 2. Check miner hashrate
echo "⚡ Hashrate del Minero:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

MINER_RESPONSE=$(curl -s http://localhost:8080/1/summary 2>/dev/null)

if [ $? -eq 0 ]; then
    HASHRATE=$(echo $MINER_RESPONSE | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    hashrate = data.get('hashrate', {}).get('total', [0, 0, 0])
    print(f'{hashrate[0]:.2f}')
except:
    print('0')
" 2>/dev/null)

    if [ "$HASHRATE" != "0" ] && [ "$HASHRATE" != "0.00" ]; then
        echo -e "${GREEN}✅ Hashrate actual: $HASHRATE H/s${NC}"

        # Get more stats
        python3 << 'EOF'
import sys, json, requests
try:
    r = requests.get('http://localhost:8080/1/summary', timeout=5)
    data = r.json()

    hashrate = data.get('hashrate', {}).get('total', [0, 0, 0])
    results = data.get('results', {})
    accepted = results.get('shares_good', 0)
    total = results.get('shares_total', 0)
    uptime = data.get('uptime', 0)

    print(f"├ Promedio 1min: {hashrate[1]:.2f} H/s")
    print(f"├ Promedio 15min: {hashrate[2]:.2f} H/s")
    print(f"├ Shares aceptados: {accepted}")
    print(f"├ Shares totales: {total}")
    print(f"└ Uptime: {uptime/3600:.1f} horas")
except Exception as e:
    print(f"Error: {e}")
EOF
    else
        echo -e "${YELLOW}⚠️  Minero iniciando... (espera 30-60 segundos)${NC}"
    fi
else
    echo -e "${RED}❌ No se puede conectar al minero${NC}"
fi

echo ""

# 3. Check pool connection
echo "🌐 Conexión al Pool:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

POOL_CONNECTED=$(echo $MINER_RESPONSE | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    pool = data.get('connection', {})
    if pool:
        print('yes')
    else:
        print('no')
except:
    print('no')
" 2>/dev/null)

if [ "$POOL_CONNECTED" = "yes" ]; then
    echo -e "${GREEN}✅ Conectado a MoneroOcean${NC}"

    python3 << 'EOF'
import sys, json, requests
try:
    r = requests.get('http://localhost:8080/1/summary', timeout=5)
    data = r.json()
    connection = data.get('connection', {})

    print(f"├ Pool: {connection.get('pool', 'N/A')}")
    print(f"├ Ping: {connection.get('ping', 0)} ms")
    print(f"├ Uptime: {connection.get('uptime', 0)/3600:.1f} horas")
    print(f"└ Algoritmo: {connection.get('algo', 'N/A')}")
except:
    pass
EOF
else
    echo -e "${YELLOW}⚠️  Conectando al pool...${NC}"
fi

echo ""

# 4. Check Telegram bot
echo "💬 Bot de Telegram:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if docker ps --format '{{.Names}}' | grep -q "xmr-telegram-bot"; then
    BOT_LOGS=$(docker logs xmr-telegram-bot 2>&1 | tail -5)
    if echo "$BOT_LOGS" | grep -q "Bot started\|Updates every\|started at"; then
        echo -e "${GREEN}✅ Bot funcionando correctamente${NC}"
        echo "├ Token configurado"
        echo "├ Chat ID configurado"
        echo "└ Actualizaciones cada 10 minutos"
    else
        echo -e "${YELLOW}⚠️  Bot iniciando...${NC}"
    fi
else
    echo -e "${RED}❌ Bot no está corriendo${NC}"
fi

echo ""

# 5. Check services URLs
echo "🔗 Servicios Web:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check Grafana
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    echo -e "${GREEN}✅${NC} Grafana: http://localhost:3000"
else
    echo -e "${RED}❌${NC} Grafana no accesible"
fi

# Check Prometheus
if curl -s http://localhost:9091 > /dev/null 2>&1; then
    echo -e "${GREEN}✅${NC} Prometheus: http://localhost:9091"
else
    echo -e "${RED}❌${NC} Prometheus no accesible"
fi

echo ""

# 6. Summary
echo "📊 Resumen:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$ALL_RUNNING" = true ] && [ "$HASHRATE" != "0" ] && [ "$HASHRATE" != "0.00" ]; then
    echo -e "${GREEN}✅ SISTEMA FUNCIONANDO CORRECTAMENTE${NC}"
    echo ""
    echo "🎯 Próximos pasos:"
    echo "  1. Abre Grafana: http://localhost:3000 (admin/admin)"
    echo "  2. Abre Telegram y busca @Fiduminer_bot"
    echo "  3. Envía /start al bot"
    echo "  4. Envía /stats para ver estadísticas"
    echo ""
    echo "💎 Dashboard del pool:"
    echo "  https://moneroocean.stream/#/dashboard?addr=$(grep XMR_WALLET= .env | cut -d'=' -f2)"
else
    echo -e "${YELLOW}⚠️  SISTEMA INICIANDO...${NC}"
    echo ""
    echo "Espera 1-2 minutos y vuelve a ejecutar:"
    echo "  ./scripts/verify.sh"
fi

echo ""
