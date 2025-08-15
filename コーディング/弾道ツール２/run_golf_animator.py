#!/usr/bin/env python3
"""
Golf Trajectory Animator - WSL/Windows Compatible Version
実行用スクリプト
"""

import os
import sys

# 必要なライブラリの確認
required_packages = ['matplotlib', 'numpy']
missing_packages = []

for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        missing_packages.append(package)

if missing_packages:
    print(f"Missing required packages: {', '.join(missing_packages)}")
    print("Please install them with:")
    print(f"pip3 install {' '.join(missing_packages)}")
    sys.exit(1)

# メインプログラムの実行
try:
    from golf_trajectory_animator import GolfTrajectoryAnimator
    
    print("=" * 60)
    print("         Golf Trajectory Animator")
    print("         WSL/Windows Compatible")
    print("=" * 60)
    print()
    
    animator = GolfTrajectoryAnimator()
    
    # カスタム設定例（コメントアウト）
    # animator.set_curve_parameters(height=1.0, position=0.4)
    
    print("Starting Golf Trajectory Animator...")
    print("1. Click starting point (red circle)")
    print("2. Click target direction (blue circle)")
    print("3. Watch ball fly beyond the visible area")
    print("4. Repeat by clicking new starting point")
    print()
    print("Press Ctrl+C to exit")
    print("=" * 60)
    
    animator.run()
    
except ImportError as e:
    print(f"Error importing golf_trajectory_animator: {e}")
    print("Make sure golf_trajectory_animator.py is in the same directory")
    sys.exit(1)
except KeyboardInterrupt:
    print("\nGolf Trajectory Animator closed by user")
    sys.exit(0)
except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit(1)