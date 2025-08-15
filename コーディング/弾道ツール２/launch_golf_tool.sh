#!/bin/bash
# Golf Tool Launcher
echo "Starting Golf Trajectory Tool..."

# 環境チェック
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 not found"
    exit 1
fi

# ディスプレイチェック
if [ -z "$DISPLAY" ]; then
    echo "Warning: DISPLAY not set, GUI may not work"
fi

# ディレクトリ移動
cd "$(dirname "$0")"

# ツール実行
echo "Launching GUI version..."
python3 golf_tool_final_working.py

echo "Golf Tool finished"
