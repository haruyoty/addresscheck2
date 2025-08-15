#!/usr/bin/env python3

print("Golf trajectory tool starting...")

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    print("Libraries loaded OK")
    
    # 固定パラメータで1枚の画像を作成
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.set_facecolor('#87CEEB')
    ax.grid(True)
    ax.set_title('Golf Shot Animation Frame')
    
    # 始点と方向
    start = [1, 0.5]
    direction = [8, 3]
    
    # 弾道（簡単な放物線）
    x = np.linspace(start[0], 10, 50)
    y = start[1] + (direction[1] - start[1]) * (x - start[0]) / (direction[0] - start[0]) + \
        2 * np.sin(np.pi * (x - start[0]) / (direction[0] - start[0]))
    
    # 描画
    ax.plot(x, y, 'g-', linewidth=4, label='Ball trajectory')
    ax.plot([start[0], direction[0]], [start[1], direction[1]], 'k--', linewidth=2, label='Shadow')
    ax.plot(start[0], start[1], 'ro', markersize=10, label='Start')
    ax.plot(direction[0], direction[1], 'bo', markersize=8, label='Direction')
    ax.legend()
    
    plt.savefig('simple_golf.png', dpi=100)
    plt.close()
    
    print("SUCCESS: Created simple_golf.png")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()