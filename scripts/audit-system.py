#!/usr/bin/env python3
"""
MINING SYSTEM AUDITOR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Complete audit to verify:
✅ Real miner is running and mining to real pool
✅ Real money transactions (XMR balance checks)
✅ Real network connections (no simulation)
✅ Bot is reporting real data (API connectivity)
✅ All components are properly configured
"""

import os
import sys
import json
import requests
import socket
from datetime import datetime
from typing import Dict, List, Tuple

class Color:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    END = '\033[0m'

class SystemAuditor:
    def __init__(self):
        self.checks_passed = 0
        self.checks_failed = 0
        self.checks_warning = 0
        self.results = []

    def print_header(self, text: str):
        print(f"\n{Color.BOLD}{Color.BLUE}{'='*70}")
        print(f"{text.center(70)}")
        print(f"{'='*70}{Color.END}\n")

    def check(self, name: str, status: bool, message: str, warning: bool = False):
        """Record check result"""
        if status:
            icon = f"{Color.GREEN}✅"
            self.checks_passed += 1
        elif warning:
            icon = f"{Color.YELLOW}⚠️ "
            self.checks_warning += 1
        else:
            icon = f"{Color.RED}❌"
            self.checks_failed += 1

        print(f"{icon} {name:<45} {Color.END}{message}")
        self.results.append({
            'name': name,
            'status': status,
            'message': message,
            'warning': warning
        })

    # ═══════════════════════════════════════════════════════════
    # MINER CHECKS
    # ═══════════════════════════════════════════════════════════

    def check_miner_api(self) -> Tuple[bool, Dict]:
        """Check if XMRig API is responding"""
        try:
            api_url = os.getenv('XMRIG_API_URL', 'http://localhost:8080')
            auth_token = os.getenv('MINER_AUTH_TOKEN', 'fiduminer2024')

            headers = {"Authorization": f"Bearer {auth_token}"}
            response = requests.get(f"{api_url}/1/summary", headers=headers, timeout=5)

            if response.status_code == 200:
                data = response.json()
                self.check("Miner API Connection", True, f"{api_url} - ACTIVE")
                return True, data
            else:
                self.check("Miner API Connection", False, f"HTTP {response.status_code}")
                return False, {}

        except Exception as e:
            self.check("Miner API Connection", False, str(e))
            return False, {}

    def check_miner_hashrate(self, miner_data: Dict) -> bool:
        """Verify miner is actually hashing"""
        hashrate = miner_data.get('hashrate', {}).get('total', [0])[0]

        if hashrate > 0:
            self.check("Miner Hashrate", True, f"{hashrate:.2f} H/s - REAL MINING ACTIVE")
            return True
        else:
            self.check("Miner Hashrate", False, "0 H/s - MINER NOT HASHING!")
            return False

    def check_miner_pool_connection(self, miner_data: Dict) -> bool:
        """Verify miner is connected to real pool"""
        connection = miner_data.get('connection', {})
        pool = connection.get('pool', 'Unknown')
        uptime = connection.get('uptime', 0)
        ping = connection.get('ping', 0)

        if uptime > 0:
            self.check("Pool Connection", True,
                      f"{pool} - Uptime: {uptime}s, Ping: {ping}ms")
            return True
        else:
            self.check("Pool Connection", False, "Not connected to pool")
            return False

    def check_shares_submitted(self, miner_data: Dict) -> bool:
        """Verify shares are being submitted (proof of work)"""
        results = miner_data.get('results', {})
        accepted = results.get('shares_good', 0)
        total = results.get('shares_total', 0)

        if accepted > 0:
            acceptance_rate = (accepted / total * 100) if total > 0 else 0
            self.check("Shares Submitted", True,
                      f"{accepted:,} accepted ({acceptance_rate:.1f}% acceptance)")
            return True
        else:
            self.check("Shares Submitted", False,
                      "No shares submitted yet", warning=True)
            return False

    # ═══════════════════════════════════════════════════════════
    # POOL & WALLET CHECKS
    # ═══════════════════════════════════════════════════════════

    def check_wallet_balance(self) -> bool:
        """Check REAL wallet balance on pool"""
        wallet = os.getenv('XMR_WALLET_ADDRESS', '')

        if not wallet:
            self.check("Wallet Configured", False, "No wallet address configured")
            return False

        self.check("Wallet Configured", True, f"...{wallet[-12:]}")

        try:
            # Check MoneroOcean balance
            response = requests.get(
                f'https://api.moneroocean.stream/miner/{wallet}/stats',
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                balance = data.get('amtDue', 0) / 1e12
                paid = data.get('amtPaid', 0) / 1e12
                total_earned = balance + paid

                self.check("Pool Balance (Real XMR)", True,
                          f"Pending: {balance:.8f} XMR, Paid: {paid:.8f} XMR")

                if total_earned > 0:
                    self.check("Real Earnings Detected", True,
                              f"Total: {total_earned:.8f} XMR - REAL MONEY!")
                else:
                    self.check("Real Earnings Detected", False,
                              "No earnings yet (new miner?)", warning=True)

                return True
            else:
                self.check("Pool Balance Check", False, f"API returned {response.status_code}")
                return False

        except Exception as e:
            self.check("Pool Balance Check", False, str(e))
            return False

    # ═══════════════════════════════════════════════════════════
    # TELEGRAM BOT CHECKS
    # ═══════════════════════════════════════════════════════════

    def check_telegram_bot_config(self) -> bool:
        """Verify Telegram bot is configured"""
        token = os.getenv('TELEGRAM_BOT_TOKEN', '')
        chat_id = os.getenv('TELEGRAM_CHAT_ID', '')

        if token and chat_id:
            self.check("Telegram Bot Config", True,
                      f"Token: ...{token[-8:]}, Chat: {chat_id}")
            return True
        else:
            missing = []
            if not token:
                missing.append("TELEGRAM_BOT_TOKEN")
            if not chat_id:
                missing.append("TELEGRAM_CHAT_ID")

            self.check("Telegram Bot Config", False,
                      f"Missing: {', '.join(missing)}")
            return False

    def check_telegram_bot_connectivity(self) -> bool:
        """Check if bot can connect to Telegram"""
        token = os.getenv('TELEGRAM_BOT_TOKEN', '')

        if not token:
            return False

        try:
            response = requests.get(
                f'https://api.telegram.org/bot{token}/getMe',
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                if data.get('ok'):
                    bot_name = data['result'].get('username', 'Unknown')
                    self.check("Telegram API Connection", True,
                              f"Bot: @{bot_name} - ACTIVE")
                    return True

            self.check("Telegram API Connection", False,
                      "Invalid token or connection failed")
            return False

        except Exception as e:
            self.check("Telegram API Connection", False, str(e))
            return False

    # ═══════════════════════════════════════════════════════════
    # MARKET DATA CHECKS
    # ═══════════════════════════════════════════════════════════

    def check_price_api(self) -> bool:
        """Verify we can get real XMR price"""
        try:
            response = requests.get(
                'https://api.coingecko.com/api/v3/simple/price?ids=monero&vs_currencies=usd',
                timeout=10
            )

            if response.status_code == 200:
                price = response.json()['monero']['usd']
                self.check("XMR Price API (CoinGecko)", True,
                          f"${price:.2f} USD - REAL LIVE DATA")
                return True
            else:
                self.check("XMR Price API", False, "CoinGecko API failed")
                return False

        except Exception as e:
            self.check("XMR Price API", False, str(e))
            return False

    def check_network_stats_api(self) -> bool:
        """Verify we can get real Monero network stats"""
        try:
            response = requests.get(
                'https://moneroblocks.info/api/get_stats',
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                difficulty = data.get('difficulty', 0)
                network_hr = difficulty / 120 / 1e9

                self.check("Network Stats API", True,
                          f"{network_hr:.2f} GH/s network hashrate - REAL DATA")
                return True
            else:
                self.check("Network Stats API", False, "API unavailable", warning=True)
                return False

        except Exception as e:
            self.check("Network Stats API", False, str(e), warning=True)
            return False

    # ═══════════════════════════════════════════════════════════
    # DOCKER & SYSTEM CHECKS
    # ═══════════════════════════════════════════════════════════

    def check_docker_services(self):
        """Check Docker services status"""
        import subprocess

        try:
            result = subprocess.run(['docker', 'ps', '--format', '{{.Names}}\t{{.Status}}'],
                                  capture_output=True, text=True, timeout=5)

            if result.returncode == 0:
                services = result.stdout.strip().split('\n')
                running = [s for s in services if 'Up' in s]

                self.check("Docker Services", True,
                          f"{len(running)} containers running")

                for service in running:
                    name = service.split('\t')[0]
                    status = service.split('\t')[1]
                    print(f"  {Color.CYAN}→ {name}: {status}{Color.END}")

                return True
            else:
                self.check("Docker Services", False, "Cannot query Docker")
                return False

        except Exception as e:
            self.check("Docker Services", False, str(e), warning=True)
            return False

    # ═══════════════════════════════════════════════════════════
    # MAIN AUDIT
    # ═══════════════════════════════════════════════════════════

    def run_full_audit(self):
        """Run complete system audit"""
        self.print_header("🔍 MINING SYSTEM AUDIT - VERIFYING REAL OPERATIONS")

        print(f"{Color.CYAN}Starting comprehensive audit...")
        print(f"This will verify all components are working with REAL data{Color.END}\n")

        # Section 1: Miner
        self.print_header("1️⃣  MINER STATUS")
        miner_ok, miner_data = self.check_miner_api()
        if miner_ok:
            self.check_miner_hashrate(miner_data)
            self.check_miner_pool_connection(miner_data)
            self.check_shares_submitted(miner_data)

        # Section 2: Wallet & Pool
        self.print_header("2️⃣  WALLET & POOL (REAL MONEY)")
        self.check_wallet_balance()

        # Section 3: Telegram Bot
        self.print_header("3️⃣  TELEGRAM BOT")
        if self.check_telegram_bot_config():
            self.check_telegram_bot_connectivity()

        # Section 4: Market Data APIs
        self.print_header("4️⃣  MARKET DATA (REAL PRICES)")
        self.check_price_api()
        self.check_network_stats_api()

        # Section 5: System
        self.print_header("5️⃣  SYSTEM & DOCKER")
        self.check_docker_services()

        # Summary
        self.print_summary()

    def print_summary(self):
        """Print audit summary"""
        self.print_header("📊 AUDIT SUMMARY")

        total = self.checks_passed + self.checks_failed + self.checks_warning

        print(f"{Color.GREEN}{Color.BOLD}✅ Passed:  {self.checks_passed}/{total}{Color.END}")
        print(f"{Color.YELLOW}{Color.BOLD}⚠️  Warning: {self.checks_warning}/{total}{Color.END}")
        print(f"{Color.RED}{Color.BOLD}❌ Failed:  {self.checks_failed}/{total}{Color.END}")

        # Calculate score
        score = (self.checks_passed / total * 100) if total > 0 else 0

        print(f"\n{Color.BOLD}Overall Score: {score:.1f}%{Color.END}")

        if score >= 90:
            print(f"\n{Color.GREEN}{Color.BOLD}🎉 EXCELLENT! System is fully operational with REAL mining.{Color.END}")
        elif score >= 70:
            print(f"\n{Color.YELLOW}{Color.BOLD}⚠️  GOOD, but some issues need attention.{Color.END}")
        else:
            print(f"\n{Color.RED}{Color.BOLD}❌ CRITICAL ISSUES detected. System may not be mining properly.{Color.END}")

        # Save report
        self.save_report()

    def save_report(self):
        """Save audit report to file"""
        report = {
            'audit_date': datetime.now().isoformat(),
            'total_checks': self.checks_passed + self.checks_failed + self.checks_warning,
            'passed': self.checks_passed,
            'failed': self.checks_failed,
            'warnings': self.checks_warning,
            'score': (self.checks_passed / (self.checks_passed + self.checks_failed + self.checks_warning) * 100),
            'results': self.results
        }

        try:
            report_file = '/tmp/mining_audit_report.json'
            with open(report_file, 'w') as f:
                json.dump(report, f, indent=2)

            print(f"\n{Color.GREEN}📄 Report saved to: {report_file}{Color.END}")

        except Exception as e:
            print(f"\n{Color.YELLOW}⚠️  Could not save report: {e}{Color.END}")

def main():
    print(f"{Color.BOLD}{Color.CYAN}")
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║                                                                  ║")
    print("║           🔍 MINING SYSTEM AUDITOR v1.0                         ║")
    print("║                                                                  ║")
    print("║   Verifies REAL mining operations - NO SIMULATION               ║")
    print("║                                                                  ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print(Color.END)

    auditor = SystemAuditor()
    auditor.run_full_audit()

    print(f"\n{Color.BOLD}Audit complete!{Color.END}\n")

if __name__ == '__main__':
    main()
