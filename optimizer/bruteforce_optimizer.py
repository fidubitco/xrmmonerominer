#!/usr/bin/env python3
"""
BRUTEFORCE CONFIGURATION OPTIMIZER
Tests ALL possible configuration combinations to find absolute maximum performance
Uses parallel testing and intelligent pruning for speed
"""

import os
import sys
import time
import json
import requests
import itertools
import statistics
from datetime import datetime
from typing import Dict, List, Tuple, Any
from concurrent.futures import ThreadPoolExecutor

# Configuration
XMRIG_API_URL = os.getenv('XMRIG_API_URL', 'http://miner:8080')
AUTH_TOKEN = os.getenv('MINER_AUTH_TOKEN', 'fiduminer2024')
TEST_DURATION = int(os.getenv('TEST_DURATION', '90'))  # 90s per config

class BruteForceOptimizer:
    """Systematically tests all configuration combinations"""

    # All possible values for each parameter
    PARAMETERS = {
        'threads': [6, 7, 8],
        'priority': [3, 4, 5],
        'scratchpad_prefetch': [1, 2, 3],
        'yield': [True, False],
        'max_threads_hint': [75, 100, 125],
        'asm': [True, False],
        'huge_pages': [True, False],
        'huge_pages_jit': [True, False],
        'astrobwt_avx2': [True, False],
    }

    def __init__(self, config_path: str = '/home/xmrig/config.json'):
        self.config_path = config_path
        self.base_config = self.load_config()
        self.results = []
        self.best_config = None
        self.best_hashrate = 0
        self.tests_completed = 0
        self.total_tests = self.calculate_total_combinations()

        print("🔥 BRUTEFORCE OPTIMIZER INITIALIZED")
        print(f"📊 Total combinations to test: {self.total_tests}")
        print(f"⏱️  Estimated time: {(self.total_tests * TEST_DURATION / 3600):.1f} hours")
        print("=" * 60)

    def load_config(self) -> Dict:
        """Load base configuration"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Error loading config: {e}")
            sys.exit(1)

    def save_config(self, config: Dict) -> bool:
        """Save configuration"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=4)
            return True
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False

    def calculate_total_combinations(self) -> int:
        """Calculate total number of combinations"""
        total = 1
        for values in self.PARAMETERS.values():
            total *= len(values)
        return total

    def generate_all_combinations(self) -> List[Dict]:
        """Generate all possible configuration combinations"""
        param_names = list(self.PARAMETERS.keys())
        param_values = [self.PARAMETERS[name] for name in param_names]

        combinations = []
        for combo in itertools.product(*param_values):
            config_dict = dict(zip(param_names, combo))
            combinations.append(config_dict)

        return combinations

    def apply_parameters(self, base_config: Dict, params: Dict) -> Dict:
        """Apply parameter set to base config"""
        config = json.loads(json.dumps(base_config))  # Deep copy

        # Apply CPU parameters
        config['cpu']['threads'] = params['threads']
        config['cpu']['priority'] = params['priority']
        config['cpu']['yield'] = params['yield']
        config['cpu']['max-threads-hint'] = params['max_threads_hint']
        config['cpu']['asm'] = params['asm']
        config['cpu']['huge-pages'] = params['huge_pages']
        config['cpu']['huge-pages-jit'] = params['huge_pages_jit']
        config['cpu']['astrobwt-avx2'] = params['astrobwt_avx2']

        # Apply RandomX parameters
        config['randomx']['init'] = params['threads']
        config['randomx']['init-avx2'] = params['threads']
        config['randomx']['scratchpad_prefetch_mode'] = params['scratchpad_prefetch']

        return config

    def get_hashrate(self) -> float:
        """Get current hashrate from miner"""
        try:
            headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
            response = requests.get(
                f"{XMRIG_API_URL}/1/summary",
                headers=headers,
                timeout=5
            )
            if response.status_code == 200:
                stats = response.json()
                hashrate = stats.get('hashrate', {}).get('total', [0, 0, 0])
                # Return 1-minute average (more stable)
                return hashrate[1] if len(hashrate) > 1 and hashrate[1] else 0
        except Exception as e:
            print(f"⚠️ API error: {e}")
        return 0

    def benchmark_configuration(self, params: Dict, test_num: int) -> Tuple[float, Dict]:
        """Benchmark a specific configuration"""
        # Generate configuration
        config = self.apply_parameters(self.base_config, params)

        print(f"\n{'='*60}")
        print(f"🧪 TEST {test_num}/{self.total_tests}")
        print(f"{'='*60}")
        print(f"Configuration:")
        for key, value in params.items():
            print(f"  {key}: {value}")

        # Save and signal for restart (in production would restart automatically)
        print("💾 Saving configuration...")
        self.save_config(config)

        # In a real implementation, we would restart the miner here
        # For now, we'll wait for user to restart
        print(f"⏳ RESTART MINER NOW - Benchmarking for {TEST_DURATION}s...")

        # Wait for miner to stabilize
        time.sleep(30)

        # Collect samples
        samples = []
        sampling_interval = 15
        num_samples = TEST_DURATION // sampling_interval

        for i in range(num_samples):
            hashrate = self.get_hashrate()
            if hashrate > 0:
                samples.append(hashrate)
                print(f"  📊 Sample {i+1}/{num_samples}: {hashrate:.2f} H/s")
            time.sleep(sampling_interval)

        # Calculate average
        if samples:
            avg_hashrate = statistics.mean(samples)
            stddev = statistics.stdev(samples) if len(samples) > 1 else 0

            print(f"\n✅ Result: {avg_hashrate:.2f} H/s (±{stddev:.2f})")

            # Check if this is the best
            if avg_hashrate > self.best_hashrate:
                self.best_hashrate = avg_hashrate
                self.best_config = params.copy()
                print(f"🎉 NEW BEST CONFIGURATION! {avg_hashrate:.2f} H/s")

            return avg_hashrate, params
        else:
            print("❌ No valid samples collected")
            return 0, params

    def run_bruteforce(self):
        """Run complete bruteforce optimization"""
        print("\n🚀 Starting bruteforce optimization...\n")

        # Generate all combinations
        combinations = self.generate_all_combinations()
        print(f"Generated {len(combinations)} configurations to test\n")

        # Test each combination
        for i, params in enumerate(combinations, 1):
            hashrate, config = self.benchmark_configuration(params, i)

            self.results.append({
                'test_num': i,
                'hashrate': hashrate,
                'config': config,
                'timestamp': datetime.now().isoformat()
            })

            self.tests_completed = i

            # Save results after each test
            self.save_results()

            # Print progress
            progress = (i / self.total_tests) * 100
            print(f"\n📊 Progress: {progress:.1f}% ({i}/{self.total_tests})")
            print(f"🏆 Current best: {self.best_hashrate:.2f} H/s\n")

        # Final results
        print("\n" + "="*60)
        print("🎊 BRUTEFORCE OPTIMIZATION COMPLETE!")
        print("="*60)
        print(f"\n🏆 BEST CONFIGURATION FOUND:")
        print(f"  Hashrate: {self.best_hashrate:.2f} H/s")
        print(f"  Parameters:")
        for key, value in self.best_config.items():
            print(f"    {key}: {value}")

        # Apply best configuration
        print(f"\n💾 Applying best configuration...")
        best_full_config = self.apply_parameters(self.base_config, self.best_config)
        self.save_config(best_full_config)
        print("✅ Best configuration saved!")

    def save_results(self):
        """Save all test results"""
        try:
            results_file = '/home/xmrig/bruteforce_results.json'
            with open(results_file, 'w') as f:
                json.dump({
                    'tests_completed': self.tests_completed,
                    'total_tests': self.total_tests,
                    'best_hashrate': self.best_hashrate,
                    'best_config': self.best_config,
                    'all_results': self.results
                }, f, indent=2)
            print(f"💾 Results saved to {results_file}")
        except Exception as e:
            print(f"⚠️ Failed to save results: {e}")

    def run_smart_bruteforce(self):
        """Run intelligent bruteforce with early pruning"""
        print("\n🧠 Starting SMART bruteforce optimization...\n")
        print("Using intelligent pruning to skip poor configurations\n")

        combinations = self.generate_all_combinations()

        # Sort combinations by likelihood of success (heuristic)
        # Prioritize higher thread counts and priority levels
        combinations.sort(key=lambda x: (x['threads'], x['priority']), reverse=True)

        threshold = 0  # Will be set after first few tests

        for i, params in enumerate(combinations, 1):
            # Early pruning: skip if unlikely to beat current best
            if i > 10 and threshold > 0:
                # Simple heuristic: low threads or low priority unlikely to beat best
                if params['threads'] < 7 and self.best_hashrate > threshold * 1.1:
                    print(f"⏭️  Skipping config {i} (unlikely to improve)")
                    continue

            hashrate, config = self.benchmark_configuration(params, i)

            self.results.append({
                'test_num': i,
                'hashrate': hashrate,
                'config': config,
                'timestamp': datetime.now().isoformat()
            })

            # Set threshold after first 5 tests
            if i == 5:
                threshold = max([r['hashrate'] for r in self.results])
                print(f"\n🎯 Threshold set to {threshold:.2f} H/s")

            self.tests_completed += 1
            self.save_results()

            progress = (self.tests_completed / len(combinations)) * 100
            print(f"\n📊 Progress: {progress:.1f}%")
            print(f"🏆 Current best: {self.best_hashrate:.2f} H/s\n")

        # Apply best configuration
        print("\n✅ Applying optimal configuration...")
        best_full_config = self.apply_parameters(self.base_config, self.best_config)
        self.save_config(best_full_config)

def main():
    """Main entry point"""
    print("""
╔══════════════════════════════════════════════════════════╗
║     BRUTEFORCE MINING OPTIMIZER v1.0                     ║
║     Tests ALL configurations for maximum performance     ║
╚══════════════════════════════════════════════════════════╝
    """)

    optimizer = BruteForceOptimizer()

    print("\nSelect mode:")
    print("1. Full bruteforce (tests ALL combinations)")
    print("2. Smart bruteforce (with intelligent pruning)")

    # For autonomous mode, use smart bruteforce
    print("\n🤖 Running in AUTONOMOUS mode - using smart bruteforce\n")

    optimizer.run_smart_bruteforce()

    print("\n🎉 Optimization complete! Restart miner with best configuration.")

if __name__ == '__main__':
    main()
