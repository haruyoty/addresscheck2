#!/usr/bin/env python3
"""
Simple Golf Trajectory Animator - WSL Compatible
シンプル版ゴルフ弾道アニメーター
"""

import matplotlib
matplotlib.use('Agg')  # GUIなしバックエンド

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import os
from matplotlib.patches import Circle

class SimpleGolfAnimator:
    def __init__(self):
        # 固定の始点と終点で動作確認
        self.start_point = (1, 0.5)  # ティーグラウンド
        self.target_direction = (8, 3)  # 方向指示点
        
        # 実際の終点（画面外）
        dx = self.target_direction[0] - self.start_point[0]
        dy = self.target_direction[1] - self.start_point[1] 
        extension_factor = 2.5
        self.end_point = (
            self.start_point[0] + dx * extension_factor,
            self.start_point[1] + dy * extension_factor
        )
        
        # 図の設定
        self.fig, self.ax = plt.subplots(figsize=(12, 6))
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_facecolor('#87CEEB')  # スカイブルー
        self.ax.set_title('Golf Shot Trajectory Animation', fontsize=14)
        
        # パラメータ
        self.curve_height = 0.8
        self.curve_position = 0.5
        self.animation_duration = 5.0
        self.fps = 30
        self.total_frames = int(self.animation_duration * self.fps)
        
        # マーカー追加
        self.ax.add_patch(Circle(self.start_point, 0.08, color='red', alpha=0.8))
        self.ax.add_patch(Circle(self.target_direction, 0.08, color='blue', alpha=0.8))
        
        # 軌道計算
        self.calculate_trajectory()
        
    def bezier_curve(self, t, p0, p1, p2, p3):
        return (1-t)**3 * np.array(p0) + 3*(1-t)**2*t * np.array(p1) + 3*(1-t)*t**2 * np.array(p2) + t**3 * np.array(p3)
        
    def calculate_trajectory(self):
        p0 = np.array(self.start_point)
        p3 = np.array(self.end_point)
        
        distance = np.linalg.norm(p3 - p0)
        height_offset = distance * self.curve_height
        
        mid_x = p0[0] + (p3[0] - p0[0]) * self.curve_position
        mid_y = max(p0[1], p3[1]) + height_offset
        
        p1 = np.array([p0[0] + (mid_x - p0[0]) * 0.3, mid_y * 0.6])
        p2 = np.array([p3[0] - (p3[0] - mid_x) * 0.3, mid_y * 0.9])
        
        t_values = np.linspace(0, 1, self.total_frames)
        self.trajectory_points = [self.bezier_curve(t, p0, p1, p2, p3) for t in t_values]
        self.shadow_points = [p0 + t * (p3 - p0) for t in t_values]
        
    def get_line_width(self, progress):
        start_width = 6
        end_width = 1
        return start_width - (start_width - end_width) * progress
        
    def animate(self, frame):
        self.ax.clear()
        
        # 基本設定を再設定
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_facecolor('#87CEEB')
        self.ax.set_title(f'Golf Shot Animation - Frame {frame+1}/{self.total_frames}', fontsize=14)
        
        # マーカー再描画
        self.ax.add_patch(Circle(self.start_point, 0.08, color='red', alpha=0.8))
        self.ax.add_patch(Circle(self.target_direction, 0.08, color='blue', alpha=0.8))
        
        if frame < len(self.trajectory_points):
            # 現在のフレームまでの軌道
            current_traj = self.trajectory_points[:frame+1]
            current_shadow = self.shadow_points[:frame+1]
            
            if len(current_traj) > 1:
                # 画面内の点のみ描画
                visible_traj = []
                visible_shadow = []
                
                for i, (traj_pt, shadow_pt) in enumerate(zip(current_traj, current_shadow)):
                    if 0 <= traj_pt[0] <= 12 and 0 <= traj_pt[1] <= 6:
                        visible_traj.append(traj_pt)
                    if 0 <= shadow_pt[0] <= 12 and 0 <= shadow_pt[1] <= 6:
                        visible_shadow.append(shadow_pt)
                
                # 弾道線描画
                if len(visible_traj) > 1:
                    traj_x = [p[0] for p in visible_traj]
                    traj_y = [p[1] for p in visible_traj]
                    
                    progress = frame / (self.total_frames - 1)
                    width = self.get_line_width(progress)
                    
                    self.ax.plot(traj_x, traj_y, 'g-', linewidth=width, alpha=0.8)
                
                # 影線描画
                if len(visible_shadow) > 1:
                    shadow_x = [p[0] for p in visible_shadow]
                    shadow_y = [p[1] for p in visible_shadow]
                    self.ax.plot(shadow_x, shadow_y, 'k-', linewidth=2, alpha=0.6)
        
        return []
        
    def create_animation(self):
        print("Creating animation...")
        anim = animation.FuncAnimation(
            self.fig, self.animate, frames=self.total_frames,
            interval=1000/self.fps, blit=False, repeat=False
        )
        return anim
        
    def save_as_gif(self, filename='golf_shot.gif'):
        print(f"Saving animation as {filename}...")
        anim = self.create_animation()
        anim.save(filename, writer='pillow', fps=self.fps)
        print(f"Animation saved as {filename}")
        
    def save_frames(self, num_frames=10):
        print(f"Saving {num_frames} sample frames...")
        frame_indices = np.linspace(0, self.total_frames-1, num_frames, dtype=int)
        
        for i, frame_idx in enumerate(frame_indices):
            self.animate(frame_idx)
            filename = f'golf_frame_{i+1:02d}.png'
            plt.savefig(filename, dpi=100, bbox_inches='tight')
            print(f"Saved {filename}")
        
        print("Sample frames saved!")


def main():
    print("=" * 60)
    print("     Simple Golf Trajectory Animator")
    print("     WSL Compatible Version")
    print("=" * 60)
    
    animator = SimpleGolfAnimator()
    
    print("\nTrajectory calculated:")
    print(f"Start: {animator.start_point}")
    print(f"Target direction: {animator.target_direction}")
    print(f"Actual end point: {animator.end_point}")
    print(f"Total frames: {animator.total_frames}")
    
    try:
        # 静止画フレームを保存
        animator.save_frames(10)
        
        # GIFアニメーション作成（オプション）
        create_gif = input("\nCreate animated GIF? (y/n): ").lower().strip()
        if create_gif == 'y':
            animator.save_as_gif('golf_trajectory.gif')
            print("Animation complete! Check golf_trajectory.gif file.")
        
        print("\nFiles created in current directory.")
        print("Animation demonstrates ball flying beyond visible area.")
        
    except Exception as e:
        print(f"Error during animation: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())