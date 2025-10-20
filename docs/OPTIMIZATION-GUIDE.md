# ⚡ XMR Mining Optimization Guide

Maximize your hashrate and efficiency with these proven techniques.

---

## 🎯 Quick Wins (Do These First!)

### 1. Enable Huge Pages (Linux)

**Impact:** +10-20% hashrate

```bash
# Temporary (resets on reboot)
sudo sysctl -w vm.nr_hugepages=1280

# Permanent
echo "vm.nr_hugepages=1280" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

**Verification:**
```bash
cat /proc/meminfo | grep HugePages
# Should show: HugePages_Total: 1280
```

### 2. Disable CPU Governor (Linux)

**Impact:** +5-10% hashrate

```bash
# Set to performance mode
echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
```

**Make permanent:**
```bash
sudo apt-get install cpufrequtils
echo 'GOVERNOR="performance"' | sudo tee /etc/default/cpufrequtils
sudo systemctl restart cpufrequtils
```

### 3. Optimize Thread Count

**Impact:** +5-15% hashrate

Edit `miner/config.json`:

```json
{
  "cpu": {
    "max-threads-hint": 75  // Start here
  }
}
```

**Find your optimal value:**
- 50% = Low power, educational mining
- 75% = Balanced (recommended)
- 90% = Maximum hashrate
- 100% = May cause system lag

**Test different values:**
```bash
# Change config, then:
docker restart xmr-miner

# Monitor hashrate:
./scripts/status.sh
```

---

## 🔧 Advanced Optimizations

### 4. CPU Core Pinning

**Impact:** +3-7% hashrate (reduces context switching)

Edit `docker-compose.yml`:

```yaml
services:
  miner:
    cpuset: "0-3"  # Pin to specific cores
```

**How to choose cores:**

```bash
# See CPU topology
lscpu

# For 4-core CPU: use "0-3"
# For 8-core CPU: use "0-7" or "0-5" (save 2 for system)
# For 6-core CPU: use "0-5" or "0-4"
```

### 5. MSR (Model-Specific Register) Optimization

**Impact:** +5-10% hashrate (Intel CPUs)

**Linux:**
```bash
# Load MSR module
sudo modprobe msr

# Make permanent
echo "msr" | sudo tee -a /etc/modules
```

**Update docker-compose.yml:**
```yaml
services:
  miner:
    devices:
      - /dev/cpu:/dev/cpu  # Allow MSR access
```

### 6. Disable Hyperthreading (Sometimes)

**Impact:** Varies (-10% to +10%)

Some CPUs perform better with HT disabled.

**Test both configurations:**
```bash
# Disable in BIOS
# Or on Linux:
echo off | sudo tee /sys/devices/system/cpu/smt/control
```

### 7. Memory Tuning

**Impact:** +2-5% hashrate

Edit `docker-compose.yml`:

```yaml
services:
  miner:
    mem_limit: 4g  # Increase if you have RAM available
    memswap_limit: 4g  # Prevent swap usage
```

---

## 💻 Hardware-Specific Tips

### Intel CPUs

**Best performance:**
- Enable AES-NI in BIOS
- Disable C-states (power saving)
- Use performance power plan

**Older Intel (Pre-2015):**
```json
{
  "cpu": {
    "hw-aes": false  // May help old CPUs
  }
}
```

### AMD Ryzen

**Best performance:**
- Update to latest BIOS
- Enable PBO (Precision Boost Overdrive) if available
- Consider overclocking

**Ryzen-specific:**
```json
{
  "cpu": {
    "max-threads-hint": 100,  // Ryzen handles this well
    "priority": 5  // Higher priority
  }
}
```

---

## 🌐 Network Optimizations

### 8. Choose Closest Pool

**Impact:** Lower latency = fewer stale shares

**Test pool latency:**
```bash
# SupportXMR (US)
ping pool.supportxmr.com

# SupportXMR (EU)
ping pool.supportxmr.com

# MoneroOcean (auto-selects region)
ping gulf.moneroocean.stream
```

Use the pool with **lowest ping**.

### 9. Enable Keep-Alive

**Impact:** Fewer reconnections

Edit `miner/config.json`:

```json
{
  "pools": [{
    "keepalive": true,  // Already enabled in our config
    "nicehash": false
  }]
}
```

### 10. Configure Failover Pools

**Impact:** No downtime if primary pool fails

Edit `miner/config.json`:

```json
{
  "pools": [
    {
      "url": "pool.supportxmr.com:3333",
      "user": "YOUR_WALLET",
      "priority": 1
    },
    {
      "url": "gulf.moneroocean.stream:10128",
      "user": "YOUR_WALLET",
      "priority": 2  // Backup pool
    }
  ]
}
```

---

## 📊 Monitoring & Tuning

### 11. Watch Temperatures

**Critical:** High temps = thermal throttling = lower hashrate

```bash
# Linux - install sensors
sudo apt-get install lm-sensors
sensors

# Monitor while mining
watch -n 2 sensors
```

**Safe ranges:**
- ✅ <70°C: Excellent
- ⚠️ 70-80°C: Warm but OK
- 🔥 80-90°C: Hot, consider better cooling
- 🛑 >90°C: Throttling, stop mining!

### 12. Monitor Power Usage

```bash
# Use a Kill-A-Watt meter or similar
# Or estimate with:
sudo apt-get install powertop
sudo powertop
```

**Optimize for efficiency:**
- Calculate watts per hash
- Lower threads if power cost is high
- Consider undervolting CPU

### 13. Track Pool Statistics

Visit your pool's dashboard:
- **SupportXMR**: `https://supportxmr.com/#/dashboard?addr=YOUR_WALLET`
- **MoneroOcean**: `https://moneroocean.stream/#/dashboard?addr=YOUR_WALLET`

**Watch for:**
- ✅ <5% rejected shares (normal)
- ⚠️ >10% rejected (check network/pool)
- ✅ Consistent hashrate (stable)
- ⚠️ Fluctuating hashrate (thermal issues?)

---

## 🎛️ Fine-Tuning Configuration

### 14. RandomX Tweaks

Edit `miner/config.json`:

```json
{
  "randomx": {
    "init": -1,  // Auto-detect
    "mode": "auto",  // Options: auto, fast, light
    "1gb-pages": false,  // Enable if supported
    "numa": true,  // Enable for multi-socket systems
    "scratchpad_prefetch_mode": 1  // Try values 0-2
  }
}
```

**Test `scratchpad_prefetch_mode`:**
- `0` = No prefetch
- `1` = Default (recommended)
- `2` = Aggressive (may help some CPUs)

### 15. Algorithm Selection

For **maximum earnings** (not just XMR), try MoneroOcean's auto-algo:

```json
{
  "pools": [{
    "algo": null,  // Let pool decide
    "coin": null,
    "url": "gulf.moneroocean.stream:10128"
  }]
}
```

This mines the most profitable algorithm for your CPU.

---

## 💡 Environmental Optimizations

### 16. Room Temperature

**Impact:** Lower ambient = better cooling = higher sustained hashrate

- Use air conditioning if profitable
- Mine in basement (cooler)
- Direct airflow to PC
- Remove PC case side panel

### 17. Mining Schedule

**Impact:** Lower electricity rates = higher profit

If you have time-of-use electricity:

```bash
# Use cron to start/stop mining
crontab -e

# Mine during off-peak (example: 10pm - 8am)
0 22 * * * cd /path/to/xmr-mining-pro && ./scripts/start.sh
0 8 * * * cd /path/to/xmr-mining-pro && ./scripts/stop.sh
```

---

## 📈 Performance Benchmarking

### Baseline Your System

```bash
# Start mining
./scripts/start.sh

# Wait 15 minutes for stabilization
sleep 900

# Check 15-minute average
curl -s http://localhost:8080/1/summary | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(f'15min avg: {data[\"hashrate\"][\"total\"][2]:.2f} H/s')
"
```

### Document Changes

Keep a log of optimizations:

```
Date       | Change Made           | Hashrate Before | Hashrate After | Delta
-----------|----------------------|-----------------|----------------|-------
2025-01-20 | Baseline             | -               | 250 H/s        | -
2025-01-20 | Enable huge pages    | 250 H/s         | 285 H/s        | +14%
2025-01-20 | Thread tuning 75->90 | 285 H/s         | 305 H/s        | +7%
2025-01-20 | MSR optimization     | 305 H/s         | 325 H/s        | +6.5%
```

---

## ⚖️ Efficiency vs. Profit

**Don't just chase hashrate!** Optimize for **profitability**:

```
Profit = (Hashrate × XMR_Value) - (Power_Watts × Hours × kWh_Cost)
```

**Example:**
- Scenario A: 500 H/s @ 100W = more profitable
- Scenario B: 550 H/s @ 150W = less profitable (higher power)

**Calculate efficiency:**
```python
# Hashes per watt
efficiency = hashrate / power_watts

# Example:
# 500 H/s ÷ 100W = 5.0 H/W
# 550 H/s ÷ 150W = 3.67 H/W

# Scenario A is 36% more efficient!
```

---

## 🚀 Expected Results

### Intel i5-8400 (Typical Older Intel)

| Optimization Level | Hashrate | Power | Efficiency |
|-------------------|----------|-------|------------|
| Stock | 250 H/s | 75W | 3.33 H/W |
| + Huge Pages | 285 H/s | 75W | 3.80 H/W |
| + Thread Tuning | 305 H/s | 80W | 3.81 H/W |
| + MSR | 325 H/s | 80W | 4.06 H/W |
| **Fully Optimized** | **325 H/s** | **80W** | **+30% vs stock** |

### Intel i7-9700K (High-End)

| Optimization Level | Hashrate |
|-------------------|----------|
| Stock | 600 H/s |
| Fully Optimized | 800 H/s |

### AMD Ryzen 5 3600

| Optimization Level | Hashrate |
|-------------------|----------|
| Stock | 5,000 H/s |
| Fully Optimized | 6,500 H/s |

---

## ✅ Optimization Checklist

Use this to track your progress:

- [ ] Huge pages enabled
- [ ] CPU governor set to performance
- [ ] Thread count optimized (tested 50%, 75%, 90%)
- [ ] CPU cores pinned
- [ ] MSR module loaded
- [ ] Temperatures monitored (<80°C)
- [ ] Power consumption measured
- [ ] Closest pool selected (lowest ping)
- [ ] Failover pools configured
- [ ] RandomX mode tested (auto/fast/light)
- [ ] Scratchpad prefetch tested (0, 1, 2)
- [ ] Pool statistics reviewed
- [ ] Efficiency calculated (H/W)
- [ ] All changes documented

---

## 🎯 Final Tips

1. **One change at a time** - Test each optimization individually
2. **Wait 15 minutes** - Let hashrate stabilize before judging
3. **Document everything** - Keep notes on what works
4. **Watch temperatures** - Don't sacrifice hardware for 5% more hash
5. **Calculate profitability** - Hashrate ≠ Profit
6. **Be patient** - Mining is a marathon, not a sprint

---

**Happy optimizing!** ⚡🎯

Remember: The best optimization is **cheap electricity**. Hardware tweaks help, but location matters most!
