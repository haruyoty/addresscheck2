@echo off
title Golf Tool

echo Golf Video Tool Starting...
echo.

REM 絶対パスで確実に移動
cd "C:\Users\ym-no\Documents\コーディング\弾道ツール２"

echo Current folder: %cd%
echo.

REM ファイルが存在するかチェック
if exist golf_video_simple.py (
    echo Found: golf_video_simple.py
    echo Running analysis...
    echo.
    wsl python3 golf_video_simple.py
    
    if errorlevel 0 (
        echo.
        echo SUCCESS! Opening folder...
        start "" "%cd%"
    ) else (
        echo.
        echo Error occurred during analysis
    )
) else (
    echo ERROR: golf_video_simple.py not found!
    echo Files in directory:
    dir *.py
)

echo.
echo Press any key to close...
pause >nul