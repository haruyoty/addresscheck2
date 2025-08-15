#!/usr/bin/env python3
"""
Windows Golf Launcher - WSL to Windows Bridge
WSLからWindows GUIを起動するランチャー
"""

import os
import sys
import subprocess

def check_display():
    """ディスプレイ環境をチェック"""
    display = os.environ.get('DISPLAY')
    print(f"DISPLAY environment: {display}")
    return display is not None

def test_tkinter():
    """tkinterテスト"""
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # ウィンドウを隠す
        root.destroy()
        print("✓ tkinter test passed")
        return True
    except Exception as e:
        print(f"✗ tkinter test failed: {e}")
        return False

def create_sample_golf_gui():
    """サンプルGUIを作成"""
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox
        import matplotlib
        matplotlib.use('TkAgg')
        import matplotlib.pyplot as plt
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        import numpy as np
        
        class GolfApp:
            def __init__(self):
                self.root = tk.Tk()
                self.root.title("Golf Trajectory Tool - Windows")
                self.root.geometry("900x700")
                
                # メインフレーム
                main_frame = ttk.Frame(self.root)
                main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
                
                # 説明ラベル
                ttk.Label(main_frame, text="Golf Trajectory Visualizer", 
                         font=('Arial', 16, 'bold')).pack(pady=10)
                
                # ボタンフレーム
                button_frame = ttk.Frame(main_frame)
                button_frame.pack(fill=tk.X, pady=10)
                
                ttk.Button(button_frame, text="Standard Shot", 
                          command=self.standard_shot).pack(side=tk.LEFT, padx=5)
                ttk.Button(button_frame, text="High Shot", 
                          command=self.high_shot).pack(side=tk.LEFT, padx=5)
                ttk.Button(button_frame, text="Low Shot", 
                          command=self.low_shot).pack(side=tk.LEFT, padx=5)
                ttk.Button(button_frame, text="Clear", 
                          command=self.clear).pack(side=tk.LEFT, padx=5)
                ttk.Button(button_frame, text="Save PNG", 
                          command=self.save_png).pack(side=tk.LEFT, padx=5)
                
                # プロットエリア
                self.setup_plot(main_frame)
                
                # ステータス
                self.status = ttk.Label(main_frame, text="Ready - Click buttons to create golf shots!")
                self.status.pack(side=tk.BOTTOM, pady=5)
                
            def setup_plot(self, parent):
                self.fig, self.ax = plt.subplots(figsize=(10, 6))
                self.reset_plot()
                
                self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
                self.canvas.draw()
                self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)
                
            def reset_plot(self):
                self.ax.clear()
                self.ax.set_xlim(0, 12)
                self.ax.set_ylim(0, 6)
                self.ax.set_aspect('equal')
                self.ax.set_facecolor('#87CEEB')
                self.ax.grid(True, alpha=0.3)
                self.ax.set_title('Golf Course - Ball flies beyond visible area!', fontsize=14)
                
            def create_trajectory(self, start_x, start_y, target_x, target_y, color, label):
                # 実際の着地点（画面外）
                dx = target_x - start_x
                dy = target_y - start_y
                extension = 2.5
                end_x = start_x + dx * extension
                end_y = max(0, start_y + dy * extension)
                
                # ベジェ曲線
                t = np.linspace(0, 1, 100)
                peak_height = max(start_y, target_y) + np.sqrt(dx*dx + dy*dy) * 0.8
                
                # 簡単な放物線で代用
                x = np.linspace(start_x, min(end_x, 12), 80)
                progress = (x - start_x) / (end_x - start_x)
                y = start_y + (end_y - start_y) * progress + peak_height * 4 * progress * (1 - progress)
                
                # 画面内のみ
                visible_mask = (y >= 0) & (y <= 6) & (x <= 12)
                x_vis = x[visible_mask]
                y_vis = y[visible_mask]
                
                if len(x_vis) > 1:
                    # グラデーション太さ
                    for i in range(len(x_vis)-1):
                        prog = i / (len(x_vis)-1)
                        width = 6 * (1 - prog) + 1.5 * prog
                        self.ax.plot([x_vis[i], x_vis[i+1]], [y_vis[i], y_vis[i+1]], 
                                   color=color, linewidth=width, alpha=0.8)
                
                # 影
                shadow_end = min(end_x, 12)
                shadow_y = start_y + (end_y - start_y) * (shadow_end - start_x) / (end_x - start_x)
                if shadow_y <= 6:
                    self.ax.plot([start_x, shadow_end], [start_y, shadow_y], 
                               'k-', linewidth=2, alpha=0.6)
                
                # マーカー
                self.ax.plot(start_x, start_y, 'ro', markersize=12, label='Tee' if label == 'Shot 1' else '')
                self.ax.plot(target_x, target_y, 'bo', markersize=10, label='Target' if label == 'Shot 1' else '')
                
                # ラベル追加
                self.ax.text(start_x, start_y + 0.3, label, ha='center', fontsize=10, weight='bold')
                
                self.status.config(text=f"{label} created! Lands at ({end_x:.1f}, {end_y:.1f}) - beyond view")
                
            def standard_shot(self):
                self.create_trajectory(1, 0.5, 8, 3, 'green', 'Standard')
                self.canvas.draw()
                
            def high_shot(self):
                self.create_trajectory(2, 1, 10, 4, 'blue', 'High')
                self.canvas.draw()
                
            def low_shot(self):
                self.create_trajectory(1.5, 0.3, 9, 2, 'red', 'Low')
                self.canvas.draw()
                
            def clear(self):
                self.reset_plot()
                self.canvas.draw()
                self.status.config(text="Cleared - Ready for new shots!")
                
            def save_png(self):
                filename = 'golf_shots_gui.png'
                self.fig.savefig(filename, dpi=150, bbox_inches='tight')
                messagebox.showinfo("Saved", f"Image saved as {filename}")
                
            def run(self):
                self.root.mainloop()
        
        app = GolfApp()
        app.run()
        
    except Exception as e:
        print(f"GUI creation failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

def main():
    print("=" * 60)
    print("    Golf Trajectory Tool - Windows Launcher")
    print("=" * 60)
    
    # 環境チェック
    if not check_display():
        print("Warning: No DISPLAY environment variable set")
    
    if not test_tkinter():
        print("Error: tkinter not available")
        return 1
    
    print("Starting Windows GUI...")
    
    try:
        success = create_sample_golf_gui()
        if success:
            print("GUI closed successfully")
        else:
            print("GUI failed to start properly")
            return 1
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())