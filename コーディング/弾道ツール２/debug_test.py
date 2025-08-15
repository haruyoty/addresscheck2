#!/usr/bin/env python3
"""
Debug Test for WSL Environment
WSL環境デバッグテスト
"""

import sys
import os

print("=== Debug Test Starting ===")
print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")
print(f"Platform: {sys.platform}")

# Step 1: Basic matplotlib import
print("\n--- Step 1: Testing matplotlib import ---")
try:
    import matplotlib
    print(f"✓ matplotlib imported: {matplotlib.__version__}")
    print(f"Current backend: {matplotlib.get_backend()}")
    
    # Force Agg backend BEFORE importing pyplot
    matplotlib.use('Agg', force=True)
    print(f"✓ Forced backend to: {matplotlib.get_backend()}")
    
except Exception as e:
    print(f"✗ matplotlib import failed: {e}")
    sys.exit(1)

# Step 2: Import pyplot
print("\n--- Step 2: Testing pyplot import ---")
try:
    import matplotlib.pyplot as plt
    print("✓ pyplot imported successfully")
except Exception as e:
    print(f"✗ pyplot import failed: {e}")
    sys.exit(1)

# Step 3: Basic plot creation
print("\n--- Step 3: Testing plot creation ---")
try:
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot([1, 2, 3], [1, 4, 2], 'r-')
    ax.set_title('Test Plot')
    print("✓ Basic plot created")
except Exception as e:
    print(f"✗ Plot creation failed: {e}")
    sys.exit(1)

# Step 4: Save plot
print("\n--- Step 4: Testing plot save ---")
try:
    filename = 'debug_test_plot.png'
    plt.savefig(filename, dpi=100)
    plt.close()
    
    # Check if file was created
    if os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"✓ Plot saved successfully: {filename} ({file_size} bytes)")
    else:
        print("✗ Plot file was not created")
        sys.exit(1)
        
except Exception as e:
    print(f"✗ Plot save failed: {e}")
    sys.exit(1)

# Step 5: Create simple golf trajectory
print("\n--- Step 5: Testing simple golf trajectory ---")
try:
    import numpy as np
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_facecolor('#87CEEB')
    ax.grid(True, alpha=0.3)
    ax.set_title('Simple Golf Trajectory')
    
    # Simple trajectory
    x = np.linspace(1, 9, 50)
    y = 0.5 + 2.5 * np.sin(np.pi * (x - 1) / 8)
    
    ax.plot(x, y, 'g-', linewidth=4, label='Ball trajectory')
    ax.plot([1, 9], [0.5, 2.5], 'k--', linewidth=2, alpha=0.6, label='Shadow')
    ax.plot(1, 0.5, 'ro', markersize=10, label='Start')
    ax.plot(8, 3, 'bo', markersize=8, label='Target')
    ax.legend()
    
    golf_filename = 'debug_golf_trajectory.png'
    plt.savefig(golf_filename, dpi=100, bbox_inches='tight')
    plt.close()
    
    if os.path.exists(golf_filename):
        file_size = os.path.getsize(golf_filename)
        print(f"✓ Golf trajectory saved: {golf_filename} ({file_size} bytes)")
    else:
        print("✗ Golf trajectory file was not created")
        sys.exit(1)
        
except Exception as e:
    print(f"✗ Golf trajectory creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n=== ALL TESTS PASSED! ===")
print("Your WSL environment can create golf trajectory plots.")
print("Files created:")
print(f"- {filename}")
print(f"- {golf_filename}")
print("=" * 40)