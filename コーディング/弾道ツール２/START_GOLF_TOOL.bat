@echo off
echo ======================================
echo    Golf Trajectory Tool Launcher
echo ======================================

cd /d "%~dp0"
echo Current directory: %cd%

echo.
echo Starting Golf Tool...
echo (GUI window will open in Windows)

python3 golf_tool_ready.py

echo.
echo Golf Tool finished.
pause