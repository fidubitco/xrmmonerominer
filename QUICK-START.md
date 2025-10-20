# 🚀 XMR Mining Pro - Quick Start Guide

**Get mining in 5 minutes!**

---

## Prerequisites (5 minutes)

### 1. Install Docker

**macOS:**
```bash
brew install docker docker-compose
# Or download from: https://www.docker.com/products/docker-desktop
```

**Linux:**
```bash
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
# Log out and back in
```

**Windows:**
- Download Docker Desktop: https://www.docker.com/products/docker-desktop

### 2. Get a Monero Wallet

**Quick option (5 min):**
1. Visit https://www.getmonero.org/downloads/
2. Download Monero GUI for your OS
3. Create new wallet
4. **Write down your 25-word seed phrase!**
5. Copy your wallet address (starts with `4...`)

**See full guide:** [docs/WALLET-SETUP.md](docs/WALLET-SETUP.md)

### 3. Create Telegram Bot

**Quick option (2 min):**
1. Open Telegram, search `@BotFather`
2. Send: `/newbot`
3. Follow prompts, copy token
4. Search `@userinfobot`, send `/start`, copy your ID

**See full guide:** [docs/TELEGRAM-SETUP.md](docs/TELEGRAM-SETUP.md)

---

## Installation (1 minute)

```bash
# Navigate to the extracted folder
cd xmr-mining-pro

# Run setup wizard
./scripts/setup.sh
```

The wizard will ask for:
- ✅ Your XMR wallet address
- ✅ Telegram bot token
- ✅ Telegram chat ID
- ✅ Mining pool preference
- ✅ Electricity cost

---

## Start Mining (30 seconds)

```bash
./scripts/start.sh
```

**That's it!** 🎉 Your miner is now running.

---

## Access Your Dashboard (1 minute)

### Grafana (Visual Dashboard)
1. Open browser: http://localhost:3000
2. Login: `admin` / `admin`
3. View real-time hashrate, shares, uptime

### Telegram Bot
1. Open your bot on Telegram
2. Send: `/start`
3. Send: `/stats` for current status
4. Automatic updates every 30 minutes

---

## Quick Commands

```bash
# Check mining status
./scripts/status.sh

# View live logs
./scripts/logs.sh

# Stop mining
./scripts/stop.sh

# Restart mining
./scripts/stop.sh && ./scripts/start.sh
```

---

## What to Expect

### With Older Intel CPU (~250 H/s)

| Metric | Value |
|--------|-------|
| **Hashrate** | 100-500 H/s |
| **Daily XMR** | 0.0001-0.0005 XMR |
| **Daily USD** | $0.10-$0.50 @ $150/XMR |
| **Power Cost** | $0.50-$1.50/day @ $0.25/kWh |
| **Net Profit** | Likely negative (educational) |

### First Payout

| Pool | Minimum | Time @ 250 H/s |
|------|---------|----------------|
| MoneroOcean | 0.003 XMR | ~1-2 weeks |
| SupportXMR | 0.1 XMR | ~200+ days |
| P2Pool | None | Varies |

**Recommendation:** Use MoneroOcean for faster payouts.

---

## Troubleshooting

### Miner won't start

```bash
# Check logs
./scripts/logs.sh

# Common fixes:
# 1. Verify .env file exists: cat .env
# 2. Check wallet address is correct
# 3. Ensure Docker is running: docker ps
```

### No hashrate shown

```bash
# Wait 30-60 seconds for miner to initialize
# Then check:
curl http://localhost:8080/1/summary

# If error, restart miner:
docker restart xmr-miner
```

### Telegram bot not responding

```bash
# Verify bot is running:
docker ps | grep telegram

# Check logs:
docker logs xmr-telegram-bot

# Common issue: Did you send /start to your bot?
```

---

## Optimization (Optional)

Want better performance? See: [docs/OPTIMIZATION-GUIDE.md](docs/OPTIMIZATION-GUIDE.md)

**Quick wins:**
- Enable huge pages (Linux): +10-20% hashrate
- Adjust thread count: Edit `miner/config.json`
- Use performance CPU governor

---

## Next Steps

1. ✅ Monitor your Grafana dashboard
2. ✅ Check pool stats (link in setup output)
3. ✅ Fine-tune settings for your hardware
4. ✅ Read optimization guide
5. ✅ Join Monero community: r/Monero

---

## Important Reminders

⚠️ **Mining Profitability**
- With high electricity costs ($0.25+/kWh), mining is typically unprofitable
- Best for: education, supporting network, speculation on XMR price
- Calculate your costs before long-term mining

✅ **Wallet Security**
- Your 25-word seed phrase = full access to funds
- **Never** share it, **never** store it digitally
- Write on paper, store in safe

🚫 **Never Use On:**
- Cloud platforms (Railway, Hugging Face, AWS, etc.)
- Shared computers
- Employer-owned hardware
- All violate terms of service or ethics

---

## Support

**Issues with the setup:**
- Check [README.md](README.md) troubleshooting section
- Review documentation in [docs/](docs/)

**Issues with XMRig:**
- https://github.com/xmrig/xmrig/issues

**Issues with Monero:**
- https://monero.stackexchange.com/

---

## Full Documentation

- [README.md](README.md) - Complete project documentation
- [docs/WALLET-SETUP.md](docs/WALLET-SETUP.md) - Wallet creation guide
- [docs/TELEGRAM-SETUP.md](docs/TELEGRAM-SETUP.md) - Bot configuration
- [docs/OPTIMIZATION-GUIDE.md](docs/OPTIMIZATION-GUIDE.md) - Performance tuning

---

**Happy Mining!** 🎯⛏️

*Remember: Mine responsibly, understand your costs, support decentralization.*
