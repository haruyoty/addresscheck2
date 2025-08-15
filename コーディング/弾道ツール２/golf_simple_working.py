#!/usr/bin/env python3
"""
Golf Tool - 確実に動作するシンプル版
"""

print("🏌️ Golf Trajectory Tool - Simple Working Version")
print("=" * 50)

# ステップ1: 基本ライブラリテスト
print("Step 1: Testing libraries...")
try:
    import sys
    import os
    print("✓ Basic libraries OK")
except:
    print("✗ Basic libraries failed")
    exit(1)

# ステップ2: matplotlib テスト
print("Step 2: Testing matplotlib...")
try:
    import matplotlib
    matplotlib.use('Agg')  # 確実なバックエンド
    import matplotlib.pyplot as plt
    import numpy as np
    print("✓ Matplotlib OK")
except Exception as e:
    print(f"✗ Matplotlib failed: {e}")
    exit(1)

# ステップ3: ゴルフツール作成
print("Step 3: Creating golf trajectories...")

def create_simple_golf_shot(shot_name, start_x, start_y, target_x, target_y):
    """シンプルなゴルフショット作成"""
    print(f"Creating {shot_name}...")
    
    # 実際の着地点
    dx = target_x - start_x
    dy = target_y - start_y
    end_x = start_x + dx * 2.5
    end_y = max(0, start_y + dy * 2.5)
    
    # 図の作成
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.set_facecolor('#87CEEB')  # スカイブルー
    ax.grid(True, alpha=0.3)
    ax.set_title(f'{shot_name} Golf Shot - Ball flies beyond view!', fontsize=16)
    ax.set_xlabel('Distance (view area: 0-12)', fontsize=12)
    ax.set_ylabel('Height (view area: 0-6)', fontsize=12)
    
    # 軌道計算（シンプルな放物線）
    x = np.linspace(start_x, min(end_x, 12), 60)
    progress = (x - start_x) / (end_x - start_x)
    
    # 弾道の高さ
    distance = np.sqrt(dx*dx + dy*dy) * 2.5
    peak_height = max(start_y, target_y) + distance * 0.4
    y = start_y + (end_y - start_y) * progress + peak_height * 4 * progress * (1 - progress)
    
    # 画面内のみ
    visible_mask = (y >= 0) & (y <= 6)
    x_vis = x[visible_mask]
    y_vis = y[visible_mask]
    
    # 描画
    if len(x_vis) > 1:
        # 弾道線（太→細）
        colors = {'Standard': 'green', 'High': 'blue', 'Low': 'red'}
        color = colors.get(shot_name, 'green')
        
        # グラデーション描画
        for i in range(len(x_vis)-1):
            prog = i / (len(x_vis)-1)
            width = 8 * (1 - prog) + 2 * prog
            ax.plot([x_vis[i], x_vis[i+1]], [y_vis[i], y_vis[i+1]], 
                   color=color, linewidth=width, alpha=0.9)
    
    # 影（直線）
    shadow_end = min(end_x, 12)
    shadow_y = start_y + (end_y - start_y) * (shadow_end - start_x) / (end_x - start_x)
    if shadow_y <= 6:
        ax.plot([start_x, shadow_end], [start_y, shadow_y], 
               'k-', linewidth=3, alpha=0.7, label='Ground Shadow')
    
    # マーカー
    ax.plot(start_x, start_y, 'ro', markersize=15, label='Tee Position')
    ax.plot(target_x, target_y, 'bo', markersize=12, label='Target Direction')
    
    # 情報テキスト
    ax.text(0.02, 0.98, f'Actual landing point:\n({end_x:.1f}, {end_y:.1f})\n→ Beyond visible area!', 
           transform=ax.transAxes, fontsize=12, verticalalignment='top',
           bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.8))
    
    ax.legend(fontsize=11, loc='upper right')
    
    # 保存
    filename = f'golf_{shot_name.lower()}_shot.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"  ✓ {filename} saved ({size:,} bytes)")
        print(f"  → Ball lands at ({end_x:.1f}, {end_y:.1f}) - beyond view!")
        return filename
    else:
        print(f"  ✗ Failed to save {filename}")
        return None

# メイン処理
def main():
    created_files = []
    
    # 3種類のショットを作成
    shots = [
        ("Standard", 1, 0.5, 8, 3),
        ("High", 2, 1, 10, 4),
        ("Low", 1.5, 0.3, 9, 2)
    ]
    
    print("\n" + "-" * 50)
    for name, sx, sy, tx, ty in shots:
        filename = create_simple_golf_shot(name, sx, sy, tx, ty)
        if filename:
            created_files.append(filename)
        print()
    
    # 結果表示
    print("=" * 50)
    print("GOLF TOOL COMPLETED SUCCESSFULLY! 🎉")
    print(f"Created {len(created_files)} trajectory images:")
    
    for i, filename in enumerate(created_files, 1):
        print(f"  {i}. {filename}")
    
    print("\n📋 Summary:")
    print("- All balls fly 2.5x beyond target direction")
    print("- View area: 12 (width) × 6 (height)")
    print("- Ball trajectories extend beyond visible area")
    print("- Images show trajectory + landing info")
    
    print("\n🎯 How to use:")
    print("1. Open the .png files to see trajectories")
    print("2. Ball starts at red circle (tee)")
    print("3. Aimed toward blue circle (target)")
    print("4. Actually lands at coordinates shown in yellow box")
    
    print("=" * 50)
    return len(created_files)

if __name__ == "__main__":
    try:
        files_created = main()
        if files_created > 0:
            print(f"SUCCESS: {files_created} golf trajectory files created!")
            sys.exit(0)
        else:
            print("FAILED: No files were created!")
            sys.exit(1)
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)