@echo off
title Test Python

echo Testing Python in WSL...
cd /d "%~dp0"

echo Current directory: %cd%
echo.

echo Testing basic Python...
wsl python3 -c "print('Python works!')"

echo.
echo Testing golf script...
wsl python3 golf_simple_working.py

echo.
echo Test complete!
pause