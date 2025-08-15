@echo off
REM Desktop Setup Guide for Golf Trajectory Tool
REM デスクトップ設定ガイド

title Golf Tool - Desktop Setup

echo.
echo  ================================================
echo   🏌️ Golf Trajectory Tool - Desktop Setup 🏌️
echo  ================================================
echo.
echo   This will set up the Golf Tool on your desktop
echo.
echo   What this does:
echo   • Creates a desktop shortcut
echo   • Sets up one-click golf trajectory creation  
echo   • No technical knowledge required!
echo.
echo  ================================================
echo.

pause

echo   [Step 1] Checking files...
if not exist "Golf_Desktop_App.bat" (
    echo   ❌ Golf_Desktop_App.bat not found!
    echo   Please run this from the correct folder.
    pause
    exit /b 1
)
echo   ✓ Main application found

if not exist "golf_simple_working.py" (
    echo   ❌ golf_simple_working.py not found!
    echo   Please run this from the correct folder.
    pause
    exit /b 1
)
echo   ✓ Golf engine found

echo.
echo   [Step 2] Creating desktop shortcut...

REM PowerShellでショートカット作成
powershell -ExecutionPolicy Bypass -File "Create_Desktop_Shortcut.ps1"

echo.
echo   [Step 3] Testing the application...
echo   → Running a quick test...

REM テスト実行
call "Golf_Desktop_App.bat"

echo.
echo  ================================================
echo   ✅ SETUP COMPLETE! ✅
echo  ================================================
echo.
echo   🎯 How to use your new Golf Tool:
echo.
echo   1. Go to your Desktop
echo   2. Double-click "Golf Trajectory Tool"
echo   3. Wait a few seconds
echo   4. Beautiful golf images will be created!
echo.
echo   📁 Output: 3 PNG files with golf trajectories
echo   🏌️ Features: Realistic ball flight beyond view
echo.
echo   The tool is now ready for use!
echo.
pause