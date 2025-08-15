#!/usr/bin/env python3
"""
Final Golf Trajectory Tool - WSL/Windows Compatible
確実に動作するゴルフ弾道ツール（最終版）
"""

# IMPORTANT: Set backend BEFORE importing pyplot
import matplotlib
matplotlib.use('Agg', force=True)

import matplotlib.pyplot as plt
import numpy as np
import os

def create_golf_trajectory(start_x, start_y, target_x, target_y, 
                          view_width=12, view_height=6, 
                          curve_height=0.8, filename=None):
    """
    ゴルフ弾道を作成・保存
    
    Args:
        start_x, start_y: 始点座標
        target_x, target_y: 目標方向の座標
        view_width, view_height: 表示エリアのサイズ
        curve_height: カーブの高さ係数
        filename: 保存ファイル名（指定しない場合は自動生成）
    """
    
    print(f"Creating golf shot: ({start_x}, {start_y}) → ({target_x}, {target_y})")
    
    # 実際の着地点（画面外に延長）
    dx = target_x - start_x
    dy = target_y - start_y
    extension_factor = 2.5  # 2.5倍遠くに飛ばす
    actual_end_x = start_x + dx * extension_factor
    actual_end_y = max(0, start_y + dy * extension_factor)
    
    print(f"  → Ball will land at: ({actual_end_x:.1f}, {actual_end_y:.1f}) - beyond view!")
    
    # 図の設定
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, view_width)
    ax.set_ylim(0, view_height)
    ax.set_aspect('equal')
    ax.set_facecolor('#87CEEB')  # スカイブルー
    ax.grid(True, alpha=0.3)
    ax.set_title(f'Golf Shot Trajectory: Start({start_x}, {start_y}) → Target({target_x}, {target_y})', 
                fontsize=16, pad=20)
    
    # ベジェ曲線で滑らかな弾道を計算
    t = np.linspace(0, 1, 200)
    
    # 距離に基づく弾道の高さ
    distance = np.sqrt(dx*dx + dy*dy)
    peak_height = max(start_y, target_y) + distance * curve_height
    
    # ベジェ曲線の制御点
    p0 = np.array([start_x, start_y])
    p1 = np.array([start_x + dx*0.25, peak_height*0.6])
    p2 = np.array([actual_end_x - dx*0.25, peak_height*0.95])
    p3 = np.array([actual_end_x, actual_end_y])
    
    # ベジェ曲線計算（正しい方法）
    x_trajectory = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
    y_trajectory = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
    trajectory = np.column_stack([x_trajectory, y_trajectory])
    
    # 画面内の軌道のみを抽出
    visible_mask = ((trajectory[:, 0] >= 0) & (trajectory[:, 0] <= view_width) & 
                   (trajectory[:, 1] >= 0) & (trajectory[:, 1] <= view_height))
    visible_trajectory = trajectory[visible_mask]
    
    # 弾道線を描画（太→細のグラデーション）
    if len(visible_trajectory) > 1:
        for i in range(len(visible_trajectory) - 1):
            # 進行に応じて線の太さを変化
            progress = i / (len(visible_trajectory) - 1)
            width = 8 * (1 - progress) + 1.5 * progress  # 8px → 1.5px
            alpha = 0.9 * (1 - progress * 0.3)  # 透明度も少し変化
            
            ax.plot([visible_trajectory[i, 0], visible_trajectory[i+1, 0]], 
                   [visible_trajectory[i, 1], visible_trajectory[i+1, 1]], 
                   'g-', linewidth=width, alpha=alpha)
    
    # 影（直線）を描画
    shadow_end_x = min(actual_end_x, view_width)
    shadow_end_y = start_y + (actual_end_y - start_y) * (shadow_end_x - start_x) / (actual_end_x - start_x)
    if shadow_end_y <= view_height:
        ax.plot([start_x, shadow_end_x], [start_y, shadow_end_y], 
               'k-', linewidth=3, alpha=0.7, label='Ground Shadow')
    
    # マーカーとラベル
    ax.plot(start_x, start_y, 'ro', markersize=15, label='Tee Position', zorder=5)
    ax.plot(target_x, target_y, 'bo', markersize=12, label='Target Direction', zorder=5)
    
    # 軌道の説明テキスト
    ax.text(0.02, 0.98, f'Ball flies to ({actual_end_x:.1f}, {actual_end_y:.1f})\n- Beyond visible area!', 
           transform=ax.transAxes, fontsize=12, verticalalignment='top',
           bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    ax.legend(loc='upper right')
    
    # ファイル名の生成
    if filename is None:
        filename = f'golf_shot_{start_x:.1f}_{start_y:.1f}_to_{target_x:.1f}_{target_y:.1f}.png'.replace('.', '_')
    
    # 保存
    plt.savefig(filename, dpi=120, bbox_inches='tight', 
               facecolor='white', edgecolor='none')
    plt.close()
    
    # ファイル確認
    if os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"  ✓ Saved: {filename} ({file_size:,} bytes)")
        return filename
    else:
        print(f"  ✗ Failed to save: {filename}")
        return None


def main():
    print("=" * 70)
    print("           Final Golf Trajectory Tool")
    print("           WSL/Windows Compatible")
    print("=" * 70)
    
    # ツールの説明
    print("This tool creates golf shot trajectories where:")
    print("- Ball starts at tee position (red circle)")
    print("- You aim toward target direction (blue circle)")  
    print("- Ball actually lands 2.5x further - beyond visible area!")
    print("- Green trajectory line gets thinner as ball travels")
    print("- Black shadow line shows ground projection")
    print()
    
    try:
        # プリセットショットを作成
        shots = [
            {"start": (1, 0.5), "target": (8, 3), "name": "Standard Shot"},
            {"start": (2, 1), "target": (10, 4), "name": "High Trajectory"},
            {"start": (1.5, 0.3), "target": (9, 2), "name": "Low Trajectory"},
            {"start": (0.5, 0.2), "target": (7, 5), "name": "Steep Shot"},
            {"start": (3, 1.5), "target": (11, 2.5), "name": "Long Drive"}
        ]
        
        created_files = []
        
        for i, shot in enumerate(shots, 1):
            print(f"\n--- Shot {i}: {shot['name']} ---")
            filename = create_golf_trajectory(
                shot['start'][0], shot['start'][1],
                shot['target'][0], shot['target'][1],
                filename=f'golf_{i:02d}_{shot["name"].lower().replace(" ", "_")}.png'
            )
            if filename:
                created_files.append(filename)
        
        # 結果表示
        print("\n" + "=" * 70)
        print("SUCCESS! Created golf trajectory visualizations:")
        for i, filename in enumerate(created_files, 1):
            print(f"{i:2d}. {filename}")
        
        print(f"\nTotal files created: {len(created_files)}")
        print("View area: 0-12 (width) × 0-6 (height)")
        print("All balls land beyond the visible area as intended!")
        print("=" * 70)
        
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())