#!/usr/bin/env python3
"""
AUTONOMOUS MINING OPTIMIZER
Continuously monitors and optimizes miner performance using ML-inspired techniques
Real-time adaptive optimization without manual intervention
"""

import os
import sys
import time
import json
import requests
import statistics
from datetime import datetime
from typing import Dict, List, Any, Optional

# Configuration
XMRIG_API_URL = os.getenv('XMRIG_API_URL', 'http://miner:8080')
AUTH_TOKEN = os.getenv('MINER_AUTH_TOKEN', 'fiduminer2024')
OPTIMIZATION_INTERVAL = int(os.getenv('OPTIMIZATION_INTERVAL', '300'))  # 5 minutes
BENCHMARK_DURATION = int(os.getenv('BENCHMARK_DURATION', '120'))  # 2 minutes per test

class PerformanceTracker:
    """Tracks and analyzes mining performance"""

    def __init__(self):
        self.history = []
        self.best_config = None
        self.best_hashrate = 0
        self.current_generation = 0

    def add_sample(self, hashrate: float, config: Dict):
        """Add a performance sample"""
        self.history.append({
            'timestamp': datetime.now().isoformat(),
            'hashrate': hashrate,
            'config': config,
            'generation': self.current_generation
        })

        if hashrate > self.best_hashrate:
            self.best_hashrate = hashrate
            self.best_config = config.copy()
            print(f"🎉 NEW BEST: {hashrate:.2f} H/s")

    def get_recent_avg(self, samples: int = 10) -> float:
        """Get recent average hashrate"""
        if not self.history:
            return 0
        recent = [h['hashrate'] for h in self.history[-samples:]]
        return statistics.mean(recent) if recent else 0

    def get_trend(self) -> str:
        """Determine if performance is improving"""
        if len(self.history) < 20:
            return "warming_up"

        recent = [h['hashrate'] for h in self.history[-10:]]
        previous = [h['hashrate'] for h in self.history[-20:-10]]

        recent_avg = statistics.mean(recent)
        previous_avg = statistics.mean(previous)

        if recent_avg > previous_avg * 1.05:
            return "improving"
        elif recent_avg < previous_avg * 0.95:
            return "degrading"
        else:
            return "stable"

class ConfigurationOptimizer:
    """Intelligently optimizes miner configuration"""

    SCRATCHPAD_MODES = [1, 2, 3]
    THREAD_COUNTS = [6, 7, 8]
    PRIORITY_LEVELS = [3, 4, 5]

    def __init__(self, config_path: str):
        self.config_path = config_path
        self.current_config = self.load_config()
        self.tested_configs = set()

    def load_config(self) -> Dict:
        """Load current miner configuration"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Error loading config: {e}")
            return {}

    def save_config(self, config: Dict) -> bool:
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=4)
            return True
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False

    def generate_variant(self, base_config: Dict) -> Dict:
        """Generate a configuration variant for testing"""
        import random

        variant = json.loads(json.dumps(base_config))  # Deep copy

        # Randomly modify one parameter
        mutation = random.choice([
            'scratchpad',
            'threads',
            'priority',
            'yield'
        ])

        if mutation == 'scratchpad':
            variant['randomx']['scratchpad_prefetch_mode'] = random.choice(self.SCRATCHPAD_MODES)
        elif mutation == 'threads':
            new_threads = random.choice(self.THREAD_COUNTS)
            variant['cpu']['threads'] = new_threads
            variant['randomx']['init'] = new_threads
            variant['randomx']['init-avx2'] = new_threads
        elif mutation == 'priority':
            variant['cpu']['priority'] = random.choice(self.PRIORITY_LEVELS)
        elif mutation == 'yield':
            variant['cpu']['yield'] = not variant['cpu']['yield']

        return variant

    def apply_config(self, config: Dict) -> bool:
        """Apply a configuration (requires miner restart)"""
        if self.save_config(config):
            self.current_config = config
            return True
        return False

class MinerAPI:
    """Interface to XMRig API"""

    def __init__(self, api_url: str, auth_token: str):
        self.api_url = api_url
        self.headers = {"Authorization": f"Bearer {auth_token}"}

    def get_stats(self) -> Optional[Dict]:
        """Fetch current mining statistics"""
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

    def get_hashrate(self) -> float:
        """Get current hashrate"""
        stats = self.get_stats()
        if stats:
            hashrate = stats.get('hashrate', {}).get('total', [0, 0, 0])
            return hashrate[1] if len(hashrate) > 1 else 0  # 1-minute average
        return 0

    def pause_mining(self) -> bool:
        """Pause mining"""
        try:
            response = requests.post(
                f"{self.api_url}/1/pause",
                headers=self.headers,
                timeout=5
            )
            return response.status_code == 200
        except:
            return False

    def resume_mining(self) -> bool:
        """Resume mining"""
        try:
            response = requests.post(
                f"{self.api_url}/1/resume",
                headers=self.headers,
                timeout=5
            )
            return response.status_code == 200
        except:
            return False

class AutonomousOptimizer:
    """Main autonomous optimization engine"""

    def __init__(self):
        self.api = MinerAPI(XMRIG_API_URL, AUTH_TOKEN)
        self.config_optimizer = ConfigurationOptimizer('/home/xmrig/config.json')
        self.tracker = PerformanceTracker()
        self.running = True

        print("🤖 AUTONOMOUS OPTIMIZER INITIALIZED")
        print(f"📊 Monitoring: {XMRIG_API_URL}")
        print(f"⚙️  Optimization interval: {OPTIMIZATION_INTERVAL}s")
        print(f"🧪 Benchmark duration: {BENCHMARK_DURATION}s")
        print("=" * 60)

    def benchmark_current_config(self, duration: int = 60) -> float:
        """Benchmark current configuration"""
        print(f"📊 Benchmarking for {duration} seconds...")

        samples = []
        start_time = time.time()

        while time.time() - start_time < duration:
            hashrate = self.api.get_hashrate()
            if hashrate > 0:
                samples.append(hashrate)
                print(f"  📈 Sample: {hashrate:.2f} H/s")
            time.sleep(15)  # Sample every 15s

        if samples:
            avg = statistics.mean(samples)
            stddev = statistics.stdev(samples) if len(samples) > 1 else 0
            print(f"✅ Average: {avg:.2f} H/s (±{stddev:.2f})")
            return avg

        return 0

    def optimize_cycle(self):
        """Run one optimization cycle"""
        self.tracker.current_generation += 1

        print(f"\n{'='*60}")
        print(f"🔄 OPTIMIZATION CYCLE #{self.tracker.current_generation}")
        print(f"{'='*60}")

        # Benchmark current configuration
        current_hashrate = self.benchmark_current_config(BENCHMARK_DURATION)
        current_config = self.config_optimizer.current_config

        self.tracker.add_sample(current_hashrate, current_config)

        # Check trend
        trend = self.tracker.get_trend()
        print(f"📊 Trend: {trend.upper()}")
        print(f"🏆 Best ever: {self.tracker.best_hashrate:.2f} H/s")
        print(f"📈 Current: {current_hashrate:.2f} H/s")

        # Decide whether to try a new configuration
        if trend == "degrading" or (trend == "stable" and self.tracker.current_generation % 3 == 0):
            print("🧪 Trying new configuration variant...")

            # Generate and test a variant
            variant = self.config_optimizer.generate_variant(
                self.tracker.best_config or current_config
            )

            print("⚙️  Applying variant configuration...")
            # Note: In production, this would restart the miner
            # For now, we'll just save it for manual restart
            self.config_optimizer.save_config(variant)
            print("💾 Configuration saved - restart required for changes")

        elif trend == "improving":
            print("✅ Performance improving - keeping current config")

        # Save performance data
        self.save_performance_history()

    def save_performance_history(self):
        """Save performance history to file"""
        try:
            history_file = '/home/xmrig/optimization_history.json'
            with open(history_file, 'w') as f:
                json.dump({
                    'history': self.tracker.history[-100:],  # Last 100 samples
                    'best_config': self.tracker.best_config,
                    'best_hashrate': self.tracker.best_hashrate,
                    'current_generation': self.tracker.current_generation
                }, f, indent=2)
        except Exception as e:
            print(f"⚠️ Failed to save history: {e}")

    def monitor_loop(self):
        """Continuous monitoring loop"""
        print("\n🚀 Starting autonomous optimization loop...\n")

        while self.running:
            try:
                # Quick status check
                hashrate = self.api.get_hashrate()
                if hashrate > 0:
                    print(f"⚡ Current: {hashrate:.2f} H/s | Best: {self.tracker.best_hashrate:.2f} H/s | Cycle #{self.tracker.current_generation}")

                # Wait for optimization interval
                time.sleep(OPTIMIZATION_INTERVAL)

                # Run optimization cycle
                self.optimize_cycle()

            except KeyboardInterrupt:
                print("\n⚠️ Stopping optimizer...")
                self.running = False
            except Exception as e:
                print(f"❌ Error in optimization loop: {e}")
                time.sleep(60)

    def run(self):
        """Start the autonomous optimizer"""
        print("\n" + "="*60)
        print("🤖 AUTONOMOUS MINING OPTIMIZER v1.0")
        print("="*60)

        # Initial benchmark
        print("\n🔍 Running initial benchmark...")
        initial_hashrate = self.benchmark_current_config(60)
        self.tracker.add_sample(initial_hashrate, self.config_optimizer.current_config)

        print(f"\n✅ Baseline: {initial_hashrate:.2f} H/s")
        print("\n🎯 Beginning autonomous optimization...\n")

        # Start monitoring loop
        self.monitor_loop()

        # Cleanup
        print("\n📊 Final Results:")
        print(f"  Best hashrate: {self.tracker.best_hashrate:.2f} H/s")
        print(f"  Optimization cycles: {self.tracker.current_generation}")
        print(f"  Improvement: {((self.tracker.best_hashrate / initial_hashrate - 1) * 100):.1f}%")

def main():
    """Main entry point"""
    optimizer = AutonomousOptimizer()
    optimizer.run()

if __name__ == '__main__':
    main()
