#!/usr/bin/env python3
"""
Golf GUI - 確実に動作するバージョン
WSL + Windows GUI対応
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import threading
import time

class WorkingGolfGUI:
    def __init__(self):
        print("Initializing Golf GUI...")
        
        self.root = tk.Tk()
        self.root.title("Golf Trajectory Tool - WSL Working Version")
        self.root.geometry("900x600")
        
        # 変数
        self.click_points = []
        self.is_drawing = False
        
        self.create_gui()
        self.setup_plot()
        
        print("Golf GUI ready!")
    
    def create_gui(self):
        """GUI作成"""
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # タイトル
        title = ttk.Label(main_frame, text="🏌️ Golf Trajectory Tool", 
                         font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # ボタンフレーム
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        # プリセットボタン
        ttk.Button(btn_frame, text="Standard Shot", 
                  command=self.standard_shot).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="High Shot", 
                  command=self.high_shot).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Low Shot", 
                  command=self.low_shot).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", 
                  command=self.clear_plot).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="Demo", 
                  command=self.run_demo).pack(side=tk.LEFT, padx=10)
        
        # ステータス
        self.status = ttk.Label(main_frame, text="Ready - Click buttons or plot area", 
                               foreground="green")
        self.status.pack(pady=5)
        
        # プロットエリア
        plot_frame = ttk.LabelFrame(main_frame, text="Golf Course (Click: Start → Target)")
        plot_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.plot_container = plot_frame
    
    def setup_plot(self):
        """プロット設定"""
        self.fig, self.ax = plt.subplots(figsize=(9, 5))
        self.reset_plot()
        
        # Canvas
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_container)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # クリックイベント
        self.canvas.mpl_connect('button_press_event', self.on_click)
    
    def reset_plot(self):
        """プロットリセット"""
        self.ax.clear()
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_facecolor('#87CEEB')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Course - Ball flies beyond view!', fontsize=14)
        self.ax.set_xlabel('Distance')
        self.ax.set_ylabel('Height')
        self.click_points = []
    
    def on_click(self, event):
        """クリック処理"""
        if event.inaxes != self.ax or self.is_drawing:
            return
        
        x, y = event.xdata, event.ydata
        if x is None or y is None:
            return
        
        self.click_points.append((x, y))
        
        if len(self.click_points) == 1:
            # 開始点
            self.ax.plot(x, y, 'ro', markersize=12, label='Tee')
            self.status.config(text=f"Tee set at ({x:.1f}, {y:.1f}). Click target direction.")
            
        elif len(self.click_points) == 2:
            # 目標点
            self.ax.plot(x, y, 'bo', markersize=10, label='Target')
            self.status.config(text="Drawing trajectory...")
            
            # 軌道描画
            self.draw_trajectory(self.click_points[0], self.click_points[1])
            
        self.canvas.draw()
    
    def draw_trajectory(self, start, target):
        """軌道描画"""
        self.is_drawing = True
        
        def draw_animated():
            try:
                # 実際の着地点（画面外）
                dx = target[0] - start[0]
                dy = target[1] - start[1]
                extension = 2.5
                end_x = start[0] + dx * extension
                end_y = max(0, start[1] + dy * extension)
                
                # 軌道計算
                t = np.linspace(0, 1, 100)
                distance = np.sqrt(dx*dx + dy*dy) * extension
                peak_height = max(start[1], target[1]) + distance * 0.4
                
                # ベジェ曲線近似
                x_traj = start[0] + t * (end_x - start[0])
                y_traj = (start[1] + t * (end_y - start[1]) + 
                         peak_height * 4 * t * (1 - t))
                
                # 画面内のみ
                visible_mask = (x_traj <= 12) & (y_traj <= 6) & (y_traj >= 0)
                x_vis = x_traj[visible_mask]
                y_vis = y_traj[visible_mask]
                
                if len(x_vis) > 1:
                    # アニメーション風に段階的描画
                    for i in range(1, len(x_vis), 3):
                        if not self.is_drawing:
                            break
                        
                        # 線の太さ（太→細）
                        progress = i / len(x_vis)
                        width = 6 * (1 - progress) + 1.5 * progress
                        
                        self.ax.plot(x_vis[:i+1], y_vis[:i+1], 'g-', 
                                   linewidth=width, alpha=0.8)
                        self.canvas.draw()
                        time.sleep(0.05)
                    
                    # 最終描画
                    self.ax.plot(x_vis, y_vis, 'g-', linewidth=2, 
                               alpha=0.8, label='Ball Trajectory')
                
                # 影（直線）
                shadow_end = min(end_x, 12)
                shadow_y = start[1] + (end_y - start[1]) * (shadow_end - start[0]) / (end_x - start[0])
                if shadow_y <= 6:
                    self.ax.plot([start[0], shadow_end], [start[1], shadow_y], 
                               'k-', linewidth=2, alpha=0.6, label='Shadow')
                
                self.ax.legend()
                self.canvas.draw()
                
                # 完了メッセージ
                self.status.config(text=f"Shot complete! Lands at ({end_x:.1f}, {end_y:.1f}) - beyond view")
                
            except Exception as e:
                print(f"Drawing error: {e}")
                self.status.config(text="Drawing failed")
            
            finally:
                self.is_drawing = False
                self.click_points = []
        
        # 別スレッドで描画
        thread = threading.Thread(target=draw_animated)
        thread.daemon = True
        thread.start()
    
    def create_preset_trajectory(self, start_x, start_y, target_x, target_y, name):
        """プリセット軌道作成"""
        self.clear_plot()
        
        # マーカー
        self.ax.plot(start_x, start_y, 'ro', markersize=12, label='Tee')
        self.ax.plot(target_x, target_y, 'bo', markersize=10, label='Target')
        
        # 実際の着地点
        dx = target_x - start_x
        dy = target_y - start_y
        extension = 2.5
        end_x = start_x + dx * extension
        end_y = max(0, start_y + dy * extension)
        
        # 軌道計算と描画
        t = np.linspace(0, 1, 80)
        distance = np.sqrt(dx*dx + dy*dy) * extension
        peak_height = max(start_y, target_y) + distance * 0.4
        
        x_traj = start_x + t * (end_x - start_x)
        y_traj = start_y + t * (end_y - start_y) + peak_height * 4 * t * (1 - t)
        
        # 画面内のみ
        visible_mask = (x_traj <= 12) & (y_traj <= 6) & (y_traj >= 0)
        x_vis = x_traj[visible_mask]
        y_vis = y_traj[visible_mask]
        
        if len(x_vis) > 1:
            self.ax.plot(x_vis, y_vis, 'g-', linewidth=4, alpha=0.8, label='Ball Trajectory')
        
        # 影
        shadow_end = min(end_x, 12)
        shadow_y = start_y + (end_y - start_y) * (shadow_end - start_x) / (end_x - start_x)
        if shadow_y <= 6:
            self.ax.plot([start_x, shadow_end], [start_y, shadow_y], 
                       'k-', linewidth=2, alpha=0.6, label='Shadow')
        
        self.ax.legend()
        self.canvas.draw()
        
        self.status.config(text=f"{name}: Lands at ({end_x:.1f}, {end_y:.1f}) - beyond view!")
    
    def standard_shot(self):
        self.create_preset_trajectory(1, 0.5, 8, 3, "Standard Shot")
    
    def high_shot(self):
        self.create_preset_trajectory(2, 1, 10, 4, "High Shot")
    
    def low_shot(self):
        self.create_preset_trajectory(1.5, 0.3, 9, 2, "Low Shot")
    
    def clear_plot(self):
        self.is_drawing = False
        self.reset_plot()
        self.canvas.draw()
        self.status.config(text="Cleared - Ready for new shot")
    
    def run_demo(self):
        """デモ実行"""
        def demo_sequence():
            shots = [
                (1, 0.5, 8, 3, "Standard"),
                (2, 1, 10, 4, "High"),
                (1.5, 0.3, 9, 2, "Low")
            ]
            
            for start_x, start_y, target_x, target_y, name in shots:
                self.status.config(text=f"Demo: {name} Shot")
                self.create_preset_trajectory(start_x, start_y, target_x, target_y, name)
                time.sleep(3)
            
            self.status.config(text="Demo complete!")
        
        thread = threading.Thread(target=demo_sequence)
        thread.daemon = True
        thread.start()
    
    def run(self):
        """実行"""
        try:
            print("Starting Golf GUI application...")
            print("- Use preset buttons for quick shots")
            print("- Or click on plot: start position → target direction")
            print("- Ball flies beyond the visible area!")
            
            self.root.mainloop()
            print("Golf GUI closed")
            
        except Exception as e:
            print(f"GUI error: {e}")
            messagebox.showerror("Error", f"GUI error: {e}")

def main():
    print("=" * 50)
    print("    Golf Trajectory Tool - Working Version")
    print("=" * 50)
    
    try:
        app = WorkingGolfGUI()
        app.run()
        return 0
    except Exception as e:
        print(f"Failed to start: {e}")
        return 1

if __name__ == "__main__":
    exit(main())