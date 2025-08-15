#!/usr/bin/env python3
"""
Step 1: Basic tkinter window test
最基本のtkinterウィンドウテスト
"""

import sys
import tkinter as tk
from tkinter import messagebox

def test_basic_window():
    """基本ウィンドウテスト"""
    print("Step 1: Testing basic tkinter window...")
    
    try:
        # ウィンドウ作成
        root = tk.Tk()
        root.title("Golf Tool - Step 1 Test")
        root.geometry("400x300")
        
        # ラベル追加
        label = tk.Label(root, text="Golf Tool Test\nIf you can see this, tkinter works!", 
                        font=('Arial', 14), fg='blue')
        label.pack(expand=True)
        
        # ボタン追加
        def on_success():
            messagebox.showinfo("Success", "Basic GUI works in WSL!")
            root.quit()
        
        def on_close():
            print("Window closed by user")
            root.quit()
        
        button = tk.Button(root, text="Test Success", command=on_success,
                          bg='green', fg='white', font=('Arial', 12))
        button.pack(pady=20)
        
        close_button = tk.Button(root, text="Close", command=on_close,
                                bg='red', fg='white', font=('Arial', 12))
        close_button.pack(pady=10)
        
        # ウィンドウ表示
        print("Opening window... (Click buttons to test)")
        root.protocol("WM_DELETE_WINDOW", on_close)
        root.mainloop()
        
        print("Step 1: Basic tkinter test PASSED")
        return True
        
    except Exception as e:
        print(f"Step 1: Basic tkinter test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_basic_window()
    sys.exit(0 if success else 1)