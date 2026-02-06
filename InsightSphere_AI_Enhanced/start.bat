@echo off
REM InsightSphere AI - Quick Start Script for Windows

echo =========================================
echo.🛰️  InsightSphere AI - Quick Start
echo =========================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python not found. Please install Python 3.9+
    pause
    exit /b 1
)
echo ✅ Python detected
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ℹ️  Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo ✅ Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip --quiet
echo ✅ Pip upgraded
echo.

REM Install requirements
echo Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ❌ Error installing dependencies
    echo Try running: pip install -r requirements.txt
    pause
    exit /b 1
)
echo ✅ All dependencies installed successfully
echo.

REM Create .env file
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo ✅ .env file created
    echo ⚠️  Remember to configure your API keys in .env
) else (
    echo ℹ️  .env file already exists
)
echo.

REM Create directories
echo Creating directories...
if not exist "data" mkdir data
if not exist "logs" mkdir logs
if not exist "assets\screenshots" mkdir assets\screenshots
echo ✅ Directories created
echo.

REM Start application
echo =========================================
echo 🚀 Starting InsightSphere AI...
echo =========================================
echo.
echo The application will open in your browser at:
echo 👉 http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.
echo =========================================
echo.

streamlit run app.py

REM Deactivate on exit
call venv\Scripts\deactivate.bat
pause
