# 💼 Monero Wallet Setup Guide

Before you can mine XMR, you need a wallet address to receive your earnings. This guide will help you set one up.

---

## 🎯 Quick Start (Recommended)

### Option 1: Monero GUI Wallet (Official)

**Best for:** Beginners, desktop users, full control

1. **Download Monero GUI**
   - Visit: https://www.getmonero.org/downloads/
   - Choose your OS (Windows, macOS, Linux)
   - Verify PGP signature (recommended for security)

2. **Install the wallet**
   - Windows: Run the .exe installer
   - macOS: `brew install --cask monero-wallet` or download DMG
   - Linux: Extract and run, or use package manager

3. **Create your wallet**
   - Launch Monero Wallet GUI
   - Click "Create new wallet"
   - Choose "Standard" wallet
   - Select language

4. **CRITICAL: Save your seed phrase!**
   - You'll see 25 words
   - **Write them down on paper** (not digital!)
   - Store in a safe place
   - ⚠️ **If you lose these, your XMR is gone forever!**

5. **Create a strong password**
   - Used to access wallet on this device
   - Different from seed phrase
   - Use password manager

6. **Copy your wallet address**
   - After wallet loads, click "Receive"
   - Copy the long address (starts with 4...)
   - Example: `4AdUndXHHZ6cfufTMvppY6JwXNouMBzSkbLYfpAV5Usx...`

7. **Use this address for mining!**
   ```bash
   cd xmr-mining-pro
   ./scripts/setup.sh
   # Paste your address when prompted
   ```

---

### Option 2: MyMonero (Web/Mobile) - Quick but Less Secure

**Best for:** Quick testing, small amounts

1. **Visit:** https://mymonero.com or download mobile app
2. **Create new wallet**
3. **Save your mnemonic seed** (critical!)
4. **Copy wallet address**

⚠️ **Note:** Web wallets are less secure. Only use for small mining amounts.

---

### Option 3: Hardware Wallet (Most Secure)

**Best for:** Large amounts, maximum security

**Supported devices:**
- Ledger Nano S/X
- Trezor Model T

**Setup:**
1. Follow device instructions to initialize
2. Install Monero app on device
3. Use with Monero GUI in "Hardware wallet" mode
4. Your XMR is secured by the hardware device

---

## 📱 Mobile Wallets

### Cake Wallet (iOS & Android)

1. Download from App Store or Google Play
2. Create new Monero wallet
3. Save seed phrase (write on paper!)
4. Copy receiving address

### Monerujo (Android)

1. Download from Google Play or F-Droid
2. Create wallet
3. Save seed phrase
4. Use for mining payouts

---

## 🔐 Security Best Practices

### Critical Rules

✅ **DO:**
- Write seed phrase on paper
- Store in fireproof safe or safety deposit box
- Use strong, unique password
- Verify download signatures
- Use official wallets only
- Keep software updated

❌ **DON'T:**
- Store seed phrase digitally (no photos, no cloud!)
- Share your seed with anyone
- Use web wallets for large amounts
- Click links in emails/DMs about "wallet updates"
- Reuse passwords from other sites

### Seed Phrase Security

Your **25-word seed phrase** is the master key to your XMR:

```
Example (DO NOT USE THIS):
abbey abbey abbey abbey abbey abbey abbey
abbey abbey abbey abbey abbey abbey abbey
abbey abbey abbey abbey abbey abbey abbey
abbey abbey abbey abbey
```

**Backup strategies:**
1. Write on paper, store in safe
2. Metal backup plate (fireproof)
3. Split between 2+ secure locations
4. Consider multisig for large amounts

---

## 💰 Understanding Your Wallet Address

### Primary Address

```
4AdUndXHHZ6cfufTMvppY6JwXNouMBzSkbLYfpAV5Usx...
```

- Starts with `4` (mainnet)
- 95 characters long
- This is your "public" receiving address
- **Safe to share** - use for mining pools

### Integrated Address (Optional)

For tracking specific payments:
- Longer address with embedded payment ID
- Useful for exchanges
- Not needed for mining

### Subaddresses (Recommended)

- Create unlimited receiving addresses
- Better privacy
- All funds go to same wallet
- Create in Monero GUI: Receive → New Subaddress

**For mining:** You can use primary or subaddress.

---

## 📊 Wallet Synchronization

### First Launch

The wallet needs to sync with blockchain (~150 GB):

**Options:**

1. **Full Node (Recommended for privacy)**
   - Downloads entire blockchain
   - Takes 1-2 days
   - Requires ~150 GB disk space
   - Most private option

2. **Remote Node (Quick start)**
   - Connects to someone else's node
   - Ready in minutes
   - Slightly less private
   - Good for getting started

**To use remote node:**
- In Monero GUI: Settings → Node
- Toggle "Remote node"
- Select from list or use: `node.supportxmr.com:18081`

---

## 🎯 Setup for Mining

### Step 1: Get Your Address

Using Monero GUI:
```
1. Open wallet
2. Click "Receive" tab
3. Click "Copy" next to your address
4. Your clipboard now has: 4AdUnd...
```

### Step 2: Configure Mining Software

Using our XMR Mining Pro setup:

```bash
cd ~/xmr-mining-pro
./scripts/setup.sh

# When prompted for wallet:
# Paste your address (Ctrl+V)
```

Or manual configuration:
```bash
nano .env

# Add your address:
XMR_WALLET=4AdUndXHHZ6cfufTMvppY6JwXNouMBzSkbLYfpAV5Usx...
```

### Step 3: Verify Configuration

```bash
# Check miner config
cat miner/config.json | grep user

# Should show:
"user": "4AdUndXHHZ6cfufTMvppY6JwXNouMBzSkbLYfpAV5Usx...",
```

---

## 💸 Receiving Mining Payouts

### Pool Minimum Payouts

Different pools have different thresholds:

| Pool | Minimum Payout | Time to Reach* |
|------|----------------|----------------|
| **MoneroOcean** | 0.003 XMR | ~6-30 days |
| **SupportXMR** | 0.1 XMR | ~200-1000 days |
| **HashVault** | 0.1 XMR | ~200-1000 days |
| **P2Pool** | None (PPLNS) | Varies |

*Time estimates for 250-500 H/s hashrate

⚠️ **With low hashrate:** Use MoneroOcean or P2Pool for faster payouts.

### Checking Your Balance

**In pool dashboard:**
```
SupportXMR: https://supportxmr.com/#/dashboard?addr=YOUR_WALLET
MoneroOcean: https://moneroocean.stream/#/dashboard?addr=YOUR_WALLET
```

**In your wallet:**
- Payments appear after confirmation (10-20 minutes)
- Wallet must be synchronized
- Check "Transactions" tab

---

## 🔍 Testing Your Wallet

Before mining, test your setup:

1. **Verify address is valid:**
   ```bash
   # Should be 95 characters, start with 4
   echo "4AdUndXHHZ6cfufTMvppY6JwXNouMBzSkbLYfpAV5Usx..." | wc -c
   ```

2. **Test with faucet (optional):**
   - Visit a Monero testnet faucet
   - Send small amount to verify wallet works
   - Most faucets are empty, but worth trying

3. **Check pool stats:**
   ```bash
   # After mining for 30 minutes
   # Visit your pool dashboard
   # Should show your hashrate
   ```

---

## 📱 Monitoring on Mobile

Want to check mining while away?

1. **Install Cake Wallet or Monerujo**
2. **Restore using your seed phrase**
   - Or create view-only wallet
3. **Monitor balance remotely**

**View-Only Wallet:**
- Can see balance
- **Cannot spend** (extra secure)
- Perfect for monitoring

To create in Monero GUI:
- Settings → Show seed & keys
- Copy "View key"
- On mobile: Restore → View-Only
- Enter address + view key

---

## 🛠️ Troubleshooting

### "Invalid wallet address" error

✅ **Check:**
- Address is exactly 95 characters
- Starts with `4` (number four)
- No spaces or line breaks
- Not a payment ID or integrated address

### Wallet won't synchronize

✅ **Try:**
- Switch to remote node
- Check internet connection
- Restart wallet
- Update to latest version

### No mining payouts received

✅ **Verify:**
- Wallet address in miner config
- Pool minimum payout not reached
- Wallet is synchronized
- Check pool dashboard for pending balance

### Lost wallet password

- ✅ Use your 25-word seed phrase to restore
- Create new password
- **If you lost seed phrase:** XMR is unrecoverable

---

## 📚 Advanced Topics

### Running Your Own Node

**Benefits:**
- Maximum privacy
- Support network
- Faster sync for multiple devices

**Requirements:**
- ~150 GB disk space
- Good internet connection
- Can run alongside mining

**Setup:**
```bash
# Download monerod
# Included with Monero GUI
# Or standalone from getmonero.org

# Run
./monerod --detach
```

### Multisig Wallets

For securing large amounts:
- Requires M of N signatures
- E.g., 2-of-3: need 2 people to spend
- Advanced setup

### Cold Storage

For long-term holding:
1. Create wallet on offline computer
2. Record seed phrase
3. Never connect wallet to internet
4. Transfer XMR to address
5. Store seed phrase securely

---

## ✅ Wallet Setup Checklist

Before you start mining, verify:

- [ ] Wallet created (Monero GUI or alternative)
- [ ] Seed phrase written on paper
- [ ] Seed phrase stored in safe location
- [ ] Strong password set
- [ ] Wallet address copied (95 chars, starts with 4)
- [ ] Address configured in mining setup
- [ ] Wallet can synchronize (full node or remote)
- [ ] Pool minimum payout understood
- [ ] Backup of wallet file (optional)

---

## 🎯 Ready to Mine!

Once your wallet is set up:

```bash
cd ~/xmr-mining-pro
./scripts/setup.sh  # Configure with your wallet
./scripts/start.sh  # Start mining!
```

Your mined XMR will appear in your wallet once you reach the pool's minimum payout!

---

## 🔗 Official Resources

- **Monero GUI:** https://www.getmonero.org/downloads/
- **User Guides:** https://www.getmonero.org/resources/user-guides/
- **Reddit:** r/monerosupport
- **StackExchange:** https://monero.stackexchange.com/

---

**Your keys, your crypto. Stay secure!** 🔐💼
