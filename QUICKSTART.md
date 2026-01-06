# 🚀 Quick Start Guide

## Prerequisites

1. **Python 3.9+** installed
2. **Ollama** installed and running
3. **llama3.1** model pulled in Ollama

---

## Installation (Windows)

```bash
# 1. Run setup script
setup.bat

# 2. Start the application
run.bat
```

## Installation (Mac/Linux)

```bash
# Make scripts executable
chmod +x setup.sh run.sh

# 1. Run setup script
./setup.sh

# 2. Start the application
./run.sh
```

---

## Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Pull LLaMA model
ollama pull llama3.1

# Start Ollama (in separate terminal)
ollama serve

# Run the app
streamlit run app.py
```

---

## Troubleshooting

### "Ollama connection failed"
- Make sure Ollama is running: `ollama serve`
- Check if model is pulled: `ollama list`
- If needed: `ollama pull llama3.1`

### "No module named 'mcp'"
- Make sure you activated virtual environment
- Reinstall: `pip install -r requirements.txt`

### "Properties file not found"
- Make sure `data/properties.csv` exists
- Check file path in `config.py`

---

## Testing

```bash
# Activate virtual environment first

# Test MCP Server
python tests/test_mcp.py

# Test LLM Integration
python tests/test_llm.py
```

---

## Usage Tips

1. **Choose Your Mode**: Select Tenant or Investor mode in sidebar
2. **Set Budget**: Use slider to define your budget range
3. **Pick Amenities**: Multi-select must-have features
4. **Click Search**: Let AI analyze and recommend
5. **Review Results**: Check AI reasoning, scores, and comparisons

---

## What Makes This Special

- ✅ **3-Layer Architecture** (MCP → LLM → UI)
- ✅ **Local-First** (No API costs, privacy-focused)
- ✅ **Transparent AI** (See WHY properties are recommended)
- ✅ **Production Patterns** (Modular, testable, scalable)
- ✅ **Real Advisory** (Not just filters, actual intelligence)

---

## For Recruiters/VCs

This project demonstrates:

1. **AI System Architecture** - Proper separation of concerns
2. **LLM Orchestration** - Using LLM as reasoning engine
3. **MCP Integration** - Structured tool interfaces
4. **Product Thinking** - User-focused, not tech-focused
5. **Code Quality** - Production-ready patterns

Time to build: ~15 min setup + demo
Complexity: Production-grade PropTech system
Value: Shows AI engineering maturity

---

Built with ❤️ for intelligent property decisions
