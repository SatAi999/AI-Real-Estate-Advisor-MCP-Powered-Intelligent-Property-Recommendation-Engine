@echo off
echo ============================================
echo  AI Real Estate Advisor - Quick Setup
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://python.org
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/5] Upgrading pip...
python -m pip install --upgrade pip

echo [4/5] Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [5/5] Checking Ollama...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] Ollama is not installed!
    echo.
    echo Please install Ollama to use local LLaMA:
    echo   1. Download from: https://ollama.com/download
    echo   2. Install Ollama
    echo   3. Run: ollama pull llama3.1
    echo.
) else (
    echo [OK] Ollama is installed
    echo.
    echo Checking for llama3.1 model...
    ollama list | findstr llama3.1 >nul 2>&1
    if %errorlevel% neq 0 (
        echo [INFO] Pulling llama3.1 model (this may take a few minutes)...
        ollama pull llama3.1
    ) else (
        echo [OK] llama3.1 model is ready
    )
)

echo.
echo ============================================
echo  Setup Complete!
echo ============================================
echo.
echo Next steps:
echo   1. Make sure Ollama is running
echo   2. Run: run.bat
echo.
echo Or manually:
echo   1. venv\Scripts\activate
echo   2. streamlit run app.py
echo.
pause
