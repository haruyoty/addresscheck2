#!/usr/bin/env python3
"""
Golf Trajectory Tool - Command Line Version
コマンドライン版ゴルフ弾道ツール（確実に動作）
"""

import matplotlib
matplotlib.use('Agg')  # GUIなしバックエンド
import matplotlib.pyplot as plt
import numpy as np
import os
import sys

def create_golf_shot(start_x, start_y, target_x, target_y, filename=None):
    """ゴルフショットを作成"""
    print(f"Creating golf shot: ({start_x}, {start_y}) → ({target_x}, {target_y})")
    
    # 実際の着地点（画面外）
    dx = target_x - start_x
    dy = target_y - start_y
    extension = 2.5
    end_x = start_x + dx * extension
    end_y = max(0, start_y + dy * extension)
    
    print(f"Ball will land at: ({end_x:.1f}, {end_y:.1f}) - beyond visible area")
    
    # 図の作成
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.set_aspect('equal')
    ax.set_facecolor('#87CEEB')  # スカイブルー
    ax.grid(True, alpha=0.3)
    ax.set_title(f'Golf Shot: Start({start_x}, {start_y}) → Target({target_x}, {target_y})', fontsize=16)
    ax.set_xlabel('Distance', fontsize=12)
    ax.set_ylabel('Height', fontsize=12)
    
    # 弾道計算（ベジェ曲線）
    t = np.linspace(0, 1, 100)
    distance = np.sqrt(dx*dx + dy*dy) * extension
    peak_height = max(start_y, target_y) + distance * 0.4
    
    # 制御点
    p0 = np.array([start_x, start_y])
    p1 = np.array([start_x + dx*0.3, peak_height*0.7])
    p2 = np.array([end_x - dx*0.25, peak_height])
    p3 = np.array([end_x, end_y])
    
    # ベジェ曲線計算
    x_traj = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
    y_traj = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
    
    # 画面内の部分のみ表示
    visible_mask = (x_traj >= 0) & (x_traj <= 12) & (y_traj >= 0) & (y_traj <= 6)
    x_vis = x_traj[visible_mask]
    y_vis = y_traj[visible_mask]
    
    # 弾道線描画（太→細のグラデーション）
    if len(x_vis) > 1:
        for i in range(len(x_vis)-1):
            progress = i / (len(x_vis)-1)
            width = 8 * (1 - progress) + 1.5 * progress
            ax.plot([x_vis[i], x_vis[i+1]], [y_vis[i], y_vis[i+1]], 
                   'g-', linewidth=width, alpha=0.9)
    
    # 影（直線）
    shadow_end_x = min(end_x, 12)
    shadow_end_y = start_y + (end_y - start_y) * (shadow_end_x - start_x) / (end_x - start_x)
    if shadow_end_y <= 6:
        ax.plot([start_x, shadow_end_x], [start_y, shadow_end_y], 
               'k-', linewidth=3, alpha=0.7, label='Ground Shadow')
    
    # マーカー
    ax.plot(start_x, start_y, 'ro', markersize=15, label='Tee Position')
    ax.plot(target_x, target_y, 'bo', markersize=12, label='Target Direction')
    
    # 情報テキスト
    ax.text(0.02, 0.98, f'Ball trajectory extends beyond view\nActual landing: ({end_x:.1f}, {end_y:.1f})', 
           transform=ax.transAxes, fontsize=11, verticalalignment='top',
           bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))
    
    ax.legend(fontsize=11)
    
    # ファイル名の生成
    if filename is None:
        filename = f'golf_shot_{start_x:.1f}_{start_y:.1f}_to_{target_x:.1f}_{target_y:.1f}.png'.replace('.', '_')
    
    # 保存
    plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close()
    
    if os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"✓ Saved: {filename} ({file_size:,} bytes)")
        return filename
    else:
        print(f"✗ Failed to save: {filename}")
        return None

def main():
    print("=" * 60)
    print("    Golf Trajectory Tool - Command Line Version")
    print("    WSL/Windows Compatible")
    print("=" * 60)
    
    created_files = []
    
    try:
        # プリセットショットを作成
        shots = [
            {"start": (1, 0.5), "target": (8, 3), "name": "standard_shot"},
            {"start": (2, 1), "target": (10, 4), "name": "high_trajectory"},
            {"start": (1.5, 0.3), "target": (9, 2), "name": "low_shot"},
            {"start": (0.5, 0.2), "target": (7, 4.5), "name": "steep_shot"},
            {"start": (3, 1.5), "target": (11, 2.5), "name": "long_drive"}
        ]
        
        print("Creating golf shots...")
        
        for i, shot in enumerate(shots, 1):
            print(f"\n--- Shot {i}: {shot['name']} ---")
            filename = create_golf_shot(
                shot['start'][0], shot['start'][1],
                shot['target'][0], shot['target'][1],
                f'golf_{i:02d}_{shot["name"]}.png'
            )
            if filename:
                created_files.append(filename)
        
        # 結果表示
        print("\n" + "=" * 60)
        print("SUCCESS! Golf trajectory images created:")
        for i, filename in enumerate(created_files, 1):
            print(f"{i:2d}. {filename}")
        
        print(f"\nTotal files: {len(created_files)}")
        print("All balls land beyond the 12x6 visible area!")
        print("View the .png files to see the trajectories.")
        print("=" * 60)
        
        return 0
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())