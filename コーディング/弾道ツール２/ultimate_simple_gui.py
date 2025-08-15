#!/usr/bin/env python3
"""
Ultimate Simple GUI Test
絶対に動くシンプルGUI
"""

import tkinter as tk
import sys
import time

def main():
    print("Creating simplest possible GUI...")
    
    try:
        # 最小限のウィンドウ
        root = tk.Tk()
        root.title("WSL GUI Test")
        root.geometry("300x200")
        
        # ラベル
        label = tk.Label(root, text="WSLでWindows GUI動作中！", 
                        font=('Arial', 12), fg='blue')
        label.pack(pady=50)
        
        # 自動終了（5秒後）
        def auto_close():
            print("GUI displayed successfully! Auto-closing...")
            root.destroy()
        
        root.after(5000, auto_close)  # 5秒後に自動終了
        
        print("GUI window opening...")
        root.mainloop()
        print("GUI test completed!")
        return True
        
    except Exception as e:
        print(f"GUI failed: {e}")
        return False

if __name__ == "__main__":
    success = main()
    print("SUCCESS!" if success else "FAILED!")
    sys.exit(0 if success else 1)