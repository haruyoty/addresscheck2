#!/usr/bin/env python3
"""
Minimal Golf Animation Test
最小限のテスト
"""

print("Starting minimal golf animation test...")

try:
    import matplotlib
    matplotlib.use('Agg')  # No GUI backend
    print("✓ Matplotlib imported with Agg backend")
    
    import matplotlib.pyplot as plt
    import numpy as np
    print("✓ Libraries imported successfully")
    
    # Simple plot test
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.set_facecolor('#87CEEB')  # Sky blue
    ax.grid(True, alpha=0.3)
    ax.set_title('Golf Shot Test', fontsize=14)
    print("✓ Figure created")
    
    # Draw trajectory
    start_x, start_y = 1, 0.5
    end_x, end_y = 9, 3
    
    # Simple parabolic curve
    x = np.linspace(start_x, end_x, 50)
    height = 2.0
    y = start_y + (end_y - start_y) * (x - start_x) / (end_x - start_x) + \
        height * 4 * (x - start_x) * (end_x - x) / ((end_x - start_x) ** 2)
    
    # Plot trajectory
    ax.plot(x, y, 'g-', linewidth=4, alpha=0.8, label='Golf Ball Trajectory')
    
    # Plot shadow (ground line)
    ax.plot([start_x, end_x], [start_y, end_y], 'k-', linewidth=2, alpha=0.6, label='Shadow')
    
    # Add markers
    ax.plot(start_x, start_y, 'ro', markersize=8, label='Start (Tee)')
    ax.plot(end_x, end_y, 'bo', markersize=8, label='Target')
    
    ax.legend()
    print("✓ Trajectory plotted")
    
    # Save plot
    filename = 'golf_test.png'
    plt.savefig(filename, dpi=100, bbox_inches='tight')
    print(f"✓ Plot saved as {filename}")
    
    print("\n" + "="*50)
    print("SUCCESS: Basic golf trajectory plot created!")
    print(f"Check the file: {filename}")
    print("="*50)
    
except ImportError as e:
    print(f"✗ Import error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()