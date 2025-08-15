#!/usr/bin/env python3
"""
Golf Tool Runner - 確実な起動スクリプト
"""

import subprocess
import sys
import os
import time

def main():
    print("🏌️ Golf Trajectory Tool Launcher")
    print("=" * 40)
    
    # 環境チェック
    print("1. Checking environment...")
    print(f"   Current directory: {os.getcwd()}")
    print(f"   Python version: {sys.version.split()[0]}")
    print(f"   DISPLAY: {os.environ.get('DISPLAY', 'Not set')}")
    
    # ファイル存在確認
    golf_file = "golf_gui_working.py"
    if not os.path.exists(golf_file):
        print(f"❌ Error: {golf_file} not found!")
        return 1
    
    print(f"   Golf tool file: ✓ Found")
    
    # 起動
    print("\n2. Starting Golf Tool GUI...")
    print("   (GUI window should appear in Windows)")
    print("   Press Ctrl+C to stop\n")
    
    try:
        # プロセス開始
        process = subprocess.Popen([
            sys.executable, golf_file
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, 
           text=True, bufsize=1, universal_newlines=True)
        
        print(f"✓ Process started (PID: {process.pid})")
        print("=" * 40)
        
        # リアルタイム出力
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(f"Golf Tool: {output.strip()}")
        
        # プロセス終了
        return_code = process.poll()
        print("=" * 40)
        
        if return_code == 0:
            print("✓ Golf Tool completed successfully")
        else:
            print(f"⚠️ Golf Tool exited with code: {return_code}")
        
        return return_code
        
    except KeyboardInterrupt:
        print("\n⏹️ Stopping Golf Tool...")
        try:
            process.terminate()
            process.wait(timeout=5)
        except:
            process.kill()
        print("✓ Golf Tool stopped")
        return 0
        
    except Exception as e:
        print(f"❌ Error starting Golf Tool: {e}")
        return 1

if __name__ == "__main__":
    exit(main())