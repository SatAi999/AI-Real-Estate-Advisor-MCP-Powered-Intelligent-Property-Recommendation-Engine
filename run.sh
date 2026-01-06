#!/bin/bash

echo "============================================"
echo " Starting AI Real Estate Advisor"
echo "============================================"
echo ""

# Activate virtual environment
if [ ! -f "venv/bin/activate" ]; then
    echo "[ERROR] Virtual environment not found!"
    echo "Please run ./setup.sh first"
    exit 1
fi

source venv/bin/activate

# Check if Ollama is running
echo "Checking Ollama status..."
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo ""
    echo "[WARNING] Ollama doesn't seem to be running!"
    echo ""
    echo "Please start Ollama:"
    echo "  - Open Ollama app, or"
    echo "  - Run: ollama serve"
    echo ""
    read -p "Press Enter to continue anyway..."
fi

echo ""
echo "Starting Streamlit app..."
echo ""
echo "The app will open in your browser at:"
echo "  http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
