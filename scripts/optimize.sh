#!/bin/bash
# FIDUMINER - Sistema de Optimización Extrema

set -e

echo "🚀 FIDUMINER - Optimización del Sistema de Minería"
echo "=================================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Check if running
echo "🔍 Verificando estado del sistema..."
cd /Users/usuario/xmr-mining-pro

# Stop current containers
echo ""
echo "${YELLOW}⏸️  Deteniendo contenedores actuales...${NC}"
docker compose down 2>/dev/null || true

# Apply optimizations
echo ""
echo "${GREEN}⚡ Aplicando optimizaciones...${NC}"

# 1. Use optimized miner config
echo "  ✓ Configuración optimizada del minero"
cp miner/config-optimized.json miner/config.json

# 2. Use optimized bot
echo "  ✓ Bot de Telegram mejorado"
cp telegram-bot/bot-optimized.py telegram-bot/bot.py

# 3. Update environment for faster updates
echo "  ✓ Actualizaciones más frecuentes (10 min)"
if grep -q "UPDATE_INTERVAL_MINUTES=" .env; then
    sed -i.bak 's/UPDATE_INTERVAL_MINUTES=.*/UPDATE_INTERVAL_MINUTES=10/' .env
else
    echo "UPDATE_INTERVAL_MINUTES=10" >> .env
fi

# 4. Add pool URL to env
if ! grep -q "POOL_URL=" .env; then
    echo "POOL_URL=gulf.moneroocean.stream:10128" >> .env
fi

# 5. Add wallet to env for bot
if ! grep -q "XMR_WALLET_ADDRESS=" .env; then
    WALLET=$(grep "XMR_WALLET=" .env | cut -d'=' -f2)
    echo "XMR_WALLET_ADDRESS=$WALLET" >> .env
fi

echo ""
echo "${GREEN}✅ Optimizaciones aplicadas:${NC}"
echo "  ✓ Threads al 100% (máximo rendimiento)"
echo "  ✓ Prioridad CPU: Alta (5/5)"
echo "  ✓ Conexión TLS al pool (más segura)"
echo "  ✓ Pool backup configurado (SupportXMR)"
echo "  ✓ Huge pages habilitadas"
echo "  ✓ Keep-alive optimizado"
echo "  ✓ Notificaciones cada 10 minutos"
echo "  ✓ Alertas de pago automáticas"
echo "  ✓ Monitoreo de health cada 5 min"
echo "  ✓ Balance del pool incluido"
echo ""

# Rebuild and start
echo "${GREEN}🔨 Reconstruyendo contenedores optimizados...${NC}"
docker compose build --no-cache

echo ""
echo "${GREEN}🚀 Iniciando sistema optimizado...${NC}"
docker compose up -d

echo ""
echo "${GREEN}✅ SISTEMA OPTIMIZADO Y EN EJECUCIÓN${NC}"
echo ""
echo "📊 Acceso:"
echo "  • Grafana: http://localhost:3000 (admin/admin)"
echo "  • Prometheus: http://localhost:9091"
echo ""
echo "💬 Telegram:"
echo "  • Abre tu bot @Fiduminer_bot"
echo "  • Envía: /start"
echo "  • Recibirás actualizaciones cada 10 minutos"
echo "  • Alertas automáticas cuando recibas pagos"
echo ""
echo "🔍 Verificar estado:"
echo "  ./scripts/verify.sh"
echo ""
echo "⏳ Espera 30-60 segundos para que el minero inicie..."
