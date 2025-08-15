#!/usr/bin/env python3
"""
Windows GUI Golf Trajectory Tool
WSLからWindows GUIで動作するゴルフ弾道ツール
"""

import matplotlib
matplotlib.use('TkAgg')  # Windows GUI用バックエンド

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.animation as animation
import numpy as np
import threading
import os

class GolfTrajectoryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Golf Trajectory Animator - Windows GUI")
        self.root.geometry("1200x800")
        
        # 変数
        self.start_point = None
        self.end_point = None
        self.click_count = 0
        self.is_animating = False
        
        # パラメータ
        self.curve_height = tk.DoubleVar(value=0.8)
        self.animation_speed = tk.DoubleVar(value=5.0)
        self.extension_factor = tk.DoubleVar(value=2.5)
        
        self.setup_gui()
        self.setup_plot()
        
    def setup_gui(self):
        """GUI要素のセットアップ"""
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 左側：コントロールパネル
        control_frame = ttk.LabelFrame(main_frame, text="Controls")
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # パラメータ設定
        ttk.Label(control_frame, text="Curve Height:").pack(anchor=tk.W, pady=2)
        curve_scale = ttk.Scale(control_frame, from_=0.3, to=1.5, 
                               variable=self.curve_height, orient=tk.HORIZONTAL)
        curve_scale.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Label(control_frame, text="Animation Speed (sec):").pack(anchor=tk.W, pady=2)
        speed_scale = ttk.Scale(control_frame, from_=2.0, to=8.0, 
                               variable=self.animation_speed, orient=tk.HORIZONTAL)
        speed_scale.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Label(control_frame, text="Distance Extension:").pack(anchor=tk.W, pady=2)
        ext_scale = ttk.Scale(control_frame, from_=1.5, to=4.0, 
                             variable=self.extension_factor, orient=tk.HORIZONTAL)
        ext_scale.pack(fill=tk.X, padx=5, pady=2)
        
        # ボタン
        ttk.Separator(control_frame).pack(fill=tk.X, pady=10)
        
        self.reset_btn = ttk.Button(control_frame, text="Reset View", 
                                   command=self.reset_view)
        self.reset_btn.pack(fill=tk.X, pady=2)
        
        self.save_btn = ttk.Button(control_frame, text="Save Image", 
                                  command=self.save_image)
        self.save_btn.pack(fill=tk.X, pady=2)
        
        self.preset_btn = ttk.Button(control_frame, text="Demo Shots", 
                                    command=self.demo_shots)
        self.preset_btn.pack(fill=tk.X, pady=2)
        
        ttk.Separator(control_frame).pack(fill=tk.X, pady=10)
        
        # ステータス表示
        self.status_label = ttk.Label(control_frame, text="Click to set start point", 
                                     foreground="blue")
        self.status_label.pack(anchor=tk.W, pady=5)
        
        # 座標表示
        self.coord_label = ttk.Label(control_frame, text="Start: None\nTarget: None")
        self.coord_label.pack(anchor=tk.W, pady=5)
        
        # 右側：プロットエリア
        plot_frame = ttk.LabelFrame(main_frame, text="Golf Course View")
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.plot_container = plot_frame
        
    def setup_plot(self):
        """プロットの初期設定"""
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_aspect('equal')
        self.ax.set_facecolor('#87CEEB')  # スカイブルー
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Click to set start point, then target direction', fontsize=14)
        
        # Canvas設定
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_container)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # ナビゲーションツールバー
        toolbar = NavigationToolbar2Tk(self.canvas, self.plot_container)
        toolbar.update()
        
        # クリックイベント
        self.canvas.mpl_connect('button_press_event', self.on_click)
        
        # プロット要素
        self.trajectory_line, = self.ax.plot([], [], 'g-', linewidth=5, alpha=0.8)
        self.shadow_line, = self.ax.plot([], [], 'k-', linewidth=2, alpha=0.6)
        self.start_marker = None
        self.end_marker = None
        
    def on_click(self, event):
        """マウスクリック処理"""
        if event.inaxes != self.ax or self.is_animating:
            return
        
        if self.click_count == 0:
            # 始点設定
            self.start_point = (event.xdata, event.ydata)
            
            # 既存マーカー削除
            if self.start_marker:
                self.start_marker.remove()
            
            # 新しいマーカー追加
            self.start_marker = plt.Circle(self.start_point, 0.08, color='red', alpha=0.8)
            self.ax.add_patch(self.start_marker)
            
            self.status_label.config(text="Click target direction")
            self.coord_label.config(text=f"Start: ({self.start_point[0]:.1f}, {self.start_point[1]:.1f})\nTarget: None")
            self.click_count = 1
            
        elif self.click_count == 1:
            # 目標方向設定
            target_point = (event.xdata, event.ydata)
            
            # 実際の終点計算（画面外に延長）
            dx = target_point[0] - self.start_point[0]
            dy = target_point[1] - self.start_point[1]
            extension = self.extension_factor.get()
            
            self.end_point = (
                self.start_point[0] + dx * extension,
                self.start_point[1] + dy * extension
            )
            
            # 目標マーカー追加
            if self.end_marker:
                self.end_marker.remove()
            self.end_marker = plt.Circle(target_point, 0.08, color='blue', alpha=0.8)
            self.ax.add_patch(self.end_marker)
            
            self.coord_label.config(
                text=f"Start: ({self.start_point[0]:.1f}, {self.start_point[1]:.1f})\n" +
                     f"Target: ({target_point[0]:.1f}, {target_point[1]:.1f})\n" +
                     f"Lands: ({self.end_point[0]:.1f}, {self.end_point[1]:.1f}) - Beyond view!"
            )
            
            self.click_count = 2
            self.start_animation()
            
        self.canvas.draw()
        
    def calculate_trajectory(self):
        """軌道計算"""
        if not self.start_point or not self.end_point:
            return [], []
        
        # ベジェ曲線パラメータ
        t = np.linspace(0, 1, 200)
        p0 = np.array(self.start_point)
        p3 = np.array(self.end_point)
        
        # 弧の高さ
        distance = np.linalg.norm(p3 - p0)
        peak_height = max(p0[1], p3[1]) + distance * self.curve_height.get()
        
        # 制御点
        p1 = np.array([p0[0] + (p3[0] - p0[0]) * 0.3, peak_height * 0.7])
        p2 = np.array([p3[0] - (p3[0] - p0[0]) * 0.3, peak_height])
        
        # ベジェ曲線計算
        trajectory_x = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
        trajectory_y = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
        
        trajectory_points = list(zip(trajectory_x, trajectory_y))
        shadow_points = [(p0[0] + t * (p3[0] - p0[0]), p0[1] + t * (p3[1] - p0[1])) for t in np.linspace(0, 1, 200)]
        
        return trajectory_points, shadow_points
        
    def animate_frame(self, frame, trajectory_points, shadow_points):
        """アニメーションフレーム更新"""
        if frame >= len(trajectory_points):
            return self.trajectory_line, self.shadow_line
        
        # 現在フレームまでの点を取得
        current_traj = trajectory_points[:frame+1]
        current_shadow = shadow_points[:frame+1]
        
        # 画面内の点のみ表示
        visible_traj = [(x, y) for x, y in current_traj if 0 <= x <= 12 and 0 <= y <= 6]
        visible_shadow = [(x, y) for x, y in current_shadow if 0 <= x <= 12 and 0 <= y <= 6]
        
        if len(visible_traj) > 1:
            # 弾道線（太→細）
            progress = frame / (len(trajectory_points) - 1)
            width = 6 * (1 - progress) + 1 * progress
            
            traj_x, traj_y = zip(*visible_traj)
            self.trajectory_line.set_data(traj_x, traj_y)
            self.trajectory_line.set_linewidth(width)
        
        if len(visible_shadow) > 1:
            # 影線
            shadow_x, shadow_y = zip(*visible_shadow)
            self.shadow_line.set_data(shadow_x, shadow_y)
        
        return self.trajectory_line, self.shadow_line
        
    def start_animation(self):
        """アニメーション開始"""
        self.is_animating = True
        self.status_label.config(text="Animation in progress...")
        
        # 軌道計算
        trajectory_points, shadow_points = self.calculate_trajectory()
        
        if not trajectory_points:
            self.is_animating = False
            return
        
        # アニメーション設定
        frames = len(trajectory_points)
        interval = (self.animation_speed.get() * 1000) / frames
        
        # 既存の線をクリア
        self.trajectory_line.set_data([], [])
        self.shadow_line.set_data([], [])
        
        # アニメーション実行
        self.anim = animation.FuncAnimation(
            self.fig, 
            lambda frame: self.animate_frame(frame, trajectory_points, shadow_points),
            frames=frames,
            interval=interval,
            blit=False,
            repeat=False
        )
        
        # アニメーション完了後の処理
        def on_complete():
            self.root.after(int(self.animation_speed.get() * 1000 + 500), self.animation_complete)
        
        on_complete()
        
    def animation_complete(self):
        """アニメーション完了処理"""
        self.is_animating = False
        self.status_label.config(text="Shot complete! Click for new shot")
        self.click_count = 0
        
    def reset_view(self):
        """ビューリセット"""
        self.ax.clear()
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_aspect('equal')
        self.ax.set_facecolor('#87CEEB')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Click to set start point, then target direction', fontsize=14)
        
        self.trajectory_line, = self.ax.plot([], [], 'g-', linewidth=5, alpha=0.8)
        self.shadow_line, = self.ax.plot([], [], 'k-', linewidth=2, alpha=0.6)
        
        self.start_point = None
        self.end_point = None
        self.click_count = 0
        self.is_animating = False
        
        self.status_label.config(text="Click to set start point")
        self.coord_label.config(text="Start: None\nTarget: None")
        
        self.canvas.draw()
        
    def save_image(self):
        """画像保存"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
            title="Save Golf Shot"
        )
        
        if filename:
            self.fig.savefig(filename, dpi=150, bbox_inches='tight')
            messagebox.showinfo("Saved", f"Image saved as {filename}")
            
    def demo_shots(self):
        """デモショット実行"""
        demo_shots = [
            {"start": (1, 0.5), "target": (8, 3)},
            {"start": (2, 1), "target": (10, 4)},
            {"start": (1.5, 0.3), "target": (9, 2)}
        ]
        
        def run_demo(shot_index=0):
            if shot_index >= len(demo_shots):
                return
            
            shot = demo_shots[shot_index]
            self.reset_view()
            
            # 始点設定
            self.start_point = shot["start"]
            self.start_marker = plt.Circle(self.start_point, 0.08, color='red', alpha=0.8)
            self.ax.add_patch(self.start_marker)
            
            # 終点設定
            target = shot["target"]
            dx = target[0] - self.start_point[0]
            dy = target[1] - self.start_point[1]
            extension = self.extension_factor.get()
            self.end_point = (
                self.start_point[0] + dx * extension,
                self.start_point[1] + dy * extension
            )
            
            self.end_marker = plt.Circle(target, 0.08, color='blue', alpha=0.8)
            self.ax.add_patch(self.end_marker)
            
            self.canvas.draw()
            self.click_count = 2
            self.start_animation()
            
            # 次のショットをスケジュール
            self.root.after(int(self.animation_speed.get() * 1000 + 2000), 
                           lambda: run_demo(shot_index + 1))
        
        run_demo()


def main():
    # Windowsでの表示確認
    try:
        root = tk.Tk()
        app = GolfTrajectoryGUI(root)
        
        # ウィンドウを中央に配置
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
        y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
        root.geometry(f"+{x}+{y}")
        
        print("Golf Trajectory GUI started successfully!")
        print("Click on the plot to set start and target points.")
        print("Use the controls on the left to adjust parameters.")
        
        root.mainloop()
        
    except Exception as e:
        print(f"Error starting GUI: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()