@echo off
title Golf Tool

echo Golf Trajectory Tool Starting...
cd /d "%~dp0"

wsl python3 golf_simple_working.py

echo.
echo Golf Tool Complete!
start "" "%cd%"
pause