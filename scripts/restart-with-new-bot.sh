#!/bin/bash
#
# RESTART MINING SYSTEM WITH NEW BOT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Restarts Telegram bot with improved version
# Uses new bot-ultra-real.py with 100% real data
#

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m' # No Color

echo -e "${BOLD}${CYAN}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║       🔄 RESTARTING MINING SYSTEM WITH NEW BOT              ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# Navigate to project directory
cd "$(dirname "$0")/.."
PROJECT_DIR=$(pwd)

echo -e "${BLUE}📂 Project directory: ${PROJECT_DIR}${NC}\n"

# ═══════════════════════════════════════════════════════════════
# Step 1: Backup current bot
# ═══════════════════════════════════════════════════════════════
echo -e "${YELLOW}📦 Step 1: Backing up current bot...${NC}"

if [ -f telegram-bot/bot.py ]; then
    BACKUP_FILE="telegram-bot/bot.py.backup.$(date +%Y%m%d_%H%M%S)"
    cp telegram-bot/bot.py "$BACKUP_FILE"
    echo -e "${GREEN}✅ Backup saved: $BACKUP_FILE${NC}"
else
    echo -e "${YELLOW}⚠️  No existing bot.py found${NC}"
fi

# ═══════════════════════════════════════════════════════════════
# Step 2: Activate new bot
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}🔄 Step 2: Activating new ultra-real bot...${NC}"

if [ -f telegram-bot/bot-ultra-real.py ]; then
    cp telegram-bot/bot-ultra-real.py telegram-bot/bot.py
    echo -e "${GREEN}✅ New bot activated${NC}"
else
    echo -e "${RED}❌ bot-ultra-real.py not found!${NC}"
    exit 1
fi

# ═══════════════════════════════════════════════════════════════
# Step 3: Update requirements.txt
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}📋 Step 3: Updating dependencies...${NC}"

cat > telegram-bot/requirements.txt <<EOF
# Telegram Bot
python-telegram-bot==20.7

# HTTP Requests
requests==2.31.0

# System Monitoring
psutil==5.9.6

# Utilities
python-dotenv==1.0.0
EOF

echo -e "${GREEN}✅ requirements.txt updated${NC}"

# ═══════════════════════════════════════════════════════════════
# Step 4: Check environment variables
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}🔍 Step 4: Checking environment variables...${NC}"

if [ ! -f .env ]; then
    echo -e "${RED}❌ .env file not found!${NC}"
    echo -e "${YELLOW}Creating template .env file...${NC}"

    cat > .env <<EOF
# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Miner Configuration
XMRIG_API_URL=http://miner:8080
MINER_AUTH_TOKEN=fiduminer2024

# Wallet Configuration
XMR_WALLET_ADDRESS=your_wallet_address_here

# Mining Configuration
UPDATE_INTERVAL_MINUTES=10
ELECTRICITY_COST_PER_KWH=0.25

# Pool Configuration (optional)
POOL_API_URL=https://api.moneroocean.stream

# Optimizer Configuration
OPTIMIZER_MODE=live
OPTIMIZATION_INTERVAL=300
TEST_DURATION=90
EOF

    echo -e "${GREEN}✅ Template .env created${NC}"
    echo -e "${RED}⚠️  PLEASE EDIT .env WITH YOUR ACTUAL VALUES!${NC}"
    echo ""
    read -p "Press ENTER to continue after editing .env file..."
fi

# Verify required variables
source .env 2>/dev/null || true

MISSING_VARS=()

if [ -z "$TELEGRAM_BOT_TOKEN" ] || [ "$TELEGRAM_BOT_TOKEN" = "your_bot_token_here" ]; then
    MISSING_VARS+=("TELEGRAM_BOT_TOKEN")
fi

if [ -z "$TELEGRAM_CHAT_ID" ] || [ "$TELEGRAM_CHAT_ID" = "your_chat_id_here" ]; then
    MISSING_VARS+=("TELEGRAM_CHAT_ID")
fi

if [ -z "$XMR_WALLET_ADDRESS" ] || [ "$XMR_WALLET_ADDRESS" = "your_wallet_address_here" ]; then
    MISSING_VARS+=("XMR_WALLET_ADDRESS")
fi

if [ ${#MISSING_VARS[@]} -gt 0 ]; then
    echo -e "${RED}❌ Missing or invalid environment variables:${NC}"
    for var in "${MISSING_VARS[@]}"; do
        echo -e "   • $var"
    done
    echo ""
    echo -e "${YELLOW}Please edit .env file with correct values${NC}"
    exit 1
else
    echo -e "${GREEN}✅ All required environment variables are set${NC}"
fi

# ═══════════════════════════════════════════════════════════════
# Step 5: Stop old bot container
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}🛑 Step 5: Stopping old bot container...${NC}"

if docker ps -a --format '{{.Names}}' | grep -q 'xmr-telegram-bot'; then
    docker stop xmr-telegram-bot 2>/dev/null || true
    docker rm xmr-telegram-bot 2>/dev/null || true
    echo -e "${GREEN}✅ Old bot container stopped${NC}"
else
    echo -e "${YELLOW}⚠️  Bot container not running${NC}"
fi

# ═══════════════════════════════════════════════════════════════
# Step 6: Rebuild and restart bot
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}🏗️  Step 6: Rebuilding bot container...${NC}"

docker compose build telegram-bot

echo -e "\n${YELLOW}🚀 Step 7: Starting new bot...${NC}"

docker compose up -d telegram-bot

echo -e "${GREEN}✅ Bot container started${NC}"

# ═══════════════════════════════════════════════════════════════
# Step 7: Wait and check status
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}⏳ Waiting 10 seconds for bot to initialize...${NC}"
sleep 10

echo -e "\n${CYAN}📊 Container status:${NC}"
docker ps --filter name=xmr-telegram-bot --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# ═══════════════════════════════════════════════════════════════
# Step 8: Show logs
# ═══════════════════════════════════════════════════════════════
echo -e "\n${CYAN}📋 Bot logs (last 30 lines):${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

docker logs xmr-telegram-bot --tail 30

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# ═══════════════════════════════════════════════════════════════
# Step 9: Run audit
# ═══════════════════════════════════════════════════════════════
echo -e "\n${YELLOW}🔍 Step 8: Running system audit...${NC}\n"

if [ -f scripts/audit-system.py ]; then
    python3 scripts/audit-system.py
else
    echo -e "${YELLOW}⚠️  Audit script not found, skipping...${NC}"
fi

# ═══════════════════════════════════════════════════════════════
# Summary
# ═══════════════════════════════════════════════════════════════
echo -e "\n${BOLD}${GREEN}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║              ✅ BOT RESTART COMPLETE!                       ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

echo -e "${CYAN}Next steps:${NC}"
echo -e "  1. Check Telegram bot for new message format"
echo -e "  2. Monitor with: ${BOLD}docker logs -f xmr-telegram-bot${NC}"
echo -e "  3. View all logs: ${BOLD}docker compose logs -f${NC}"
echo -e "  4. Get stats: Send /stats to your Telegram bot"
echo ""
echo -e "${GREEN}${BOLD}Bot is now using 100% REAL DATA - NO SIMULATION!${NC}"
echo ""
