@echo off
echo ============================================
echo  Starting AI Real Estate Advisor
echo ============================================
echo.

:: Activate virtual environment
if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

:: Check if Ollama is running
echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] Ollama doesn't seem to be running!
    echo.
    echo Please start Ollama:
    echo   - Open Ollama app, or
    echo   - Run: ollama serve
    echo.
    echo Press any key to continue anyway...
    pause >nul
)

echo.
echo Starting Streamlit app...
echo.
echo The app will open in your browser at:
echo   http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run app.py
