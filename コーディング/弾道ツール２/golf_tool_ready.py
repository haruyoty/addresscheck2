#!/usr/bin/env python3
"""
Golf Tool - 即座に起動可能版
"""

print("🏌️ Golf Trajectory Tool Starting...")

# 基本ライブラリテスト
try:
    import tkinter as tk
    print("✓ tkinter loaded")
except:
    print("❌ tkinter failed")
    exit(1)

try:
    import matplotlib
    matplotlib.use('TkAgg')
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    print("✓ matplotlib loaded")
except:
    print("❌ matplotlib failed")
    exit(1)

import numpy as np
import time

class SimpleGolfTool:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Golf Tool - Ready to Use!")
        self.root.geometry("800x600")
        
        self.setup()
    
    def setup(self):
        # メインレイアウト
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # タイトル
        title = tk.Label(main_frame, text="🏌️ Golf Trajectory Tool", 
                        font=('Arial', 18, 'bold'), fg='blue')
        title.pack(pady=10)
        
        # ボタンエリア
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Standard Shot", font=('Arial', 12),
                 bg='green', fg='white', width=15,
                 command=self.standard_shot).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="High Shot", font=('Arial', 12),
                 bg='blue', fg='white', width=15,
                 command=self.high_shot).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="Low Shot", font=('Arial', 12),
                 bg='red', fg='white', width=15,
                 command=self.low_shot).pack(side=tk.LEFT, padx=10)
        
        # プロットエリア
        plot_frame = tk.LabelFrame(main_frame, text="Golf Course", font=('Arial', 12))
        plot_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        self.fig, self.ax = plt.subplots(figsize=(8, 5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ステータス
        self.status = tk.Label(main_frame, text="Ready! Click a button to see golf shots.", 
                              font=('Arial', 12), fg='green')
        self.status.pack(pady=10)
        
        # 初期プロット
        self.reset_plot()
    
    def reset_plot(self):
        self.ax.clear()
        self.ax.set_xlim(0, 12)
        self.ax.set_ylim(0, 6)
        self.ax.set_facecolor('#87CEEB')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Golf Course - Ball flies beyond view!', fontsize=14)
        self.ax.set_xlabel('Distance')
        self.ax.set_ylabel('Height')
        self.canvas.draw()
    
    def create_shot(self, start_x, start_y, target_x, target_y, shot_name, color):
        """ショット作成"""
        self.reset_plot()
        
        # 実際の着地点（画面外）
        dx = target_x - start_x
        dy = target_y - start_y
        extension = 2.5
        end_x = start_x + dx * extension
        end_y = max(0, start_y + dy * extension)
        
        # 軌道計算
        t = np.linspace(0, 1, 60)
        distance = np.sqrt(dx*dx + dy*dy) * extension
        peak_height = max(start_y, target_y) + distance * 0.4
        
        # 簡単な放物線
        x_traj = start_x + t * (end_x - start_x)
        y_traj = start_y + t * (end_y - start_y) + peak_height * 4 * t * (1 - t)
        
        # 画面内のみ表示
        visible_mask = (x_traj <= 12) & (y_traj <= 6) & (y_traj >= 0)
        x_vis = x_traj[visible_mask]
        y_vis = y_traj[visible_mask]
        
        # 描画
        if len(x_vis) > 1:
            self.ax.plot(x_vis, y_vis, color=color, linewidth=5, alpha=0.8, label='Ball Trajectory')
        
        # 影
        shadow_end = min(end_x, 12)
        shadow_y = start_y + (end_y - start_y) * (shadow_end - start_x) / (end_x - start_x)
        if shadow_y <= 6:
            self.ax.plot([start_x, shadow_end], [start_y, shadow_y], 
                       'k--', linewidth=3, alpha=0.7, label='Ground Shadow')
        
        # マーカー
        self.ax.plot(start_x, start_y, 'ro', markersize=15, label='Tee Position')
        self.ax.plot(target_x, target_y, 'bo', markersize=12, label='Target Direction')
        
        self.ax.legend(fontsize=10)
        self.ax.set_title(f'{shot_name} - Ball lands at ({end_x:.1f}, {end_y:.1f})', fontsize=14)
        self.canvas.draw()
        
        self.status.config(text=f"{shot_name} complete! Ball flies beyond visible area.")
    
    def standard_shot(self):
        self.create_shot(1, 0.5, 8, 3, "Standard Shot", 'green')
    
    def high_shot(self):
        self.create_shot(2, 1, 10, 4, "High Shot", 'blue')
    
    def low_shot(self):
        self.create_shot(1.5, 0.3, 9, 2, "Low Shot", 'red')
    
    def run(self):
        """実行"""
        print("✓ Golf Tool GUI ready")
        print("✓ Click buttons to see golf shots")
        print("✓ Ball trajectories extend beyond view")
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.mainloop()
    
    def on_close(self):
        print("Golf Tool closing...")
        self.root.destroy()

def main():
    try:
        print("Creating Golf Tool...")
        app = SimpleGolfTool()
        app.run()
        print("Golf Tool finished.")
        return 0
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit(main())