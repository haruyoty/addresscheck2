#!/usr/bin/env python3
"""
Working Golf Trajectory Tool - WSL Compatible
確実に動作するゴルフ弾道ツール
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def create_golf_shot(start_x=1, start_y=0.5, target_x=8, target_y=3):
    """ゴルフショットを作成"""
    
    print(f"Creating shot: ({start_x}, {start_y}) → ({target_x}, {target_y})")
    
    # 実際の着地点（画面外）
    dx = target_x - start_x
    dy = target_y - start_y
    extension = 2.0
    end_x = start_x + dx * extension
    end_y = start_y + dy * extension
    
    print(f"Ball will land at: ({end_x:.1f}, {end_y:.1f}) - beyond visible area")
    
    # 図を作成
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.set_facecolor('#87CEEB')
    ax.grid(True, alpha=0.3)
    ax.set_title(f'Golf Shot: Start({start_x}, {start_y}) → Target({target_x}, {target_y})', fontsize=14)
    
    # ベジェ曲線で弾道作成
    t = np.linspace(0, 1, 100)
    
    # 制御点
    peak_height = max(start_y, target_y) + abs(dx) * 0.4
    p0 = [start_x, start_y]
    p1 = [start_x + dx*0.3, peak_height*0.7]
    p2 = [end_x - dx*0.3, peak_height]
    p3 = [end_x, end_y]
    
    # ベジェ曲線計算
    trajectory_x = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
    trajectory_y = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
    
    # 画面内の部分のみ描画
    visible_mask = (trajectory_x >= 0) & (trajectory_x <= 12) & (trajectory_y >= 0) & (trajectory_y <= 6)
    vis_x = trajectory_x[visible_mask]
    vis_y = trajectory_y[visible_mask]
    
    # 弾道線（太→細）
    if len(vis_x) > 1:
        segments = []
        widths = []
        for i in range(len(vis_x)-1):
            progress = i / (len(vis_x)-1)
            width = 6 * (1 - progress) + 1 * progress
            ax.plot([vis_x[i], vis_x[i+1]], [vis_y[i], vis_y[i+1]], 
                   'g-', linewidth=width, alpha=0.8)
    
    # 影（直線）
    shadow_x = np.linspace(start_x, min(end_x, 12), 50)
    shadow_y = start_y + (end_y - start_y) * (shadow_x - start_x) / (end_x - start_x)
    shadow_mask = (shadow_y >= 0) & (shadow_y <= 6)
    ax.plot(shadow_x[shadow_mask], shadow_y[shadow_mask], 'k-', linewidth=2, alpha=0.6)
    
    # マーカー
    ax.plot(start_x, start_y, 'ro', markersize=12, label='Tee')
    ax.plot(target_x, target_y, 'bo', markersize=10, label='Target Direction')
    
    ax.legend()
    
    # 保存
    filename = f'golf_shot_{start_x}_{start_y}_to_{target_x}_{target_y}.png'.replace('.', '_')
    plt.savefig(filename, dpi=120, bbox_inches='tight')
    plt.close()
    
    return filename

def main():
    print("=" * 60)
    print("         Working Golf Trajectory Tool")
    print("=" * 60)
    
    # デフォルトショット
    print("Creating default shot...")
    filename1 = create_golf_shot()
    print(f"✓ Created: {filename1}")
    
    # 別のショット
    print("\nCreating high shot...")
    filename2 = create_golf_shot(2, 1, 9, 4)
    print(f"✓ Created: {filename2}")
    
    # 低いショット
    print("\nCreating low shot...")  
    filename3 = create_golf_shot(1.5, 0.3, 10, 1.5)
    print(f"✓ Created: {filename3}")
    
    print("\n" + "=" * 60)
    print("SUCCESS! Three golf shots created:")
    print(f"1. {filename1}")
    print(f"2. {filename2}")  
    print(f"3. {filename3}")
    print("View area: 0-12 (width) × 0-6 (height)")
    print("Ball trajectories extend beyond visible area!")
    print("=" * 60)

if __name__ == "__main__":
    main()