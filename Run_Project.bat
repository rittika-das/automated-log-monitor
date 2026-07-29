@echo off
title Cybersecurity SOC Monitor & Automation Simulation
color 0A
cls
echo ============================================================
echo   🚀 LAUNCHING CYBERSECURITY PORTFOLIO PROJECT...
echo ============================================================
echo.
echo Checking for Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERROR: Python is not installed or not added to your system PATH.
    echo Please install Python from python.org before running.
    pause
    exit
)

echo ✅ Python found! Initializing automated security system...
echo.
timeout /t 2 >nul
python log_monitor.py
if %errorlevel% neq 0 (
    echo.
    echo 📌 Trying alternative launcher shortcut...
    py log_monitor.py
)
echo.
echo ============================================================
echo   Execution Finished safely.
echo ============================================================
pause
