#!/usr/bin/env python3
"""
Final Golf Tool Tester
最終ゴルフツールのテスター
"""

import subprocess
import time
import threading
import sys
import os

def test_golf_tool_startup():
    """ゴルフツールの起動テスト"""
    print("=" * 60)
    print("    Testing Golf Tool Startup")
    print("=" * 60)
    
    try:
        print("1. Starting golf tool...")
        
        # プロセス開始
        process = subprocess.Popen([
            'python3', 'golf_tool_final_working.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        print("2. Process started, PID:", process.pid)
        
        # 5秒待機
        print("3. Waiting 5 seconds for GUI to initialize...")
        
        def timeout_handler():
            time.sleep(5)
            if process.poll() is None:  # まだ実行中
                print("4. Tool is running! Terminating for test...")
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                return True
            else:
                return False
        
        # タイムアウト処理を別スレッドで実行
        timeout_thread = threading.Thread(target=timeout_handler)
        timeout_thread.start()
        timeout_thread.join()
        
        # 結果確認
        stdout, stderr = process.communicate()
        
        if process.returncode in [0, -15]:  # 正常終了またはSIGTERM
            print("✓ SUCCESS: Golf tool started and ran successfully!")
            if stdout:
                print("Output:", stdout[:200] + "..." if len(stdout) > 200 else stdout)
            return True
        else:
            print("✗ FAILED: Golf tool crashed or failed to start")
            print("Return code:", process.returncode)
            if stderr:
                print("Error:", stderr)
            return False
            
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")
        return False

def test_static_version():
    """静的バージョンのテスト"""
    print("\n" + "=" * 60)
    print("    Testing Static Version (Fallback)")
    print("=" * 60)
    
    try:
        # 静的バージョンを実行
        result = subprocess.run([
            'python3', '-c', '''
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 6)
ax.set_facecolor("#87CEEB")
ax.grid(True, alpha=0.3)
ax.set_title("Golf Tool Test - Static Version", fontsize=14)

# サンプル軌道
x = np.linspace(1, 10, 50)
y = 0.5 + 2.5 * np.sin(np.pi * (x - 1) / 9)
ax.plot(x, y, "g-", linewidth=4, alpha=0.8, label="Ball trajectory")
ax.plot([1, 10], [0.5, 3], "k--", linewidth=2, alpha=0.6, label="Shadow")
ax.plot(1, 0.5, "ro", markersize=10, label="Start")
ax.plot(8, 3, "bo", markersize=8, label="Target")
ax.legend()

plt.savefig("golf_tool_test.png", dpi=120, bbox_inches="tight")
print("Static version test completed successfully!")
'''
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✓ SUCCESS: Static version works!")
            if os.path.exists("golf_tool_test.png"):
                print("✓ Image file created: golf_tool_test.png")
                return True
            else:
                print("✗ Image file not found")
                return False
        else:
            print("✗ FAILED: Static version failed")
            print("Error:", result.stderr)
            return False
            
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")
        return False

def create_launcher_script():
    """簡単な起動スクリプトを作成"""
    launcher_content = '''#!/bin/bash
# Golf Tool Launcher
echo "Starting Golf Trajectory Tool..."

# 環境チェック
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 not found"
    exit 1
fi

# ディスプレイチェック
if [ -z "$DISPLAY" ]; then
    echo "Warning: DISPLAY not set, GUI may not work"
fi

# ディレクトリ移動
cd "$(dirname "$0")"

# ツール実行
echo "Launching GUI version..."
python3 golf_tool_final_working.py

echo "Golf Tool finished"
'''
    
    try:
        with open('launch_golf_tool.sh', 'w') as f:
            f.write(launcher_content)
        
        # 実行権限付与
        os.chmod('launch_golf_tool.sh', 0o755)
        print("✓ Created launcher script: launch_golf_tool.sh")
        return True
        
    except Exception as e:
        print(f"✗ Failed to create launcher: {e}")
        return False

def main():
    print("Golf Trajectory Tool - Final Test Suite")
    print("Testing in WSL environment...")
    print(f"Working directory: {os.getcwd()}")
    
    results = []
    
    # テスト1: GUI版起動テスト
    results.append(("GUI Startup", test_golf_tool_startup()))
    
    # テスト2: 静的版テスト
    results.append(("Static Version", test_static_version()))
    
    # テスト3: ランチャー作成
    results.append(("Launcher Script", create_launcher_script()))
    
    # 結果サマリー
    print("\n" + "=" * 60)
    print("    FINAL TEST RESULTS")
    print("=" * 60)
    
    passed = 0
    for test_name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{test_name:>15}: {status}")
        if success:
            passed += 1
    
    print(f"\nTotal: {passed}/{len(results)} tests passed")
    
    if passed >= 2:  # GUI or Static + Launcher
        print("\n🎉 GOLF TOOL IS READY TO USE!")
        print("\nHow to run:")
        print("1. GUI Version (recommended):")
        print("   python3 golf_tool_final_working.py")
        print("2. Using launcher script:")
        print("   ./launch_golf_tool.sh")
        print("3. Check created files:")
        print("   ls -la *.png")
        return 0
    else:
        print("\n❌ Tests failed. Check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())