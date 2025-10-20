#!/usr/bin/env python3
"""
OPTIMIZED XMR Mining Telegram Bot
- Payment notifications
- Frequent updates (10 min)
- Hashrate alerts
- Pool monitoring
"""

import os
import time
import requests
import asyncio
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Configuration
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', '')
XMRIG_API_URL = os.getenv('XMRIG_API_URL', 'http://miner:8080')
UPDATE_INTERVAL = int(os.getenv('UPDATE_INTERVAL_MINUTES', '10'))
ELECTRICITY_COST = float(os.getenv('ELECTRICITY_COST_PER_KWH', '0.25'))
XMR_WALLET = os.getenv('XMR_WALLET_ADDRESS', '')
POOL_URL = os.getenv('POOL_URL', 'gulf.moneroocean.stream:10128')

# Payment tracking
last_balance = 0.0
total_shares = 0

class MiningMonitor:
    def __init__(self):
        self.last_hashrate = 0
        self.mining_start_time = datetime.now()
        self.last_payment = 0
        self.total_earned = 0

    def get_miner_stats(self):
        """Fetch stats from XMRig API"""
        try:
            response = requests.get(f"{XMRIG_API_URL}/1/summary", timeout=5)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error fetching miner stats: {e}")
            return None

    def get_xmr_price(self):
        """Get current XMR price in USD"""
        try:
            response = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=monero&vs_currencies=usd', timeout=5)
            if response.status_code == 200:
                return response.json()['monero']['usd']
            return 150
        except:
            return 150

    def check_pool_balance(self):
        """Check balance in MoneroOcean pool"""
        try:
            # MoneroOcean API
            wallet = XMR_WALLET
            response = requests.get(f'https://api.moneroocean.stream/miner/{wallet}/stats', timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'balance': data.get('amtDue', 0) / 1e12,  # Convert from atomic units
                    'paid': data.get('amtPaid', 0) / 1e12,
                    'hashrate': data.get('hash', 0),
                    'last_share': data.get('lastShare', 0)
                }
            return None
        except Exception as e:
            print(f"Error checking pool balance: {e}")
            return None

    def calculate_profitability(self, hashrate, power_watts):
        """Calculate mining profitability"""
        xmr_price = self.get_xmr_price()

        # Network difficulty (approximate)
        network_hashrate = 2.5e9
        block_reward = 0.6
        blocks_per_day = 720

        # Daily earnings
        daily_xmr = (hashrate / network_hashrate) * block_reward * blocks_per_day
        daily_usd = daily_xmr * xmr_price

        # Electricity cost
        daily_kwh = (power_watts / 1000) * 24
        daily_electricity_cost = daily_kwh * ELECTRICITY_COST

        # Net profit
        daily_profit = daily_usd - daily_electricity_cost

        return {
            'daily_xmr': daily_xmr,
            'daily_usd': daily_usd,
            'daily_electricity_cost': daily_electricity_cost,
            'daily_profit': daily_profit,
            'xmr_price': xmr_price,
            'daily_kwh': daily_kwh,
            'hourly_xmr': daily_xmr / 24,
            'per_minute_xmr': daily_xmr / 1440
        }

    def format_stats_message(self, stats):
        """Format mining statistics for Telegram"""
        if not stats:
            return "⚠️ Unable to fetch miner statistics"

        hashrate = stats.get('hashrate', {})
        hashrate_total = hashrate.get('total', [0, 0, 0])
        current_hashrate = hashrate_total[0] if len(hashrate_total) > 0 else 0
        hashrate_1m = hashrate_total[1] if len(hashrate_total) > 1 else 0
        hashrate_15m = hashrate_total[2] if len(hashrate_total) > 2 else 0

        estimated_power = 75

        profit = self.calculate_profitability(current_hashrate, estimated_power)

        uptime_seconds = stats.get('uptime', 0)
        uptime_hours = uptime_seconds / 3600

        results = stats.get('results', {})
        accepted = results.get('shares_good', 0)
        total = results.get('shares_total', 0)
        rejected = total - accepted

        # Get pool stats
        pool_stats = self.check_pool_balance()
        pool_info = ""
        if pool_stats:
            pool_info = f"""
💎 **Balance en Pool**
├ Pendiente: {pool_stats['balance']:.8f} XMR
├ Ya pagado: {pool_stats['paid']:.8f} XMR
└ Pool hashrate: {pool_stats['hashrate']:.2f} H/s
"""

        message = f"""
🚀 **FIDUMINER - Reporte de Minería**
━━━━━━━━━━━━━━━━━━━━━━

⚡ **Rendimiento del Minero**
├ Hashrate actual: {current_hashrate:.2f} H/s
├ Promedio 1min: {hashrate_1m:.2f} H/s
└ Promedio 15min: {hashrate_15m:.2f} H/s

💰 **Ganancias Estimadas**
├ Por minuto: {profit['per_minute_xmr']:.10f} XMR
├ Por hora: {profit['hourly_xmr']:.8f} XMR
├ Por 24h: {profit['daily_xmr']:.8f} XMR (${profit['daily_usd']:.4f})
└ Precio XMR: ${profit['xmr_price']:.2f}

⚡ **Costo Eléctrico (24h)**
├ Consumo: ~{estimated_power}W
├ kWh: {profit['daily_kwh']:.2f} kWh
└ Costo: ${profit['daily_electricity_cost']:.2f}

📊 **Ganancia Neta (24h)**
└ ${profit['daily_profit']:.2f} {"📈" if profit['daily_profit'] > 0 else "📉"}
{pool_info}
✅ **Estadísticas de Shares**
├ Aceptados: {accepted}
├ Rechazados: {rejected}
├ Tasa éxito: {(accepted/(total) * 100) if total > 0 else 0:.1f}%
└ Uptime: {uptime_hours:.1f} horas

🔗 **Pool**: MoneroOcean (auto-switching)
⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
━━━━━━━━━━━━━━━━━━━━━━
"""
        return message

monitor = MiningMonitor()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command handler"""
    await update.message.reply_text(
        "🚀 **FIDUMINER Bot Activado!**\n\n"
        "Bot optimizado con notificaciones cada 10 minutos.\n\n"
        "Comandos:\n"
        "/stats - Estadísticas actuales\n"
        "/profit - Análisis de rentabilidad\n"
        "/balance - Balance en pool\n"
        "/help - Ayuda\n\n"
        "🔔 Recibirás alertas automáticas de pagos!",
        parse_mode='Markdown'
    )

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get current mining stats"""
    stats = monitor.get_miner_stats()
    message = monitor.format_stats_message(stats)
    await update.message.reply_text(message, parse_mode='Markdown')

async def balance_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Check pool balance"""
    pool_stats = monitor.check_pool_balance()
    if not pool_stats:
        await update.message.reply_text("⚠️ No se pudo obtener balance del pool")
        return

    xmr_price = monitor.get_xmr_price()
    pending_usd = pool_stats['balance'] * xmr_price
    paid_usd = pool_stats['paid'] * xmr_price

    message = f"""
💎 **Balance en MoneroOcean**

**Pendiente de pago:**
├ XMR: {pool_stats['balance']:.8f} XMR
└ USD: ${pending_usd:.4f}

**Ya pagado total:**
├ XMR: {pool_stats['paid']:.8f} XMR
└ USD: ${paid_usd:.2f}

**Mínimo para pago:** 0.003 XMR (~${0.003 * xmr_price:.2f})

**Tu progreso:** {(pool_stats['balance'] / 0.003 * 100):.1f}% del mínimo

⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    await update.message.reply_text(message, parse_mode='Markdown')

async def profit_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Detailed profitability analysis"""
    stats = monitor.get_miner_stats()
    if not stats:
        await update.message.reply_text("⚠️ Unable to fetch stats")
        return

    hashrate = stats.get('hashrate', {}).get('total', [0])[0]
    profit = monitor.calculate_profitability(hashrate, 75)

    message = f"""
💰 **Análisis de Rentabilidad**

**Proyección por Tiempo:**
├ Por minuto: {profit['per_minute_xmr']:.10f} XMR
├ Por hora: {profit['hourly_xmr']:.8f} XMR
├ Por día: {profit['daily_xmr']:.8f} XMR
├ Por semana: {profit['daily_xmr'] * 7:.6f} XMR
└ Por mes: {profit['daily_xmr'] * 30:.6f} XMR

**Proyección Mensual:**
├ XMR: {profit['daily_xmr'] * 30:.6f} XMR
├ Ingresos: ${profit['daily_usd'] * 30:.2f}
├ Electricidad: ${profit['daily_electricity_cost'] * 30:.2f}
└ Neto: ${profit['daily_profit'] * 30:.2f}

**Proyección Anual:**
├ XMR: {profit['daily_xmr'] * 365:.4f} XMR
├ Ingresos: ${profit['daily_usd'] * 365:.2f}
├ Electricidad: ${profit['daily_electricity_cost'] * 365:.2f}
└ Neto: ${profit['daily_profit'] * 365:.2f}

**Precio de equilibrio XMR:**
${profit['daily_electricity_cost'] / profit['daily_xmr']:.2f} USD

⚠️ Estimaciones basadas en dificultad y precio actuales
"""
    await update.message.reply_text(message, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command"""
    await update.message.reply_text(
        "🚀 **FIDUMINER - Comandos Disponibles**\n\n"
        "/start - Iniciar bot\n"
        "/stats - Estadísticas en tiempo real\n"
        "/profit - Análisis de rentabilidad\n"
        "/balance - Balance en pool\n"
        "/help - Esta ayuda\n\n"
        f"🔔 Actualizaciones automáticas cada {UPDATE_INTERVAL} minutos\n"
        "💎 Alertas de pagos activadas",
        parse_mode='Markdown'
    )

async def send_periodic_update(context: ContextTypes.DEFAULT_TYPE):
    """Send periodic mining updates"""
    global last_balance

    stats = monitor.get_miner_stats()

    # Check for payments
    pool_stats = monitor.check_pool_balance()
    if pool_stats:
        current_balance = pool_stats['balance']
        paid_total = pool_stats['paid']

        # If paid amount increased, we received a payment!
        if paid_total > last_balance and last_balance > 0:
            payment_received = paid_total - last_balance
            xmr_price = monitor.get_xmr_price()
            payment_usd = payment_received * xmr_price

            payment_message = f"""
🎉 **¡PAGO RECIBIDO!** 🎉
━━━━━━━━━━━━━━━━━━━━━━

💰 **Pago:**
├ XMR: {payment_received:.8f} XMR
└ USD: ${payment_usd:.4f}

💎 **Total minado:**
├ XMR: {paid_total:.8f} XMR
└ USD: ${paid_total * xmr_price:.2f}

✅ ¡Sigue minando!

⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
            await context.bot.send_message(chat_id=CHAT_ID, text=payment_message, parse_mode='Markdown')

        last_balance = paid_total

    # Regular stats update
    message = monitor.format_stats_message(stats)
    await context.bot.send_message(chat_id=CHAT_ID, text=message, parse_mode='Markdown')

async def check_miner_health(context: ContextTypes.DEFAULT_TYPE):
    """Monitor miner health and send alerts"""
    stats = monitor.get_miner_stats()

    if not stats:
        alert = "⚠️ **ALERTA**: El minero no responde!\n\nRevisa el sistema."
        await context.bot.send_message(chat_id=CHAT_ID, text=alert, parse_mode='Markdown')
        return

    hashrate = stats.get('hashrate', {}).get('total', [0])[0]

    # Alert if hashrate drops significantly
    if monitor.last_hashrate > 0 and hashrate < (monitor.last_hashrate * 0.5):
        alert = f"⚠️ **ALERTA**: Hashrate bajó!\n\nAnterior: {monitor.last_hashrate:.2f} H/s\nActual: {hashrate:.2f} H/s"
        await context.bot.send_message(chat_id=CHAT_ID, text=alert, parse_mode='Markdown')

    monitor.last_hashrate = hashrate

def main():
    """Main bot loop"""
    if not TELEGRAM_TOKEN:
        print("ERROR: TELEGRAM_BOT_TOKEN not set!")
        return

    print("🚀 Starting OPTIMIZED FIDUMINER Telegram Bot...")
    print(f"📊 Updates every {UPDATE_INTERVAL} minutes")
    print(f"💎 Payment notifications enabled")

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    # Add command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CommandHandler("profit", profit_command))
    app.add_handler(CommandHandler("balance", balance_command))
    app.add_handler(CommandHandler("help", help_command))

    # Schedule updates
    job_queue = app.job_queue
    job_queue.run_repeating(send_periodic_update, interval=UPDATE_INTERVAL * 60, first=60)
    job_queue.run_repeating(check_miner_health, interval=300, first=120)  # Every 5 min

    print(f"✅ Bot started!")
    print(f"📡 Monitoring: {XMRIG_API_URL}")
    print(f"💬 Chat ID: {CHAT_ID}")

    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
