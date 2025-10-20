# 💬 Telegram Bot Setup Guide

This guide will walk you through creating and configuring your Telegram bot for mining notifications.

---

## Step 1: Create Your Bot

1. **Open Telegram** on your phone or desktop

2. **Search for @BotFather** (official Telegram bot creator)

3. **Send the command:**
   ```
   /newbot
   ```

4. **Follow the prompts:**
   - Choose a name (e.g., "My Mining Bot")
   - Choose a username (must end in 'bot', e.g., "my_mining_bot")

5. **Copy your token** - it looks like:
   ```
   1234567890:ABCdefGhIjKlmNoPQRsTUVwxyZ123456789
   ```

   ⚠️ **Keep this secret!** Anyone with this token can control your bot.

---

## Step 2: Get Your Chat ID

1. **Search for @userinfobot** on Telegram

2. **Send the command:**
   ```
   /start
   ```

3. **Copy your ID** - it's a number like:
   ```
   123456789
   ```

   (Or `-123456789` if you want notifications in a group)

---

## Step 3: Configure Your Mining Bot

### Option A: Use Setup Script (Recommended)

```bash
cd xmr-mining-pro
./scripts/setup.sh
```

The script will ask for your bot token and chat ID.

### Option B: Manual Configuration

1. **Edit .env file:**
   ```bash
   nano .env
   ```

2. **Add your credentials:**
   ```bash
   TELEGRAM_BOT_TOKEN=1234567890:ABCdefGhIjKlmNoPQRsTUVwxyZ123456789
   TELEGRAM_CHAT_ID=123456789
   ```

3. **Save and exit** (Ctrl+X, Y, Enter)

---

## Step 4: Start Your Bot

1. **Start the mining operation:**
   ```bash
   ./scripts/start.sh
   ```

2. **Open your bot on Telegram** (search for your bot's username)

3. **Send the command:**
   ```
   /start
   ```

4. **You should see:**
   ```
   🎯 XMR Mining Bot Active!

   Commands:
   /stats - Current mining statistics
   /profit - Profitability analysis
   /help - Show all commands
   ```

---

## Available Commands

| Command | Description | Example Output |
|---------|-------------|----------------|
| `/start` | Initialize bot | Welcome message |
| `/stats` | Current mining stats | Hashrate, shares, earnings |
| `/profit` | Profitability analysis | Daily/monthly projections |
| `/help` | Show all commands | Command list |

---

## Understanding the Stats

When you send `/stats`, you'll see:

```
🎯 **XMR Mining Status Report**
━━━━━━━━━━━━━━━━━━━━━━

⚡ **Hashrate Performance**
├ Current: 250.00 H/s
├ 1 minute avg: 248.50 H/s
└ 15 minute avg: 247.80 H/s

💰 **Earnings Estimate (24h)**
├ XMR: 0.00012345 XMR
├ USD: $0.18
└ XMR Price: $150.00

⚡ **Electricity Cost (24h)**
├ Power: ~75W
├ kWh: 1.80 kWh
└ Cost: $0.45

📊 **Net Profit (24h)**
└ $-0.27 📉

✅ **Mining Statistics**
├ Shares Accepted: 45
├ Shares Rejected: 0
├ Success Rate: 100.0%
└ Uptime: 4.5 hours
```

**Explanation:**
- **Hashrate**: Your mining speed (higher = better)
- **Earnings**: Estimated XMR you'll mine in 24 hours
- **Electricity Cost**: Based on your configured rate
- **Net Profit**: Revenue minus electricity (may be negative)
- **Shares**: Work units submitted to pool

---

## Automatic Updates

Your bot will automatically send status updates every 30 minutes (configurable).

**To change update frequency:**

1. Edit `.env`:
   ```bash
   UPDATE_INTERVAL_MINUTES=60  # Update every hour
   ```

2. Restart the bot:
   ```bash
   docker restart xmr-telegram-bot
   ```

---

## Troubleshooting

### Bot Not Responding

**Check if bot container is running:**
```bash
docker ps | grep telegram
```

**View bot logs:**
```bash
docker logs xmr-telegram-bot
```

**Common issues:**
1. ❌ Wrong bot token
2. ❌ Wrong chat ID
3. ❌ Forgot to send `/start`
4. ❌ Miner container not running

### Bot Says "Unable to Fetch Stats"

**This means the bot can't reach the miner. Check:**

```bash
# Is miner running?
docker ps | grep miner

# Check miner API:
curl http://localhost:8080/1/summary
```

### Want to Use in a Group?

1. **Create a Telegram group**
2. **Add your bot to the group**
3. **Get the group chat ID:**
   - Add @userinfobot to the group
   - Look for the negative ID (e.g., `-123456789`)
4. **Update .env:**
   ```bash
   TELEGRAM_CHAT_ID=-123456789
   ```
5. **Restart bot:**
   ```bash
   docker restart xmr-telegram-bot
   ```

---

## Privacy & Security

✅ **Your bot is private**
- Only you can use it (unless you share the username)
- Messages are encrypted by Telegram
- No data is logged or shared

⚠️ **Security tips:**
- Never share your bot token
- Use `/setcommands` in @BotFather to set command menu
- Consider using a private group for notifications

---

## Advanced: Custom Notifications

Want to customize the bot? Edit `telegram-bot/bot.py`:

```python
# Change update interval
UPDATE_INTERVAL = int(os.getenv('UPDATE_INTERVAL_MINUTES', '30'))

# Modify message format in format_stats_message()

# Add custom commands in main()
```

Then rebuild:
```bash
docker-compose up -d --build telegram-bot
```

---

## Next Steps

- ✅ Test all commands (`/stats`, `/profit`, `/help`)
- ✅ Wait for automatic update (default: 30 min)
- ✅ Check Grafana dashboard: http://localhost:3000
- ✅ Monitor earnings and adjust settings

---

**Your Telegram bot is now your remote mining control center!** 🎯💬
