#!/usr/bin/env python3
"""
Golf Trajectory Tool - Windows Direct Launch Version
Windowsで直接起動可能なゴルフ弾道ツール
"""

import sys
import os

# 環境検出
def detect_environment():
    """実行環境を検出"""
    if os.name == 'nt':
        return 'windows'
    elif 'microsoft' in os.uname().release.lower():
        return 'wsl'
    else:
        return 'linux'

# 環境に応じてmatplotlibバックエンドを設定
ENV = detect_environment()
print(f"Environment detected: {ENV}")

import matplotlib
if ENV == 'windows':
    matplotlib.use('TkAgg')  # Windows標準
    GUI_AVAILABLE = True
elif ENV == 'wsl':
    try:
        # WSLgテスト
        import tkinter as tk
        test_root = tk.Tk()
        test_root.withdraw()
        test_root.destroy()
        matplotlib.use('TkAgg')  # WSLg対応
        GUI_AVAILABLE = True
        print("WSLg GUI available")
    except:
        matplotlib.use('Agg')  # フォールバック
        GUI_AVAILABLE = False
        print("GUI not available, using image output")
else:
    matplotlib.use('Agg')
    GUI_AVAILABLE = False

import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time

class UniversalGolfTool:
    def __init__(self):
        self.gui_mode = GUI_AVAILABLE
        
        if self.gui_mode:
            print("Starting GUI mode...")
            self.setup_gui()
        else:
            print("Starting command-line mode...")
            self.run_cli_mode()
    
    def setup_gui(self):
        """GUI設定"""
        self.root = tk.Tk()
        self.root.title("Golf Trajectory Tool - Universal Version")
        self.root.geometry("800x600")
        
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # タイトル
        title_label = ttk.Label(main_frame, text="🏌️ Golf Trajectory Tool", 
                               font=('Arial', 18, 'bold'))
        title_label.pack(pady=15)
        
        # 環境情報
        env_label = ttk.Label(main_frame, text=f"Running on: {ENV.upper()}", 
                             font=('Arial', 10), foreground='blue')
        env_label.pack()
        
        # ボタンフレーム
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        # プリセットボタン
        buttons = [
            ("Standard Shot", lambda: self.create_shot(1, 0.5, 8, 3, "Standard"), 'green'),
            ("High Shot", lambda: self.create_shot(2, 1, 10, 4, "High"), 'blue'),
            ("Low Shot", lambda: self.create_shot(1.5, 0.3, 9, 2, "Low"), 'red'),
            ("All Shots", self.create_all_shots, 'purple')
        ]
        
        for i, (text, command, color) in enumerate(buttons):
            btn = tk.Button(button_frame, text=text, command=command,
                           font=('Arial', 12), width=12, height=2,
                           bg=color, fg='white', relief='raised', bd=3)
            btn.grid(row=i//2, column=i%2, padx=10, pady=5)
        
        # ステータスフレーム
        status_frame = ttk.LabelFrame(main_frame, text="Status")
        status_frame.pack(fill=tk.X, pady=20)
        
        self.status_text = tk.Text(status_frame, height=8, wrap=tk.WORD, font=('Courier', 10))
        scrollbar = ttk.Scrollbar(status_frame, command=self.status_text.yview)
        self.status_text.config(yscrollcommand=scrollbar.set)
        
        self.status_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 初期メッセージ
        self.log("Golf Tool ready!")
        self.log(f"Environment: {ENV}")
        self.log("Click buttons to create golf shots")
        
    def log(self, message):
        """ステータスログ"""
        if self.gui_mode:
            timestamp = time.strftime("%H:%M:%S")
            self.status_text.insert(tk.END, f"[{timestamp}] {message}\n")
            self.status_text.see(tk.END)
            self.root.update_idletasks()
        else:
            print(message)
    
    def create_shot(self, start_x, start_y, target_x, target_y, shot_name):
        """ショット作成"""
        def create_in_thread():
            try:
                self.log(f"Creating {shot_name} shot...")
                
                # 実際の着地点（画面外）
                dx = target_x - start_x
                dy = target_y - start_y
                extension = 2.5
                end_x = start_x + dx * extension
                end_y = max(0, start_y + dy * extension)
                
                self.log(f"Start: ({start_x}, {start_y}) → Target: ({target_x}, {target_y})")
                self.log(f"Ball lands at: ({end_x:.1f}, {end_y:.1f}) - beyond view")
                
                # プロット作成
                fig, ax = plt.subplots(figsize=(10, 6))
                ax.set_xlim(0, 12)
                ax.set_ylim(0, 6)
                ax.set_facecolor('#87CEEB')
                ax.grid(True, alpha=0.3)
                ax.set_title(f'{shot_name} Golf Shot', fontsize=16)
                ax.set_xlabel('Distance')
                ax.set_ylabel('Height')
                
                # 軌道計算
                t = np.linspace(0, 1, 80)
                distance = np.sqrt(dx*dx + dy*dy) * extension
                peak_height = max(start_y, target_y) + distance * 0.4
                
                # ベジェ曲線近似
                x_traj = start_x + t * (end_x - start_x)
                y_traj = (start_y + t * (end_y - start_y) + 
                         peak_height * 4 * t * (1 - t))
                
                # 画面内のみ表示
                visible_mask = (x_traj <= 12) & (y_traj <= 6) & (y_traj >= 0)
                x_vis = x_traj[visible_mask]
                y_vis = y_traj[visible_mask]
                
                # 描画
                if len(x_vis) > 1:
                    # グラデーション太さ
                    colors = {'Standard': 'green', 'High': 'blue', 'Low': 'red'}
                    color = colors.get(shot_name, 'green')
                    
                    for i in range(len(x_vis)-1):
                        progress = i / (len(x_vis)-1)
                        width = 6 * (1 - progress) + 2 * progress
                        ax.plot([x_vis[i], x_vis[i+1]], [y_vis[i], y_vis[i+1]], 
                               color=color, linewidth=width, alpha=0.8)
                
                # 影と マーカー
                shadow_end = min(end_x, 12)
                shadow_y = start_y + (end_y - start_y) * (shadow_end - start_x) / (end_x - start_x)
                if shadow_y <= 6:
                    ax.plot([start_x, shadow_end], [start_y, shadow_y], 
                           'k--', linewidth=2, alpha=0.7, label='Ground Shadow')
                
                ax.plot(start_x, start_y, 'ro', markersize=12, label='Tee')
                ax.plot(target_x, target_y, 'bo', markersize=10, label='Target')
                ax.legend()
                
                # 保存
                filename = f'golf_{shot_name.lower()}_shot.png'
                plt.savefig(filename, dpi=120, bbox_inches='tight')
                plt.close()
                
                if os.path.exists(filename):
                    file_size = os.path.getsize(filename)
                    self.log(f"✓ Saved: {filename} ({file_size:,} bytes)")
                else:
                    self.log("✗ Failed to save file")
                
            except Exception as e:
                self.log(f"Error: {e}")
        
        # 別スレッドで実行
        thread = threading.Thread(target=create_in_thread)
        thread.daemon = True
        thread.start()
    
    def create_all_shots(self):
        """全ショット作成"""
        shots = [
            (1, 0.5, 8, 3, "Standard"),
            (2, 1, 10, 4, "High"),
            (1.5, 0.3, 9, 2, "Low")
        ]
        
        def create_all():
            for start_x, start_y, target_x, target_y, name in shots:
                self.create_shot(start_x, start_y, target_x, target_y, name)
                time.sleep(1)  # 1秒間隔
            
            self.log("All shots completed!")
        
        thread = threading.Thread(target=create_all)
        thread.daemon = True
        thread.start()
    
    def run_cli_mode(self):
        """コマンドラインモード実行"""
        print("=" * 50)
        print("  Golf Trajectory Tool - CLI Mode")
        print("=" * 50)
        
        shots = [
            (1, 0.5, 8, 3, "Standard"),
            (2, 1, 10, 4, "High"),
            (1.5, 0.3, 9, 2, "Low")
        ]
        
        for start_x, start_y, target_x, target_y, name in shots:
            print(f"\nCreating {name} shot...")
            # ここでは簡単にメッセージのみ
            dx = target_x - start_x
            dy = target_y - start_y
            end_x = start_x + dx * 2.5
            end_y = start_y + dy * 2.5
            print(f"Start: ({start_x}, {start_y}) → Lands: ({end_x:.1f}, {end_y:.1f})")
        
        print("\nCLI mode completed!")
    
    def run(self):
        """実行"""
        if self.gui_mode:
            try:
                self.root.mainloop()
            except Exception as e:
                print(f"GUI error: {e}")
        else:
            print("CLI mode finished")

def main():
    print("=" * 60)
    print("  Golf Trajectory Tool - Universal Version")
    print("=" * 60)
    
    try:
        app = UniversalGolfTool()
        app.run()
        return 0
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())