#!/usr/bin/env python3
"""
Simple GUI Golf Tool - WSL to Windows
シンプルなGUIゴルフツール
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class SimpleGolfGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Golf Trajectory Tool")
        self.root.geometry("800x600")
        
        # 変数
        self.shots = []
        self.current_shot = 0
        
        self.setup_gui()
        
    def setup_gui(self):
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # コントロールフレーム
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))
        
        ttk.Button(control_frame, text="Create Standard Shot", 
                  command=lambda: self.create_shot(1, 0.5, 8, 3)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Create High Shot", 
                  command=lambda: self.create_shot(2, 1, 10, 4)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Create Low Shot", 
                  command=lambda: self.create_shot(1.5, 0.3, 9, 2)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Clear", 
                  command=self.clear_plot).pack(side=tk.LEFT, padx=5)
        
        # プロットフレーム
        self.plot_frame = ttk.Frame(main_frame)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)
        
        # 初期プロット作成
        self.create_initial_plot()
        
    def create_initial_plot(self):
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_facecolor('#87CEEB')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Shot Trajectories', fontsize=14)
        
        # Canvas
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def create_shot(self, start_x, start_y, target_x, target_y):
        """ゴルフショット作成"""
        # 実際の着地点（画面外）
        dx = target_x - start_x
        dy = target_y - start_y
        extension = 2.5
        end_x = start_x + dx * extension
        end_y = start_y + dy * extension
        
        # ベジェ曲線で軌道計算
        t = np.linspace(0, 1, 100)
        distance = np.sqrt(dx*dx + dy*dy)
        peak_height = max(start_y, target_y) + distance * 0.8
        
        # 制御点
        p0 = np.array([start_x, start_y])
        p1 = np.array([start_x + dx*0.3, peak_height*0.7])
        p2 = np.array([end_x - dx*0.3, peak_height])
        p3 = np.array([end_x, end_y])
        
        # ベジェ曲線
        traj_x = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
        traj_y = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
        
        # 画面内の部分のみ
        visible_mask = (traj_x >= 0) & (traj_x <= 12) & (traj_y >= 0) & (traj_y <= 6)
        vis_x = traj_x[visible_mask]
        vis_y = traj_y[visible_mask]
        
        # プロット
        colors = ['green', 'blue', 'red', 'orange', 'purple']
        color = colors[len(self.shots) % len(colors)]
        
        if len(vis_x) > 1:
            self.ax.plot(vis_x, vis_y, color=color, linewidth=4, alpha=0.8, 
                        label=f'Shot {len(self.shots)+1}')
        
        # 影
        shadow_x = np.linspace(start_x, min(end_x, 12), 50)
        shadow_y = start_y + (end_y - start_y) * (shadow_x - start_x) / (end_x - start_x)
        shadow_mask = (shadow_y >= 0) & (shadow_y <= 6)
        self.ax.plot(shadow_x[shadow_mask], shadow_y[shadow_mask], 'k--', linewidth=2, alpha=0.6)
        
        # マーカー
        self.ax.plot(start_x, start_y, 'ro', markersize=10)
        self.ax.plot(target_x, target_y, 'bo', markersize=8)
        
        self.ax.legend()
        self.canvas.draw()
        
        # ショット情報保存
        self.shots.append({
            'start': (start_x, start_y),
            'target': (target_x, target_y),
            'end': (end_x, end_y)
        })
        
        # 結果表示
        messagebox.showinfo("Shot Created", 
                           f"Shot {len(self.shots)} created!\n"
                           f"Start: ({start_x}, {start_y})\n"
                           f"Target: ({target_x}, {target_y})\n"
                           f"Lands: ({end_x:.1f}, {end_y:.1f}) - Beyond view!")
        
    def clear_plot(self):
        """プロットクリア"""
        self.ax.clear()
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_facecolor('#87CEEB')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Shot Trajectories', fontsize=14)
        self.canvas.draw()
        self.shots = []
        
    def run(self):
        print("Starting Simple Golf GUI...")
        print("Use the buttons to create different golf shots!")
        self.root.mainloop()


def main():
    try:
        app = SimpleGolfGUI()
        app.run()
    except Exception as e:
        print(f"Error: {e}")
        # フォールバック：コマンドライン版
        print("\nGUI failed, creating sample shots as images...")
        
        # matplotlib使用してサンプル作成
        matplotlib.use('Agg')
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 6)
        ax.set_facecolor('#87CEEB')
        ax.grid(True, alpha=0.3)
        ax.set_title('Golf Shot Trajectories - Sample')
        
        # サンプルショット
        shots = [(1, 0.5, 8, 3), (2, 1, 10, 4), (1.5, 0.3, 9, 2)]
        colors = ['green', 'blue', 'red']
        
        for i, (sx, sy, tx, ty) in enumerate(shots):
            # 軌道計算
            dx, dy = tx - sx, ty - sy
            ex, ey = sx + dx * 2.5, sy + dy * 2.5
            
            t = np.linspace(0, 1, 100)
            peak = max(sy, ty) + np.sqrt(dx*dx + dy*dy) * 0.8
            
            traj_x = sx + t * (ex - sx) + 4 * t * (1-t) * (tx - sx)
            traj_y = sy + t * (ey - sy) + peak * 4 * t * (1-t)
            
            mask = (traj_x <= 12) & (traj_y <= 6)
            ax.plot(traj_x[mask], traj_y[mask], colors[i], linewidth=4, 
                   label=f'Shot {i+1}', alpha=0.8)
            
            # マーカー
            ax.plot(sx, sy, 'ro', markersize=10)
            ax.plot(tx, ty, 'bo', markersize=8)
        
        ax.legend()
        plt.savefig('golf_shots_sample.png', dpi=120, bbox_inches='tight')
        print("Sample created: golf_shots_sample.png")


if __name__ == "__main__":
    main()