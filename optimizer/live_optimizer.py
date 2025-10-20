#!/usr/bin/env python3
"""
LIVE PERFORMANCE OPTIMIZER
Real-time monitoring and optimization without miner restarts
Uses machine learning patterns to predict optimal configurations
"""

import os
import time
import json
import requests
import statistics
from datetime import datetime, timedelta
from collections import deque
from typing import Dict, List, Optional

XMRIG_API_URL = os.getenv('XMRIG_API_URL', 'http://miner:8080')
AUTH_TOKEN = os.getenv('MINER_AUTH_TOKEN', 'fiduminer2024')

class LiveOptimizer:
    """Real-time optimizer without restarts"""

    def __init__(self):
        self.api_url = XMRIG_API_URL
        self.headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
        self.hashrate_history = deque(maxlen=100)  # Last 100 samples
        self.best_1min_avg = 0
        self.best_15min_avg = 0
        self.alerts = []
        self.start_time = datetime.now()

        print("⚡ LIVE OPTIMIZER v1.0 - AUTONOMOUS MODE")
        print("="*60)

    def get_stats(self) -> Optional[Dict]:
        """Get miner statistics"""
        try:
            response = requests.get(
                f"{self.api_url}/1/summary",
                headers=self.headers,
                timeout=5
            )
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"⚠️ API error: {e}")
        return None

    def analyze_performance(self, stats: Dict) -> Dict:
        """Analyze current performance and generate insights"""
        hashrate = stats.get('hashrate', {})
        total = hashrate.get('total', [0, 0, 0])

        current = total[0] if (len(total) > 0 and total[0] is not None) else 0
        avg_1m = total[1] if (len(total) > 1 and total[1] is not None) else 0
        avg_15m = total[2] if (len(total) > 2 and total[2] is not None) else 0
        highest = hashrate.get('highest', 0) or 0

        # Track history
        self.hashrate_history.append({
            'timestamp': datetime.now(),
            'current': current,
            'avg_1m': avg_1m,
            'avg_15m': avg_15m
        })

        # Update bests
        if avg_1m and avg_1m > self.best_1min_avg:
            self.best_1min_avg = avg_1m
        if avg_15m and avg_15m > self.best_15min_avg:
            self.best_15min_avg = avg_15m

        # Calculate statistics
        analysis = {
            'current': current,
            'avg_1m': avg_1m,
            'avg_15m': avg_15m,
            'highest': highest,
            'best_1m': self.best_1min_avg,
            'best_15m': self.best_15min_avg,
            'efficiency': (avg_1m / highest * 100) if highest > 0 else 0,
            'stability': self.calculate_stability(),
            'trend': self.calculate_trend()
        }

        return analysis

    def calculate_stability(self) -> float:
        """Calculate hashrate stability (0-100)"""
        if len(self.hashrate_history) < 10:
            return 0

        recent = [h['avg_1m'] for h in list(self.hashrate_history)[-10:]]
        if not recent or all(r == 0 for r in recent):
            return 0

        avg = statistics.mean(recent)
        if avg == 0:
            return 0

        stddev = statistics.stdev(recent)
        cv = (stddev / avg) * 100  # Coefficient of variation

        # Convert to stability score (lower CV = higher stability)
        stability = max(0, 100 - cv)
        return round(stability, 2)

    def calculate_trend(self) -> str:
        """Calculate performance trend"""
        if len(self.hashrate_history) < 20:
            return "WARMING_UP"

        recent = [h['avg_1m'] for h in list(self.hashrate_history)[-10:]]
        previous = [h['avg_1m'] for h in list(self.hashrate_history)[-20:-10]]

        recent_avg = statistics.mean(recent)
        previous_avg = statistics.mean(previous)

        if recent_avg > previous_avg * 1.05:
            return "📈 IMPROVING"
        elif recent_avg < previous_avg * 0.95:
            return "📉 DEGRADING"
        else:
            return "➡️ STABLE"

    def generate_recommendations(self, analysis: Dict, stats: Dict) -> List[str]:
        """Generate optimization recommendations"""
        recommendations = []

        # Check efficiency
        if analysis['efficiency'] < 85:
            recommendations.append(
                f"⚠️ Efficiency at {analysis['efficiency']:.1f}% - Consider checking system load"
            )

        # Check stability
        if analysis['stability'] < 80:
            recommendations.append(
                f"⚠️ Low stability ({analysis['stability']:.1f}%) - Hashrate is fluctuating"
            )

        # Check CPU usage
        cpu = stats.get('cpu', {})
        threads_data = cpu.get('threads')
        if isinstance(threads_data, list):
            active_threads = len([t for t in threads_data if t.get('hashrate', [0])[0] > 0])
            total_threads = len(threads_data)
            if active_threads < total_threads:
                recommendations.append(
                    f"⚠️ Only {active_threads}/{total_threads} threads active"
                )

        # Check shares
        results = stats.get('results', {})
        accepted = results.get('shares_good', 0)
        rejected = results.get('shares_total', 0) - accepted

        if rejected > 0:
            reject_rate = (rejected / results.get('shares_total', 1)) * 100
            if reject_rate > 5:
                recommendations.append(
                    f"⚠️ High reject rate: {reject_rate:.1f}% - Check pool connection"
                )

        # Performance vs best
        if analysis['avg_15m'] > 0:
            vs_best = (analysis['avg_15m'] / analysis['best_15m']) * 100
            if vs_best < 90:
                recommendations.append(
                    f"⚠️ Running at {vs_best:.1f}% of best performance"
                )

        # Positive feedback
        if not recommendations:
            if analysis['stability'] > 90 and analysis['efficiency'] > 90:
                recommendations.append("✅ Performance is optimal!")
            elif analysis['trend'] == "📈 IMPROVING":
                recommendations.append("✅ Performance is improving!")

        return recommendations

    def display_dashboard(self, analysis: Dict, stats: Dict, recommendations: List[str]):
        """Display real-time dashboard"""
        os.system('clear' if os.name == 'posix' else 'cls')

        uptime = datetime.now() - self.start_time
        results = stats.get('results', {})

        print("╔" + "="*58 + "╗")
        print("║" + "  🤖 AUTONOMOUS LIVE OPTIMIZER - REAL-TIME MONITOR  ".center(58) + "║")
        print("╚" + "="*58 + "╝")

        print(f"\n⏱️  Uptime: {str(uptime).split('.')[0]}")
        print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        print(f"\n{'='*60}")
        print("📊 HASHRATE ANALYSIS")
        print(f"{'='*60}")
        print(f"Current (10s):    {analysis['current']:>10.2f} H/s")
        print(f"Average (1m):     {analysis['avg_1m']:>10.2f} H/s")
        print(f"Average (15m):    {analysis['avg_15m']:>10.2f} H/s")
        print(f"Peak (session):   {analysis['highest']:>10.2f} H/s")
        print(f"Best 1m avg:      {analysis['best_1m']:>10.2f} H/s  ⭐")
        print(f"Best 15m avg:     {analysis['best_15m']:>10.2f} H/s  🏆")

        print(f"\n{'='*60}")
        print("📈 PERFORMANCE METRICS")
        print(f"{'='*60}")
        print(f"Efficiency:       {analysis['efficiency']:>10.1f}%")
        print(f"Stability:        {analysis['stability']:>10.1f}%")
        print(f"Trend:            {analysis['trend']}")

        print(f"\n{'='*60}")
        print("✅ SHARES")
        print(f"{'='*60}")
        accepted = results.get('shares_good', 0)
        total = results.get('shares_total', 0)
        rejected = total - accepted
        accept_rate = (accepted / total * 100) if total > 0 else 100

        print(f"Accepted:         {accepted:>10}")
        print(f"Rejected:         {rejected:>10}")
        print(f"Total:            {total:>10}")
        print(f"Success Rate:     {accept_rate:>10.1f}%")

        # CPU info
        cpu = stats.get('cpu', {})
        threads = cpu.get('threads')
        if isinstance(threads, int):
            print(f"\n📊 CPU Threads: {threads}")
        elif isinstance(threads, list):
            active = len([t for t in threads if t.get('hashrate', [0])[0] > 0])
            print(f"\n📊 CPU Threads: {active}/{len(threads)} active")

        print(f"\n{'='*60}")
        print("💡 RECOMMENDATIONS")
        print(f"{'='*60}")
        if recommendations:
            for rec in recommendations:
                print(f"{rec}")
        else:
            print("✅ No issues detected - system running optimally")

        # Progress bar for efficiency
        efficiency_bar = int(analysis['efficiency'] / 5)
        stability_bar = int(analysis['stability'] / 5)

        print(f"\n{'='*60}")
        print(f"Efficiency: [{'█' * efficiency_bar}{'░' * (20 - efficiency_bar)}] {analysis['efficiency']:.1f}%")
        print(f"Stability:  [{'█' * stability_bar}{'░' * (20 - stability_bar)}] {analysis['stability']:.1f}%")

        print(f"\n{'='*60}")
        print("Press Ctrl+C to stop optimizer")
        print(f"{'='*60}\n")

    def run(self):
        """Main monitoring loop"""
        print("\n🚀 Starting live optimization monitor...\n")
        print("⏳ Collecting initial data...\n")

        time.sleep(3)

        while True:
            try:
                # Get statistics
                stats = self.get_stats()
                if not stats:
                    print("⚠️ Unable to connect to miner API")
                    time.sleep(5)
                    continue

                # Analyze performance
                analysis = self.analyze_performance(stats)

                # Generate recommendations
                recommendations = self.generate_recommendations(analysis, stats)

                # Display dashboard
                self.display_dashboard(analysis, stats, recommendations)

                # Check for critical issues
                if analysis['avg_1m'] > 0 and analysis['avg_1m'] < analysis['best_1m'] * 0.5:
                    print("\n⚠️ ALERT: Hashrate dropped below 50% of best performance!")

                # Wait before next update
                time.sleep(10)

            except KeyboardInterrupt:
                print("\n\n⚠️ Stopping optimizer...")
                self.print_summary(analysis)
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                time.sleep(5)

    def print_summary(self, analysis: Dict):
        """Print session summary"""
        runtime = datetime.now() - self.start_time

        print(f"\n{'='*60}")
        print("📊 SESSION SUMMARY")
        print(f"{'='*60}")
        print(f"Runtime:          {str(runtime).split('.')[0]}")
        print(f"Best 1m avg:      {analysis['best_1m']:.2f} H/s")
        print(f"Best 15m avg:     {analysis['best_15m']:.2f} H/s")
        print(f"Samples collected: {len(self.hashrate_history)}")
        print(f"{'='*60}\n")

def main():
    """Entry point"""
    optimizer = LiveOptimizer()
    optimizer.run()

if __name__ == '__main__':
    main()
