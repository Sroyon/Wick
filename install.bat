@echo off
title Aroma & Wick — Setup
echo ============================================
echo  Aroma & Wick — Virtual Sales Assistant
echo  Setup
echo ============================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed.
    echo Please install Python 3.11+ from https://python.org
    pause
    exit /b 1
)

python -c "import sys; exit(0 if sys.version_info >= (3,11) else 1)" >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python 3.11+ is required.
    python --version
    pause
    exit /b 1
)

REM Create virtual environment
if not exist "venv" (
    echo [1/3] Creating virtual environment...
    python -m venv venv
) else (
    echo [1/3] Virtual environment already exists.
)

REM Install dependencies
echo [2/3] Installing dependencies...
call venv\Scripts\pip install -q -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Dependency installation failed.
    pause
    exit /b 1
)

echo [3/3] Setup complete!
echo.
echo ============================================
echo  To start the application, run:
echo      run.bat
echo.
echo  Or manually:
echo      venv\Scripts\streamlit run app\main.py
echo.
echo  The app will open at http://localhost:8501
echo ============================================
echo.
pause
