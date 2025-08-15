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

REM 正しいディレクトリに移動
cd /d "C:\Users\ym-no\Documents\コーディング\弾道ツール２"

echo Working directory: %cd%
echo.
echo Starting analysis...
echo.

REM WSLでPythonスクリプトを実行
wsl python3 golf_video_simple.py

if errorlevel 1 (
    echo.
    echo ERROR: Analysis failed
    echo Trying alternative method...
    echo.
    wsl python3 "/mnt/c/Users/ym-no/Documents/コーディング/弾道ツール２/golf_video_simple.py"
    if errorlevel 1 (
        echo.
        echo Still failed. Checking files...
        dir golf_video_simple.py
    )
) else (
    echo.
    echo SUCCESS: Golf trajectories created!
    echo Opening results folder...
    start "" "%cd%"
)

echo.
echo Analysis complete!
pause