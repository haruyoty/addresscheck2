@echo off
title Golf Video Tool

echo ========================================
echo  Golf Video Trajectory Tool
echo ========================================
echo.
echo This tool will:
echo  1. Let you select a golf video
echo  2. Analyze the ball trajectory
echo  3. Create beautiful trajectory image
echo.
echo Starting...

cd /d "%~dp0"

echo.
echo Running golf video analyzer...
wsl python3 golf_video_selector.py

if errorlevel 1 (
    echo.
    echo ERROR: Tool failed to run
    echo Check that WSL and Python are working
) else (
    echo.
    echo SUCCESS: Golf trajectory created!
    echo Opening results folder...
    start "" "%cd%"
)

echo.
echo Press any key to close...
pause >nul