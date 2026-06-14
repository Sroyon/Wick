@echo off
title Aroma & Wick — Virtual Sales Assistant
echo ============================================
echo  Aroma & Wick Virtual Sales Assistant
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed. Please install Python 3.11+.
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [1/3] Creating virtual environment...
    python -m venv venv
)

echo [2/3] Installing dependencies...
call venv\Scripts\pip install -q -r requirements.txt

echo [3/3] Starting application...
echo.
echo Application will open in your browser at http://localhost:8501
echo.
call venv\Scripts\streamlit run app\main.py

pause
