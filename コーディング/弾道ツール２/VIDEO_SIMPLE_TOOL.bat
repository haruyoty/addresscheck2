@echo off
title Golf Video Analysis Tool

echo ========================================
echo  Golf Video Trajectory Analysis
echo ========================================
echo.
echo This tool will:
echo  - Find golf videos automatically
echo  - Analyze ball trajectories
echo  - Create beautiful trajectory images
echo.

cd /d "%~dp0"

echo Starting analysis...
echo.

wsl python3 golf_video_simple.py

if errorlevel 1 (
    echo.
    echo ERROR: Analysis failed
) else (
    echo.
    echo SUCCESS: Golf trajectories created!
    echo Opening results folder...
    start "" "%cd%"
)

echo.
echo Analysis complete!
pause