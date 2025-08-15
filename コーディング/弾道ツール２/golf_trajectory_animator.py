import matplotlib
import os
import sys

# WSL/Windows環境対応
if os.name == 'nt' or 'microsoft' in os.uname().release.lower():
    # WSL or Windows環境の場合
    matplotlib.use('TkAgg')  # TkAggバックエンドを使用
else:
    # Linux環境の場合
    matplotlib.use('Qt5Agg')

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from matplotlib.patches import Circle

# フォント設定（WSL環境用）
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10


class GolfTrajectoryAnimator:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(14, 8))
        
        # 視点設定（ゴルファー目線、終点が見えない範囲）
        self.view_range_x = 12  # 横方向の視野
        self.view_range_y = 6   # 縦方向の視野（低めに設定）
        
        self.ax.set_xlim(0, self.view_range_x)
        self.ax.set_ylim(0, self.view_range_y)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Shot Animator - Click start and end points', fontsize=14)
        
        # 背景色を空っぽい色に
        self.ax.set_facecolor('#87CEEB')  # スカイブルー
        
        # 弾道パラメータ（カーブ調整用）
        self.curve_height = 0.8  # カーブの高さ（0.5-1.5推奨）
        self.curve_position = 0.5  # カーブのピーク位置（0-1, 0.5が中央）
        
        # アニメーションパラメータ
        self.animation_duration = 5.0  # 秒
        self.fps = 60
        self.total_frames = int(self.animation_duration * self.fps)
        
        # 状態管理
        self.start_point = None
        self.end_point = None
        self.click_count = 0
        self.trajectory_points = []
        self.shadow_points = []
        
        # プロット要素
        self.trajectory_line, = self.ax.plot([], [], 'g-', linewidth=5, alpha=0.8)
        self.shadow_line, = self.ax.plot([], [], 'k-', linewidth=2, alpha=0.6)
        self.start_marker = None
        self.end_marker = None
        
        # イベント接続
        self.fig.canvas.mpl_connect('button_press_event', self.on_click)
        
    def on_click(self, event):
        if event.inaxes != self.ax:
            return
            
        if self.click_count == 0:
            self.start_point = (event.xdata, event.ydata)
            if self.start_marker:
                self.start_marker.remove()
            self.start_marker = Circle(self.start_point, 0.08, color='red', alpha=0.8)
            self.ax.add_patch(self.start_marker)
            self.ax.set_title('Click target direction', fontsize=14)
            self.click_count = 1
            
        elif self.click_count == 1:
            # 終点を画面外に延長して設定（実際の着地点を見えなくする）
            dx = event.xdata - self.start_point[0]
            dy = event.ydata - self.start_point[1]
            
            # 視野外に延長（視野の1.5-2倍の距離）
            extension_factor = 2.0
            extended_x = self.start_point[0] + dx * extension_factor
            extended_y = max(0, self.start_point[1] + dy * extension_factor)
            
            self.end_point = (extended_x, extended_y)
            
            # 表示用の終点マーカーは画面内のクリック位置に
            if self.end_marker:
                self.end_marker.remove()
            self.end_marker = Circle((event.xdata, event.ydata), 0.08, color='blue', alpha=0.8)
            self.ax.add_patch(self.end_marker)
            self.ax.set_title('Shot Animation Starting!', fontsize=14)
            self.click_count = 2
            
            # 弾道計算とアニメーション開始
            self.calculate_trajectory()
            self.start_animation()
            
        plt.draw()
        
    def bezier_curve(self, t, p0, p1, p2, p3):
        return (1-t)**3 * np.array(p0) + 3*(1-t)**2*t * np.array(p1) + 3*(1-t)*t**2 * np.array(p2) + t**3 * np.array(p3)
        
    def calculate_trajectory(self):
        if not self.start_point or not self.end_point:
            return
            
        # ベジェ曲線の制御点を計算
        p0 = np.array(self.start_point)
        p3 = np.array(self.end_point)
        
        # 距離に基づいて弾道の高さを調整
        distance = np.linalg.norm(p3 - p0)
        height_offset = distance * self.curve_height
        
        # 制御点を計算（弾道の形状を決める）
        mid_x = p0[0] + (p3[0] - p0[0]) * self.curve_position
        mid_y = max(p0[1], p3[1]) + height_offset
        
        p1 = np.array([p0[0] + (mid_x - p0[0]) * 0.3, mid_y * 0.6])
        p2 = np.array([p3[0] - (p3[0] - mid_x) * 0.3, mid_y * 0.9])
        
        # 弾道点を生成
        t_values = np.linspace(0, 1, self.total_frames)
        self.trajectory_points = [self.bezier_curve(t, p0, p1, p2, p3) for t in t_values]
        
        # 影（直線）の点を生成
        self.shadow_points = [p0 + t * (p3 - p0) for t in t_values]
        
    def get_line_width(self, progress):
        # 始点で太く、終点で細くなる
        start_width = 6
        end_width = 1
        return start_width - (start_width - end_width) * progress
        
    def animate(self, frame):
        if frame >= len(self.trajectory_points):
            return self.trajectory_line, self.shadow_line
            
        # 現在のフレームまでの点を取得
        current_traj_points = self.trajectory_points[:frame+1]
        current_shadow_points = self.shadow_points[:frame+1]
        
        if len(current_traj_points) > 1:
            # 弾道線を更新
            traj_x = [p[0] for p in current_traj_points]
            traj_y = [p[1] for p in current_traj_points]
            self.trajectory_line.set_data(traj_x, traj_y)
            
            # 進行度に応じて線の太さを変更
            progress = frame / (self.total_frames - 1)
            current_width = self.get_line_width(progress)
            self.trajectory_line.set_linewidth(current_width)
            
            # 影線を更新
            shadow_x = [p[0] for p in current_shadow_points]
            shadow_y = [p[1] for p in current_shadow_points]
            self.shadow_line.set_data(shadow_x, shadow_y)
            
        return self.trajectory_line, self.shadow_line
        
    def start_animation(self):
        # 既存の線をクリア
        self.trajectory_line.set_data([], [])
        self.shadow_line.set_data([], [])
        
        # アニメーション開始
        self.anim = animation.FuncAnimation(
            self.fig, self.animate, frames=self.total_frames,
            interval=1000/self.fps, blit=False, repeat=False
        )
        
        # アニメーション完了後のリセット処理
        def reset_after_animation():
            self.ax.set_title('Shot Complete! Click for new shot', fontsize=14)
            self.click_count = 0
            
        # アニメーション完了を検知するタイマー（WSL対応）
        try:
            self.fig.canvas.manager.window.after(
                int(self.animation_duration * 1000 + 500), 
                reset_after_animation
            )
        except AttributeError:
            # WSLで manager.window が無い場合
            import threading
            timer = threading.Timer(self.animation_duration + 0.5, reset_after_animation)
            timer.start()
            
    def set_curve_parameters(self, height=0.8, position=0.5):
        """カーブパラメータを調整する関数"""
        self.curve_height = height
        self.curve_position = position
        
    def run(self):
        plt.show()


if __name__ == "__main__":
    # ツールを起動
    animator = GolfTrajectoryAnimator()
    
    # カーブ調整例（必要に応じて変更）
    # animator.set_curve_parameters(height=1.2, position=0.4)  # より高く、ピークを前寄りに
    
    print("Golf Trajectory Animator Starting...")
    print("How to use:")
    print("1. Click starting point (red circle)")
    print("2. Click target direction (blue circle - ball will fly beyond view)")
    print("3. Watch the ball trajectory animation (5 seconds)")
    print("4. After completion, click to start new shot")
    print("\nCurve adjustment parameters:")
    print(f"- curve_height: {animator.curve_height} (recommended: 0.5-1.5)")
    print(f"- curve_position: {animator.curve_position} (recommended: 0.3-0.7)")
    print("\nWSL/Windows Environment Detected - Using TkAgg backend")
    
    animator.run()