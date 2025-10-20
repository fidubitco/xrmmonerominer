#!/usr/bin/env python3
"""
MASTER OPTIMIZER CONTROL
Autonomous mode selector and manager
"""

import os
import sys

def print_banner():
    """Print banner"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     🤖 AUTONOMOUS MINING OPTIMIZER SUITE v1.0               ║
║                                                              ║
║     Real-time, Bruteforce, and Adaptive Optimization        ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)

def main():
    """Main control"""
    print_banner()

    mode = os.getenv('OPTIMIZER_MODE', 'live')

    print(f"\n🎯 Mode: {mode.upper()}\n")

    if mode == 'live':
        print("⚡ Starting LIVE optimizer (real-time monitoring)")
        print("   - No restarts required")
        print("   - Real-time dashboard")
        print("   - Performance analysis\n")
        from live_optimizer import main as live_main
        live_main()

    elif mode == 'autonomous':
        print("🤖 Starting AUTONOMOUS optimizer")
        print("   - Continuous testing")
        print("   - Adaptive learning")
        print("   - Auto-tuning\n")
        from autonomous_optimizer import main as auto_main
        auto_main()

    elif mode == 'bruteforce':
        print("🔥 Starting BRUTEFORCE optimizer")
        print("   - Tests all combinations")
        print("   - Finds absolute maximum")
        print("   - Smart pruning\n")
        from bruteforce_optimizer import main as brute_main
        brute_main()

    else:
        print(f"❌ Unknown mode: {mode}")
        print("   Valid modes: live, autonomous, bruteforce")
        sys.exit(1)

if __name__ == '__main__':
    main()
