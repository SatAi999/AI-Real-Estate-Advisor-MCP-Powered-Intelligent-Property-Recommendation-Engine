#!/bin/bash

echo "============================================"
echo " AI Real Estate Advisor - Quick Setup"
echo "============================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.9+ from https://python.org"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
python3 -m venv venv

echo "[2/5] Activating virtual environment..."
source venv/bin/activate

echo "[3/5] Upgrading pip..."
pip install --upgrade pip

echo "[4/5] Installing dependencies..."
pip install -r requirements.txt

echo "[5/5] Checking Ollama..."
if ! command -v ollama &> /dev/null; then
    echo ""
    echo "[WARNING] Ollama is not installed!"
    echo ""
    echo "Please install Ollama to use local LLaMA:"
    echo "  Mac: brew install ollama"
    echo "  Linux: curl -fsSL https://ollama.com/install.sh | sh"
    echo ""
    echo "Then run: ollama pull llama3.1"
    echo ""
else
    echo "[OK] Ollama is installed"
    echo ""
    echo "Checking for llama3.1 model..."
    if ! ollama list | grep -q llama3.1; then
        echo "[INFO] Pulling llama3.1 model (this may take a few minutes)..."
        ollama pull llama3.1
    else
        echo "[OK] llama3.1 model is ready"
    fi
fi

echo ""
echo "============================================"
echo " Setup Complete!"
echo "============================================"
echo ""
echo "Next steps:"
echo "  1. Make sure Ollama is running"
echo "  2. Run: ./run.sh"
echo ""
echo "Or manually:"
echo "  1. source venv/bin/activate"
echo "  2. streamlit run app.py"
echo ""
