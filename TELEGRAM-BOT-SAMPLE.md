# 📱 TELEGRAM BOT SAMPLE REPORTS

## Example 1: /stats Command Output

```
🔥 **FIDUMINER ULTRA - Reporte Completo**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚡ **RENDIMIENTO EN TIEMPO REAL**
├ Hashrate: **930.30 H/s**
├ Promedio 1m: 862.60 H/s
├ Promedio 15m: 875.45 H/s
├ Récord: 1035.20 H/s
└ Hilos CPU: 8

📊 **SHARES (TRABAJO ENVIADO)**
├ Aceptados: ✅ 5
├ Rechazados: ❌ 0
└ Tasa de éxito: 100.0%

💰 **PRECIO DE XMR (LIVE)**
├ USD: $155.23 📈 (+2.45%)
└ BTC: ₿0.001621

💎 **GANANCIAS PROYECTADAS**
├ Por hora: 0.00005065 XMR ($0.0078)
├ Por día: 0.00121560 XMR ($0.19)
├ Por mes: 0.036468 XMR ($5.66)
└ Por año: 0.4437 XMR ($68.86)

⚡ **COSTOS DE ELECTRICIDAD**
├ Consumo: 75W (1.80 kWh/día)
├ Costo diario: $0.45
└ Ganancia neta/día: $-0.26

📈 **ESTA SESIÓN**
├ Tiempo activo: 0.2 hrs (0.0 días)
├ Ganado: 0.00000844 XMR
└ En USD: $0.001

🏊 **ESTADO EN MONEROOCEAN**
├ Balance pendiente: **0.00000000 XMR**
├ Ya pagado: 0.00000000 XMR
├ Pool hashrate: 0.00 H/s
└ Total hashes: 0

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ 2025-10-19 12:18:45
🔗 Wallet: ...BhFnRBWj1aDy
```

---

## Example 2: /profit Command Output

```
💰 **ANÁLISIS DE RENTABILIDAD DETALLADO**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 **Con tu hashrate de 930.30 H/s**

🕐 POR HORA:
   • 0.00005065 XMR
   • $0.0078 USD

📅 POR DÍA:
   • 0.00121560 XMR
   • $0.19 USD
   • Electricidad: -$0.45
   • **Neto: $-0.26**

📆 POR MES (30 días):
   • 0.036468 XMR
   • $5.66 USD
   • **Neto: $-7.84**

🗓 POR AÑO (365 días):
   • 0.4437 XMR
   • $68.86 USD
   • **Neto: $-95.39**

💰 Precio XMR: $155.23
⚡ Consumo: 75W
```

---

## Example 3: /balance Command Output

```
🏊 **MONEROOCEAN POOL STATUS**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💎 **Balance Pendiente:**
   • 0.00000000 XMR
   • $0.00 USD

✅ **Ya Pagado:**
   • 0.00000000 XMR
   • $0.00 USD

📊 **Estadísticas:**
   • Hashrate pool: 0.00 H/s
   • Total hashes: 0
   • Último share: hace 3600 seg

💰 Precio XMR: $155.23
```

---

## Example 4: Automatic Periodic Update (Every 10 minutes)

```
🔥 **FIDUMINER ULTRA - Reporte Completo**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚡ **RENDIMIENTO EN TIEMPO REAL**
├ Hashrate: **948.12 H/s**
├ Promedio 1m: 882.34 H/s
├ Promedio 15m: 891.76 H/s
├ Récord: 1035.20 H/s
└ Hilos CPU: 8

📊 **SHARES (TRABAJO ENVIADO)**
├ Aceptados: ✅ 12
├ Rechazados: ❌ 0
└ Tasa de éxito: 100.0%

💰 **PRECIO DE XMR (LIVE)**
├ USD: $156.18 📈 (+3.12%)
└ BTC: ₿0.001634

💎 **GANANCIAS PROYECTADAS**
├ Por hora: 0.00005163 XMR ($0.0081)
├ Por día: 0.00123912 XMR ($0.19)
├ Por mes: 0.037174 XMR ($5.81)
└ Por año: 0.4523 XMR ($70.64)

⚡ **COSTOS DE ELECTRICIDAD**
├ Consumo: 75W (1.80 kWh/día)
├ Costo diario: $0.45
└ Ganancia neta/día: $-0.26

📈 **ESTA SESIÓN**
├ Tiempo activo: 2.1 hrs (0.1 días)
├ Ganado: 0.00010843 XMR
└ En USD: $0.017

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ 2025-10-19 14:25:30
🔗 Wallet: ...BhFnRBWj1aDy
```

---

## Example 5: Hashrate Alert (when change > 20%)

```
⚠️ **ALERTA DE HASHRATE**
Cambio: +28.3%
Anterior: 725.40 H/s
Actual: 930.80 H/s
```

---

## Bot Commands Summary

| Command | Description | Update Frequency |
|---------|-------------|------------------|
| `/stats` | Full comprehensive report | On demand |
| `/profit` | Detailed profitability breakdown | On demand |
| `/balance` | Pool balance and payment info | On demand |
| `/start` | Same as /stats | On demand |
| **Auto Update** | Full stats automatically | Every 10 minutes |
| **Hashrate Alert** | When hashrate changes >20% | Real-time |

---

## Features

✅ **Real-Time Data:**
- Live XMR price from CoinGecko
- 24h price change indicator
- BTC conversion rate
- Pool balance from MoneroOcean API

✅ **Comprehensive Metrics:**
- Current, 1-minute, and 15-minute hashrate averages
- Session record tracking
- Share acceptance rate
- CPU thread count

✅ **Profitability Tracking:**
- Hourly/daily/monthly/yearly projections
- Electricity cost calculations
- Net profit after expenses
- Session earnings tracking

✅ **Pool Monitoring:**
- Pending balance
- Total paid amount
- Pool-side hashrate
- Last share timestamp
- Total hashes submitted

✅ **Smart Alerts:**
- Hashrate drop/spike notifications
- Mining interruption alerts
- Performance anomaly detection

---

*All values update in real-time with live market data!*
