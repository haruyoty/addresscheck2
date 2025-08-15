@echo off
REM Golf Trajectory Tool - Desktop Application
REM デスクトップから起動可能なゴルフ弾道ツール

title Golf Trajectory Tool

REM ウィンドウサイズ設定
mode con: cols=80 lines=25

echo.
echo  ========================================
echo   🏌️ Golf Trajectory Tool 🏌️
echo  ========================================
echo.
echo   Starting Golf Ball Trajectory Creator...
echo.

REM このバッチファイルの場所を取得
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

echo   Working Directory: %cd%
echo.

REM WSL確認とPython実行
echo   [1/3] Checking WSL environment...
where wsl >nul 2>&1
if errorlevel 1 (
    echo   ❌ WSL not found! Please install WSL.
    echo.
    goto :error
)
echo   ✓ WSL available

echo.
echo   [2/3] Starting Golf Tool...
echo   → This will create beautiful golf trajectory images
echo   → Images will be saved in this folder
echo.

REM WSLでPythonスクリプトを実行
wsl python3 "%cd%/golf_simple_working.py"

REM 結果確認
if errorlevel 1 (
    echo.
    echo   ❌ Golf Tool failed to run
    goto :error
) else (
    echo.
    echo   [3/3] Opening results folder...
    start "" "%cd%"
    
    echo.
    echo  ========================================
    echo   ✅ Golf Tool Completed Successfully! ✅
    echo  ========================================
    echo.
    echo   📁 Check the opened folder for images:
    echo      • golf_standard_shot.png
    echo      • golf_high_shot.png  
    echo      • golf_low_shot.png
    echo.
    echo   🎯 Each image shows:
    echo      • Red circle = Tee position
    echo      • Blue circle = Target direction
    echo      • Green/Red/Blue line = Ball trajectory
    echo      • Yellow box = Actual landing coordinates
    echo.
)

goto :end

:error
echo.
echo  ========================================
echo   ❌ Error Occurred
echo  ========================================
echo.
echo   Please check:
echo   • WSL is installed and working
echo   • Python3 is available in WSL
echo   • Files are in correct location
echo.

:end
echo   Press any key to close this window...
pause >nul