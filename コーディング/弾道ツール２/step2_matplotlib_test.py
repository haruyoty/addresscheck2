#!/usr/bin/env python3
"""
Step 2: Matplotlib GUI test with auto-close
matplotlibのGUIテスト（自動終了付き）
"""

import sys
import matplotlib
import time

# 複数のバックエンドを試す
backends = ['TkAgg', 'Qt5Agg', 'Agg']

def test_matplotlib_backend(backend_name):
    """指定されたバックエンドをテスト"""
    print(f"\n=== Testing {backend_name} backend ===")
    
    try:
        matplotlib.use(backend_name, force=True)
        import matplotlib.pyplot as plt
        import numpy as np
        
        print(f"✓ {backend_name} backend loaded")
        
        # 図を作成
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.set_facecolor('#87CEEB')
        ax.grid(True, alpha=0.3)
        ax.set_title(f'Golf Tool Test - {backend_name} Backend', fontsize=14)
        
        # サンプル軌道
        x = np.linspace(1, 9, 50)
        y = 0.5 + 2.5 * np.sin(np.pi * (x - 1) / 8)
        
        ax.plot(x, y, 'g-', linewidth=4, alpha=0.8, label='Golf trajectory')
        ax.plot([1, 9], [0.5, 2.5], 'k--', linewidth=2, alpha=0.6, label='Shadow')
        ax.plot(1, 0.5, 'ro', markersize=10, label='Start')
        ax.plot(8, 3, 'bo', markersize=8, label='Target')
        ax.legend()
        
        print(f"✓ Plot created with {backend_name}")
        
        if backend_name == 'Agg':
            # Aggバックエンドは画像として保存
            filename = f'golf_test_{backend_name.lower()}.png'
            plt.savefig(filename, dpi=100, bbox_inches='tight')
            plt.close()
            print(f"✓ Image saved: {filename}")
            return True, f"Image saved as {filename}"
            
        else:
            # GUIバックエンドの場合
            def auto_close():
                """3秒後に自動でウィンドウを閉じる"""
                time.sleep(3)
                plt.close('all')
            
            # 別スレッドで自動クローズ
            import threading
            close_timer = threading.Timer(3.0, auto_close)
            close_timer.start()
            
            print(f"✓ Showing plot (will auto-close in 3 seconds)")
            plt.show(block=True)
            
            close_timer.cancel()  # 手動で閉じられた場合はタイマーをキャンセル
            print(f"✓ {backend_name} GUI test completed")
            return True, f"GUI displayed successfully"
            
    except Exception as e:
        print(f"✗ {backend_name} failed: {e}")
        return False, str(e)

def main():
    print("=" * 60)
    print("    Golf Tool - Matplotlib Backend Test")
    print("=" * 60)
    
    results = {}
    
    for backend in backends:
        success, message = test_matplotlib_backend(backend)
        results[backend] = (success, message)
    
    # 結果サマリー
    print("\n" + "=" * 60)
    print("TEST RESULTS SUMMARY:")
    print("=" * 60)
    
    for backend, (success, message) in results.items():
        status = "✓ PASSED" if success else "✗ FAILED"
        print(f"{backend:>8}: {status} - {message}")
    
    # 推奨バックエンド
    working_backends = [b for b, (s, _) in results.items() if s]
    
    if working_backends:
        print(f"\nRecommended backends: {', '.join(working_backends)}")
        print("Your WSL environment can display golf trajectories!")
        return 0
    else:
        print("\nNo working backends found. GUI may not be available.")
        return 1

if __name__ == "__main__":
    sys.exit(main())