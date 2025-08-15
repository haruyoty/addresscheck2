@echo off
chcp 65001 >nul
cls

echo ========================================
echo  Golf Trajectory Tool
echo ========================================
echo.
echo Starting Golf Tool...
echo.

cd /d "%~dp0"

echo Checking WSL...
where wsl >nul 2>&1
if errorlevel 1 (
    echo ERROR: WSL not found
    pause
    exit /b 1
)

echo WSL found. Running golf tool...
echo.

wsl python3 golf_simple_working.py

if errorlevel 1 (
    echo.
    echo ERROR: Golf tool failed
) else (
    echo.
    echo SUCCESS: Golf images created!
    echo Opening folder...
    start "" "%cd%"
)

echo.
echo Press any key to close...
pause >nul