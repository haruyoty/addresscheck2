#!/usr/bin/env python3
"""
Interactive Golf Trajectory Tool
対話型ゴルフ弾道ツール（WSL対応）
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os


def create_trajectory(start_x, start_y, target_x, target_y, curve_height=0.8):
    """弾道計算"""
    # 実際の終点（画面外に延長）
    dx = target_x - start_x
    dy = target_y - start_y
    extension = 2.0  # 2倍の距離に延長
    end_x = start_x + dx * extension
    end_y = max(0, start_y + dy * extension)
    
    # ベジェ曲線の制御点
    distance = np.sqrt(dx*dx + dy*dy) * extension
    peak_height = max(start_y, end_y) + distance * curve_height
    
    # 滑らかな曲線用のポイント
    t = np.linspace(0, 1, 100)
    
    # 3次ベジェ曲線
    p0 = np.array([start_x, start_y])
    p1 = np.array([start_x + dx*0.3, peak_height*0.6])
    p2 = np.array([end_x - dx*0.3, peak_height*0.9])
    p3 = np.array([end_x, end_y])
    
    trajectory = np.array([(1-t)**3 * p0[i] + 3*(1-t)**2*t * p1[i] + 
                          3*(1-t)*t**2 * p2[i] + t**3 * p3[i] for i in range(2)]).T
    
    # 影（直線）
    shadow = np.array([[start_x + t*(end_x-start_x), start_y + t*(end_y-start_y)] for t in t])
    
    return trajectory, shadow, (end_x, end_y)


def create_golf_shot(start_pos, target_pos, filename='golf_shot.png', view_width=12, view_height=6):
    """ゴルフショットの画像を生成"""
    
    trajectory, shadow, actual_end = create_trajectory(
        start_pos[0], start_pos[1], target_pos[0], target_pos[1]
    )
    
    # 図を作成
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.set_xlim(0, view_width)
    ax.set_ylim(0, view_height)
    ax.set_aspect('equal')
    ax.set_facecolor('#87CEEB')  # スカイブルー
    ax.grid(True, alpha=0.3)
    ax.set_title(f'Golf Shot: Start{start_pos} → Target{target_pos} (Ball lands beyond view)', fontsize=14)
    
    # 画面内の軌道のみ表示
    visible_traj = trajectory[(trajectory[:, 0] >= 0) & (trajectory[:, 0] <= view_width) & 
                             (trajectory[:, 1] >= 0) & (trajectory[:, 1] <= view_height)]
    visible_shadow = shadow[(shadow[:, 0] >= 0) & (shadow[:, 0] <= view_width) & 
                           (shadow[:, 1] >= 0) & (shadow[:, 1] <= view_height)]
    
    # 弾道を描画（緑、太→細）
    if len(visible_traj) > 1:
        for i in range(len(visible_traj)-1):
            progress = i / (len(visible_traj)-1)
            width = 6 * (1 - progress) + 1 * progress  # 太→細
            ax.plot([visible_traj[i, 0], visible_traj[i+1, 0]], 
                   [visible_traj[i, 1], visible_traj[i+1, 1]], 
                   'g-', linewidth=width, alpha=0.8)
    
    # 影を描画（黒、直線）
    if len(visible_shadow) > 1:
        ax.plot(visible_shadow[:, 0], visible_shadow[:, 1], 'k-', linewidth=2, alpha=0.6, label='Shadow')
    
    # マーカー
    ax.plot(start_pos[0], start_pos[1], 'ro', markersize=10, label='Tee')
    ax.plot(target_pos[0], target_pos[1], 'bo', markersize=8, label='Target direction')
    
    ax.legend()
    
    # 保存
    plt.savefig(filename, dpi=120, bbox_inches='tight')
    plt.close()
    
    return filename, actual_end


def main():
    print("=" * 60)
    print("    Interactive Golf Trajectory Tool")
    print("    WSL/Windows Compatible")
    print("=" * 60)
    print()
    
    while True:
        try:
            print("Enter shot parameters (or 'q' to quit):")
            
            # 開始点入力
            start_input = input("Start position (x,y) [default: 1,0.5]: ").strip()
            if start_input.lower() == 'q':
                break
            
            if start_input:
                start_x, start_y = map(float, start_input.split(','))
            else:
                start_x, start_y = 1, 0.5
            
            # 目標方向入力
            target_input = input("Target direction (x,y) [default: 8,3]: ").strip()
            if target_input.lower() == 'q':
                break
                
            if target_input:
                target_x, target_y = map(float, target_input.split(','))
            else:
                target_x, target_y = 8, 3
            
            # ショット作成
            print(f"\nCreating golf shot: ({start_x}, {start_y}) → ({target_x}, {target_y})")
            
            filename, actual_end = create_golf_shot(
                (start_x, start_y), (target_x, target_y), 
                f'golf_shot_{int(start_x)}_{int(start_y)}_to_{int(target_x)}_{int(target_y)}.png'
            )
            
            print(f"✓ Shot created: {filename}")
            print(f"  Ball actually lands at: ({actual_end[0]:.1f}, {actual_end[1]:.1f}) - beyond view!")
            print(f"  View area: 0-12 (x) × 0-6 (y)")
            print()
            
        except ValueError:
            print("Invalid input format. Use: x,y (example: 2,1)")
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    print("Golf trajectory tool finished!")


if __name__ == "__main__":
    main()