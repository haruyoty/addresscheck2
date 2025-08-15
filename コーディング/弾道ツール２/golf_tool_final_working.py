#!/usr/bin/env python3
"""
Golf Trajectory Tool - Final Working Version
確実に動作するゴルフ弾道ツール（最終版）
"""

import matplotlib
matplotlib.use('TkAgg')  # 動作確認済みバックエンド

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import threading
import time
import os

class GolfTrajectoryTool:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Golf Trajectory Animator - WSL/Windows")
        self.root.geometry("1000x700")
        
        # 変数
        self.start_point = None
        self.target_point = None
        self.click_count = 0
        self.is_animating = False
        self.current_lines = []
        
        # パラメータ
        self.curve_height = 0.8
        self.extension_factor = 2.5
        
        self.setup_gui()
        self.reset_plot()
        
        print("Golf Tool GUI initialized successfully!")
        
    def setup_gui(self):
        """GUI要素のセットアップ"""
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # タイトル
        title_label = ttk.Label(main_frame, text="Golf Trajectory Animator", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # コントロールフレーム
        control_frame = ttk.LabelFrame(main_frame, text="Controls")
        control_frame.pack(fill=tk.X, pady=10)
        
        # ボタンフレーム1
        button_frame1 = ttk.Frame(control_frame)
        button_frame1.pack(fill=tk.X, padx=10, pady=5)
        
        self.preset_btn1 = ttk.Button(button_frame1, text="Standard Shot (1,0.5→8,3)",
                                     command=lambda: self.create_preset_shot(1, 0.5, 8, 3))
        self.preset_btn1.pack(side=tk.LEFT, padx=5)
        
        self.preset_btn2 = ttk.Button(button_frame1, text="High Shot (2,1→10,4)",
                                     command=lambda: self.create_preset_shot(2, 1, 10, 4))
        self.preset_btn2.pack(side=tk.LEFT, padx=5)
        
        self.preset_btn3 = ttk.Button(button_frame1, text="Low Shot (1.5,0.3→9,2)",
                                     command=lambda: self.create_preset_shot(1.5, 0.3, 9, 2))
        self.preset_btn3.pack(side=tk.LEFT, padx=5)
        
        # ボタンフレーム2
        button_frame2 = ttk.Frame(control_frame)
        button_frame2.pack(fill=tk.X, padx=10, pady=5)
        
        self.clear_btn = ttk.Button(button_frame2, text="Clear", command=self.clear_plot)
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.save_btn = ttk.Button(button_frame2, text="Save PNG", command=self.save_image)
        self.save_btn.pack(side=tk.LEFT, padx=5)
        
        self.demo_btn = ttk.Button(button_frame2, text="Demo (Auto)", command=self.run_demo)
        self.demo_btn.pack(side=tk.LEFT, padx=5)
        
        # ステータス
        self.status_label = ttk.Label(control_frame, text="Ready - Use buttons above or click on the plot",
                                     foreground="blue")
        self.status_label.pack(pady=5)
        
        # プロットフレーム
        plot_frame = ttk.LabelFrame(main_frame, text="Golf Course (Click to set start→target)")
        plot_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.setup_matplotlib(plot_frame)
        
    def setup_matplotlib(self, parent):
        """Matplotlibの設定"""
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        
        # Canvas作成
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # クリックイベント
        self.canvas.mpl_connect('button_press_event', self.on_plot_click)
        
    def reset_plot(self):
        """プロットリセット"""
        self.ax.clear()
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_aspect('equal')
        self.ax.set_facecolor('#87CEEB')  # スカイブルー
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Course - Click to set tee position, then target direction', fontsize=14)
        self.ax.set_xlabel('Distance', fontsize=12)
        self.ax.set_ylabel('Height', fontsize=12)
        
        # 状態リセット
        self.start_point = None
        self.target_point = None
        self.click_count = 0
        self.current_lines = []
        
        self.canvas.draw()
        
    def on_plot_click(self, event):
        """プロットクリック処理"""
        if event.inaxes != self.ax or self.is_animating:
            return
            
        x, y = event.xdata, event.ydata
        if x is None or y is None:
            return
        
        if self.click_count == 0:
            # スタート地点設定
            self.start_point = (x, y)
            self.ax.plot(x, y, 'ro', markersize=12, label='Tee Position')
            self.status_label.config(text=f"Tee set at ({x:.1f}, {y:.1f}). Click target direction.")
            self.click_count = 1
            
        elif self.click_count == 1:
            # ターゲット方向設定
            self.target_point = (x, y)
            self.ax.plot(x, y, 'bo', markersize=10, label='Target Direction')
            self.status_label.config(text="Creating trajectory animation...")
            self.click_count = 2
            
            # 軌道アニメーション開始
            self.create_animated_trajectory()
            
        self.canvas.draw()
        
    def create_preset_shot(self, start_x, start_y, target_x, target_y):
        """プリセットショット作成"""
        self.clear_plot()
        
        self.start_point = (start_x, start_y)
        self.target_point = (target_x, target_y)
        
        # マーカー表示
        self.ax.plot(start_x, start_y, 'ro', markersize=12, label='Tee Position')
        self.ax.plot(target_x, target_y, 'bo', markersize=10, label='Target Direction')
        
        self.status_label.config(text=f"Preset shot: ({start_x}, {start_y}) → ({target_x}, {target_y})")
        
        # アニメーション実行
        self.create_animated_trajectory()
        
    def create_animated_trajectory(self):
        """アニメーション軌道作成"""
        if not self.start_point or not self.target_point:
            return
            
        self.is_animating = True
        
        # 実際の着地点計算（画面外）
        dx = self.target_point[0] - self.start_point[0]
        dy = self.target_point[1] - self.start_point[1]
        actual_end_x = self.start_point[0] + dx * self.extension_factor
        actual_end_y = max(0, self.start_point[1] + dy * self.extension_factor)
        
        # 軌道計算
        t_values = np.linspace(0, 1, 100)
        trajectory_points = self.calculate_trajectory(self.start_point, (actual_end_x, actual_end_y), t_values)
        shadow_points = [(self.start_point[0] + t * dx * self.extension_factor,
                         self.start_point[1] + t * dy * self.extension_factor) for t in t_values]
        
        # アニメーション実行
        self.animate_trajectory(trajectory_points, shadow_points)
        
        # 結果表示
        self.status_label.config(text=f"Ball lands at ({actual_end_x:.1f}, {actual_end_y:.1f}) - beyond view!")
        
    def calculate_trajectory(self, start, end, t_values):
        """ベジェ曲線で軌道計算"""
        p0 = np.array(start)
        p3 = np.array(end)
        
        distance = np.linalg.norm(p3 - p0)
        peak_height = max(p0[1], p3[1]) + distance * self.curve_height
        
        # 制御点
        p1 = np.array([p0[0] + (p3[0] - p0[0]) * 0.3, peak_height * 0.7])
        p2 = np.array([p3[0] - (p3[0] - p0[0]) * 0.3, peak_height])
        
        # ベジェ曲線計算
        points = []
        for t in t_values:
            point = (1-t)**3 * p0 + 3*(1-t)**2*t * p1 + 3*(1-t)*t**2 * p2 + t**3 * p3
            points.append(tuple(point))
            
        return points
        
    def animate_trajectory(self, trajectory_points, shadow_points):
        """軌道のアニメーション表示"""
        def draw_frame(frame_num):
            # 現在フレームまでの点を取得
            current_traj = trajectory_points[:frame_num+1]
            current_shadow = shadow_points[:frame_num+1]
            
            # 画面内の点のみフィルタ
            visible_traj = [(x, y) for x, y in current_traj 
                           if 0 <= x <= 12 and 0 <= y <= 6]
            visible_shadow = [(x, y) for x, y in current_shadow 
                             if 0 <= x <= 12 and 0 <= y <= 6]
            
            # 既存の軌道線を削除
            for line in self.current_lines:
                try:
                    line.remove()
                except:
                    pass
            self.current_lines.clear()
            
            # 新しい軌道線を描画
            if len(visible_traj) > 1:
                # 弾道線（太→細のグラデーション）
                traj_x, traj_y = zip(*visible_traj)
                
                # 線の太さの変化
                progress = frame_num / len(trajectory_points)
                width = 6 * (1 - progress) + 1.5 * progress
                
                line1, = self.ax.plot(traj_x, traj_y, 'g-', linewidth=width, alpha=0.8, label='Ball Trajectory')
                self.current_lines.append(line1)
            
            if len(visible_shadow) > 1:
                # 影線
                shadow_x, shadow_y = zip(*visible_shadow)
                line2, = self.ax.plot(shadow_x, shadow_y, 'k-', linewidth=2, alpha=0.6, label='Ground Shadow')
                self.current_lines.append(line2)
            
            self.ax.legend()
            self.canvas.draw()
            
        # アニメーションを段階的に実行
        def run_animation():
            for i in range(len(trajectory_points)):
                if not self.is_animating:  # アニメーション中断チェック
                    break
                draw_frame(i)
                time.sleep(0.05)  # 50msごとに更新
            
            self.is_animating = False
            self.click_count = 0
            
        # 別スレッドでアニメーション実行
        animation_thread = threading.Thread(target=run_animation)
        animation_thread.daemon = True
        animation_thread.start()
        
    def clear_plot(self):
        """プロットクリア"""
        self.is_animating = False
        self.reset_plot()
        self.status_label.config(text="Cleared - Ready for new shot")
        
    def save_image(self):
        """画像保存"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
                title="Save Golf Shot Image"
            )
            
            if filename:
                self.fig.savefig(filename, dpi=150, bbox_inches='tight')
                messagebox.showinfo("Success", f"Image saved successfully!\n{filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image:\n{e}")
            
    def run_demo(self):
        """デモ実行"""
        def demo_sequence():
            shots = [
                (1, 0.5, 8, 3, "Standard Shot"),
                (2, 1, 10, 4, "High Trajectory"),
                (1.5, 0.3, 9, 2, "Low Shot")
            ]
            
            for start_x, start_y, target_x, target_y, name in shots:
                self.status_label.config(text=f"Demo: {name}")
                self.create_preset_shot(start_x, start_y, target_x, target_y)
                time.sleep(6)  # 各ショット間の待機
                
            self.status_label.config(text="Demo completed!")
            
        # デモを別スレッドで実行
        demo_thread = threading.Thread(target=demo_sequence)
        demo_thread.daemon = True
        demo_thread.start()
        
    def run(self):
        """メインループ実行"""
        try:
            print("Starting Golf Trajectory Tool GUI...")
            print("- Use preset buttons for quick shots")
            print("- Or click on plot: tee position first, then target direction")
            print("- Ball will fly beyond visible area!")
            
            self.root.mainloop()
            print("Golf Tool GUI closed")
            
        except KeyboardInterrupt:
            print("\nProgram interrupted")
        except Exception as e:
            print(f"Error running GUI: {e}")
            import traceback
            traceback.print_exc()


def main():
    print("=" * 60)
    print("    Golf Trajectory Tool - Final Working Version")
    print("=" * 60)
    
    try:
        app = GolfTrajectoryTool()
        app.run()
    except Exception as e:
        print(f"Failed to start GUI: {e}")
        import traceback
        traceback.print_exc()
        return 1
        
    return 0

if __name__ == "__main__":
    exit(main())