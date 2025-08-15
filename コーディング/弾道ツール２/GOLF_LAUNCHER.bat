@echo off
echo ========================================
echo    Golf Trajectory Tool Launcher
echo ========================================

REM Change to script directory
cd /d "%~dp0"
echo Working directory: %cd%

echo.
echo Detecting environment...

REM Try to detect WSL
if exist "C:\Windows\System32\wsl.exe" (
    echo WSL detected, launching...
    python3 golf_windows.py
) else (
    echo Windows native, launching...
    python golf_windows.py
)

echo.
echo Golf Tool finished.
echo Press any key to continue...
pause >nul