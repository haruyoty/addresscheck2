#!/usr/bin/env python3
"""
Video Trajectory Tool - 動画に弾道を描画するツール
動画を読み込み、その上に弾道線を描画して保存します
"""

import matplotlib
matplotlib.use('TkAgg')

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import cv2
import numpy as np
import os
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading


class VideoTrajectoryTool:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Video Trajectory Tool - 動画弾道描画ツール")
        self.root.geometry("1200x800")
        
        # 変数初期化
        self.video_path = None
        self.cap = None
        self.current_frame = None
        self.frame_count = 0
        self.fps = 30
        self.total_frames = 0
        self.current_frame_index = 0
        
        # 弾道データ
        self.start_point = None
        self.target_point = None
        self.trajectory_points = []
        
        # GUI要素
        self.video_frame = None
        self.canvas = None
        self.video_canvas = None
        
        self.setup_gui()
        
    def setup_gui(self):
        """GUI要素のセットアップ"""
        # メインフレーム
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # タイトル
        title_label = ttk.Label(main_frame, text="Video Trajectory Tool", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # コントロールパネル
        control_frame = ttk.LabelFrame(main_frame, text="Controls")
        control_frame.pack(fill=tk.X, pady=5)
        
        # ボタンフレーム1
        button_frame1 = ttk.Frame(control_frame)
        button_frame1.pack(fill=tk.X, padx=10, pady=5)
        
        self.load_video_btn = ttk.Button(button_frame1, text="動画を選択", command=self.load_video)
        self.load_video_btn.pack(side=tk.LEFT, padx=5)
        
        self.prev_frame_btn = ttk.Button(button_frame1, text="前のフレーム", command=self.prev_frame, state=tk.DISABLED)
        self.prev_frame_btn.pack(side=tk.LEFT, padx=5)
        
        self.next_frame_btn = ttk.Button(button_frame1, text="次のフレーム", command=self.next_frame, state=tk.DISABLED)
        self.next_frame_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_trajectory_btn = ttk.Button(button_frame1, text="弾道クリア", command=self.clear_trajectory, state=tk.DISABLED)
        self.clear_trajectory_btn.pack(side=tk.LEFT, padx=5)
        
        # ボタンフレーム2
        button_frame2 = ttk.Frame(control_frame)
        button_frame2.pack(fill=tk.X, padx=10, pady=5)
        
        self.save_frame_btn = ttk.Button(button_frame2, text="現在フレームを保存", command=self.save_current_frame, state=tk.DISABLED)
        self.save_frame_btn.pack(side=tk.LEFT, padx=5)
        
        self.save_video_btn = ttk.Button(button_frame2, text="弾道付き動画を保存", command=self.save_video_with_trajectory, state=tk.DISABLED)
        self.save_video_btn.pack(side=tk.LEFT, padx=5)
        
        # フレーム情報
        info_frame = ttk.Frame(control_frame)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.frame_info_label = ttk.Label(info_frame, text="動画が読み込まれていません")
        self.frame_info_label.pack(side=tk.LEFT)
        
        # ステータス
        self.status_label = ttk.Label(control_frame, text="動画を選択してください", foreground="blue")
        self.status_label.pack(pady=5)
        
        # 動画表示エリア
        video_frame = ttk.LabelFrame(main_frame, text="動画表示 (クリックで弾道の開始点と終了点を設定)")
        video_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 動画キャンバス
        self.video_canvas = tk.Canvas(video_frame, bg='black')
        self.video_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.video_canvas.bind("<Button-1>", self.on_video_click)
        
    def load_video(self):
        """動画ファイルを読み込み"""
        file_path = filedialog.askopenfilename(
            title="動画ファイルを選択",
            filetypes=[
                ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv"),
                ("MP4 files", "*.mp4"),
                ("AVI files", "*.avi"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # 既存の動画を閉じる
                if self.cap:
                    self.cap.release()
                
                # 新しい動画を開く
                self.cap = cv2.VideoCapture(file_path)
                if not self.cap.isOpened():
                    messagebox.showerror("エラー", "動画ファイルを開けませんでした。")
                    return
                
                self.video_path = file_path
                self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
                self.fps = self.cap.get(cv2.CAP_PROP_FPS)
                self.current_frame_index = 0
                
                # 最初のフレームを表示
                self.display_current_frame()
                
                # ボタンを有効化
                self.prev_frame_btn.config(state=tk.NORMAL)
                self.next_frame_btn.config(state=tk.NORMAL)
                self.clear_trajectory_btn.config(state=tk.NORMAL)
                self.save_frame_btn.config(state=tk.NORMAL)
                
                # 状態更新
                filename = os.path.basename(file_path)
                self.status_label.config(text=f"動画読み込み完了: {filename}")
                self.update_frame_info()
                
                print(f"動画読み込み完了: {filename}")
                print(f"フレーム数: {self.total_frames}, FPS: {self.fps:.2f}")
                
            except Exception as e:
                messagebox.showerror("エラー", f"動画の読み込みに失敗しました: {e}")
                
    def display_current_frame(self):
        """現在のフレームを表示"""
        if not self.cap:
            return
            
        # フレームを読み込み
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.current_frame_index)
        ret, frame = self.cap.read()
        
        if not ret:
            return
            
        self.current_frame = frame.copy()
        
        # 弾道を描画
        if self.start_point and self.target_point:
            self.draw_trajectory_on_frame()
        
        # フレームをキャンバスサイズに合わせて調整
        self.display_frame_on_canvas(self.current_frame)
        
        # フレーム情報を更新
        self.update_frame_info()
        
    def display_frame_on_canvas(self, frame):
        """フレームをキャンバスに表示"""
        if frame is None:
            return
            
        # キャンバスサイズを取得
        canvas_width = self.video_canvas.winfo_width()
        canvas_height = self.video_canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            # キャンバスがまだ初期化されていない場合は少し待つ
            self.root.after(100, lambda: self.display_frame_on_canvas(frame))
            return
        
        # フレームをRGBに変換
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # アスペクト比を保ちながらリサイズ
        frame_height, frame_width = frame.shape[:2]
        scale = min(canvas_width / frame_width, canvas_height / frame_height)
        
        new_width = int(frame_width * scale)
        new_height = int(frame_height * scale)
        
        # リサイズ
        resized_frame = cv2.resize(frame_rgb, (new_width, new_height))
        
        # PILイメージに変換
        pil_image = Image.fromarray(resized_frame)
        self.photo = ImageTk.PhotoImage(pil_image)
        
        # キャンバスをクリアして画像を表示
        self.video_canvas.delete("all")
        
        # 中央に配置
        x = (canvas_width - new_width) // 2
        y = (canvas_height - new_height) // 2
        
        self.video_canvas.create_image(x, y, anchor=tk.NW, image=self.photo)
        
        # 表示サイズを記録（クリック座標変換用）
        self.display_scale = scale
        self.display_offset_x = x
        self.display_offset_y = y
        self.display_width = new_width
        self.display_height = new_height
        
    def on_video_click(self, event):
        """動画キャンバスクリック処理"""
        if not self.current_frame is None:
            # 表示座標を元の動画座標に変換
            x = (event.x - self.display_offset_x) / self.display_scale
            y = (event.y - self.display_offset_y) / self.display_scale
            
            # 画像範囲内かチェック
            frame_height, frame_width = self.current_frame.shape[:2]
            if 0 <= x <= frame_width and 0 <= y <= frame_height:
                if not self.start_point:
                    # スタート点設定
                    self.start_point = (int(x), int(y))
                    self.status_label.config(text="スタート点設定完了。ターゲット点をクリックしてください。")
                    print(f"スタート点: {self.start_point}")
                    
                elif not self.target_point:
                    # ターゲット点設定
                    self.target_point = (int(x), int(y))
                    self.status_label.config(text="ターゲット点設定完了。弾道が描画されました。")
                    print(f"ターゲット点: {self.target_point}")
                    
                    # 弾道計算
                    self.calculate_trajectory()
                    self.save_video_btn.config(state=tk.NORMAL)
                    
                else:
                    # 既に両方設定済みの場合は再設定
                    self.start_point = (int(x), int(y))
                    self.target_point = None
                    self.trajectory_points = []
                    self.status_label.config(text="スタート点を再設定しました。ターゲット点をクリックしてください。")
                    print(f"スタート点を再設定: {self.start_point}")
                
                # フレーム再表示
                self.display_current_frame()
                
    def calculate_trajectory(self):
        """弾道計算（ベジェ曲線）"""
        if not self.start_point or not self.target_point:
            return
            
        # ベジェ曲線の制御点を計算
        p0 = np.array(self.start_point)
        p3 = np.array(self.target_point)
        
        # 距離と高さを計算
        distance = np.linalg.norm(p3 - p0)
        height_offset = distance * 0.3  # 弾道の高さ係数
        
        # 制御点
        mid_x = (p0[0] + p3[0]) / 2
        mid_y = min(p0[1], p3[1]) - height_offset  # 上に弧を描く
        
        p1 = np.array([p0[0] + (mid_x - p0[0]) * 0.3, mid_y * 0.7])
        p2 = np.array([p3[0] - (p3[0] - mid_x) * 0.3, mid_y * 0.9])
        
        # ベジェ曲線点を生成
        t_values = np.linspace(0, 1, 50)
        self.trajectory_points = []
        
        for t in t_values:
            point = ((1-t)**3 * p0 + 3*(1-t)**2*t * p1 + 
                    3*(1-t)*t**2 * p2 + t**3 * p3)
            self.trajectory_points.append((int(point[0]), int(point[1])))
            
        print(f"弾道計算完了: {len(self.trajectory_points)}点")
        
    def draw_trajectory_on_frame(self):
        """フレームに弾道を描画"""
        if not self.trajectory_points:
            return
            
        # スタートとターゲットマーカー
        if self.start_point:
            cv2.circle(self.current_frame, self.start_point, 8, (0, 0, 255), -1)  # 赤い円
            cv2.circle(self.current_frame, self.start_point, 12, (255, 255, 255), 2)  # 白い縁
            
        if self.target_point:
            cv2.circle(self.current_frame, self.target_point, 8, (255, 0, 0), -1)  # 青い円
            cv2.circle(self.current_frame, self.target_point, 12, (255, 255, 255), 2)  # 白い縁
        
        # 弾道線を描画
        for i in range(len(self.trajectory_points) - 1):
            pt1 = self.trajectory_points[i]
            pt2 = self.trajectory_points[i + 1]
            
            # 進行に応じて線の太さと色を変化
            progress = i / (len(self.trajectory_points) - 1)
            thickness = int(8 - 6 * progress) + 1  # 8→2
            
            # グリーンの弾道線
            cv2.line(self.current_frame, pt1, pt2, (0, 255, 0), thickness)
            
        # 影（地面投影）線も描画
        cv2.line(self.current_frame, self.start_point, self.target_point, 
                (100, 100, 100), 3)
                
    def prev_frame(self):
        """前のフレームに移動"""
        if self.current_frame_index > 0:
            self.current_frame_index -= 1
            self.display_current_frame()
            
    def next_frame(self):
        """次のフレームに移動"""
        if self.current_frame_index < self.total_frames - 1:
            self.current_frame_index += 1
            self.display_current_frame()
            
    def clear_trajectory(self):
        """弾道データをクリア"""
        self.start_point = None
        self.target_point = None
        self.trajectory_points = []
        self.save_video_btn.config(state=tk.DISABLED)
        self.display_current_frame()
        self.status_label.config(text="弾道データをクリアしました。")
        
    def update_frame_info(self):
        """フレーム情報を更新"""
        if self.cap:
            time_sec = self.current_frame_index / self.fps
            self.frame_info_label.config(
                text=f"フレーム: {self.current_frame_index + 1}/{self.total_frames} | 時間: {time_sec:.2f}秒"
            )
            
    def save_current_frame(self):
        """現在のフレームを画像として保存"""
        if self.current_frame is None:
            return
            
        file_path = filedialog.asksaveasfilename(
            title="フレームを保存",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                # OpenCVのBGR→RGB変換して保存
                frame_rgb = cv2.cvtColor(self.current_frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(frame_rgb)
                pil_image.save(file_path)
                messagebox.showinfo("完了", f"フレームを保存しました:\n{file_path}")
            except Exception as e:
                messagebox.showerror("エラー", f"保存に失敗しました: {e}")
                
    def save_video_with_trajectory(self):
        """弾道付きの動画を保存"""
        if not self.trajectory_points:
            messagebox.showwarning("警告", "弾道データがありません。先にスタート点とターゲット点を設定してください。")
            return
            
        file_path = filedialog.asksaveasfilename(
            title="弾道付き動画を保存",
            defaultextension=".mp4",
            filetypes=[("MP4 files", "*.mp4"), ("AVI files", "*.avi")]
        )
        
        if file_path:
            self.status_label.config(text="動画を保存中...")
            self.root.update()
            
            # 別スレッドで保存処理
            thread = threading.Thread(target=self._save_video_worker, args=(file_path,))
            thread.daemon = True
            thread.start()
            
    def _save_video_worker(self, output_path):
        """動画保存のワーカー関数"""
        try:
            # 元動画の情報取得
            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            # 出力動画設定
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, self.fps, (width, height))
            
            # 全フレームを処理
            for frame_idx in range(self.total_frames):
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
                ret, frame = self.cap.read()
                
                if not ret:
                    break
                    
                # このフレームの作業用コピー
                work_frame = frame.copy()
                
                # 弾道を描画
                self.draw_trajectory_on_work_frame(work_frame)
                
                # フレームを出力
                out.write(work_frame)
                
                # プログレス更新（UIスレッドで）
                progress = (frame_idx + 1) / self.total_frames * 100
                self.root.after(0, lambda p=progress: 
                               self.status_label.config(text=f"動画保存中... {p:.1f}%"))
                
            # 保存完了
            out.release()
            
            # UI更新
            self.root.after(0, lambda: messagebox.showinfo("完了", f"動画を保存しました:\n{output_path}"))
            self.root.after(0, lambda: self.status_label.config(text="動画保存完了"))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("エラー", f"動画保存に失敗しました: {e}"))
            self.root.after(0, lambda: self.status_label.config(text="動画保存失敗"))
            
    def draw_trajectory_on_work_frame(self, frame):
        """作業用フレームに弾道を描画"""
        if not self.trajectory_points:
            return
            
        # スタートとターゲットマーカー
        if self.start_point:
            cv2.circle(frame, self.start_point, 8, (0, 0, 255), -1)  # 赤い円
            cv2.circle(frame, self.start_point, 12, (255, 255, 255), 2)  # 白い縁
            
        if self.target_point:
            cv2.circle(frame, self.target_point, 8, (255, 0, 0), -1)  # 青い円
            cv2.circle(frame, self.target_point, 12, (255, 255, 255), 2)  # 白い縁
        
        # 弾道線を描画
        for i in range(len(self.trajectory_points) - 1):
            pt1 = self.trajectory_points[i]
            pt2 = self.trajectory_points[i + 1]
            
            # 進行に応じて線の太さを変化
            progress = i / (len(self.trajectory_points) - 1)
            thickness = int(8 - 6 * progress) + 1  # 8→2
            
            # グリーンの弾道線
            cv2.line(frame, pt1, pt2, (0, 255, 0), thickness)
            
        # 影（地面投影）線も描画
        cv2.line(frame, self.start_point, self.target_point, (100, 100, 100), 3)
        
    def run(self):
        """メインループ実行"""
        try:
            print("Video Trajectory Tool を開始します...")
            print("使用方法:")
            print("1. '動画を選択' で動画ファイルを読み込み")
            print("2. 動画上でクリックしてスタート点とターゲット点を設定")
            print("3. '現在フレームを保存' で静止画保存")
            print("4. '弾道付き動画を保存' で動画全体に弾道を描画して保存")
            
            self.root.mainloop()
            
        except KeyboardInterrupt:
            print("プログラムが中断されました")
        except Exception as e:
            print(f"エラーが発生しました: {e}")
            import traceback
            traceback.print_exc()
        finally:
            if self.cap:
                self.cap.release()
                
    def __del__(self):
        """デストラクタ"""
        if self.cap:
            self.cap.release()


def main():
    print("=" * 60)
    print("    Video Trajectory Tool - 動画弾道描画ツール")
    print("=" * 60)
    
    try:
        app = VideoTrajectoryTool()
        app.run()
    except Exception as e:
        print(f"アプリケーションの起動に失敗しました: {e}")
        import traceback
        traceback.print_exc()
        return 1
        
    return 0


if __name__ == "__main__":
    exit(main())