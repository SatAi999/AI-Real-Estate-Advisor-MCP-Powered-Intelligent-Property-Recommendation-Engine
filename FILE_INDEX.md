# 📁 Complete File Index & Navigation

## Project Root

```
AI_Real_Estate_Advisor/
├── 📖 START_HERE.md              ← 👈 START HERE! 2-minute guide
├── 📖 README.md                  ← Project overview & features
├── 📖 QUICKSTART.md              ← Setup instructions
├── 📖 ARCHITECTURE.md            ← Technical deep dive
├── 📖 DEMO.md                    ← Presentation guide
├── 📖 PROJECT_OVERVIEW.md        ← Complete deliverables
├── 📖 FILE_INDEX.md              ← This file
│
├── ⚙️ config.py                  ← Central configuration
├── 🎨 app.py                     ← Main Streamlit application
├── 📋 requirements.txt           ← Python dependencies
├── 🚫 .gitignore                 ← Git ignore rules
│
├── 🪟 setup.bat                  ← Windows setup script
├── 🐧 setup.sh                   ← Mac/Linux setup script
├── 🪟 run.bat                    ← Windows runner
├── 🐧 run.sh                     ← Mac/Linux runner
│
├── 📊 data/
│   └── properties.csv            ← 60 realistic properties
│
├── 🔧 mcp_server/
│   ├── __init__.py
│   ├── server.py                 ← MCP server implementation
│   ├── tools.py                  ← 4 core tools (get, filter, score, compare)
│   └── data_loader.py            ← CSV loading & caching
│
├── 🧠 llm/
│   ├── __init__.py
│   ├── reasoning.py              ← LLaMA reasoning engine
│   └── prompts.py                ← Structured prompt templates
│
├── 🛠️ utils/
│   ├── __init__.py
│   ├── scoring.py                ← Scoring algorithms & helpers
│   └── visualization.py          ← Reusable UI components
│
└── 🧪 tests/
    ├── test_mcp.py               ← MCP tool tests
    └── test_llm.py               ← LLM integration tests
```

---

## 📖 Documentation Files (Read These)

| File | Purpose | Time | Priority |
|------|---------|------|----------|
| **START_HERE.md** | Quick 2-minute guide | 2 min | ⭐⭐⭐⭐⭐ |
| **README.md** | Overview & features | 5 min | ⭐⭐⭐⭐ |
| **QUICKSTART.md** | Setup & troubleshooting | 3 min | ⭐⭐⭐⭐ |
| **DEMO.md** | Presentation guide | 10 min | ⭐⭐⭐⭐ |
| **ARCHITECTURE.md** | Technical details | 15 min | ⭐⭐⭐ |
| **PROJECT_OVERVIEW.md** | Complete deliverables | 5 min | ⭐⭐⭐ |
| **FILE_INDEX.md** | Navigation guide | 3 min | ⭐⭐ |

---

## 💻 Core Application Files

### Main Entry Point
- **app.py** (512 lines)
  - Streamlit UI implementation
  - User input handling
  - Property display
  - AI reasoning interface
  - **Start here for UI changes**

### Configuration
- **config.py** (62 lines)
  - All settings in one place
  - File paths
  - MCP/LLM config
  - UI constants
  - **Modify this for customization**

---

## 🔧 MCP Server Layer

### mcp_server/server.py (89 lines)
**Purpose:** Main MCP server implementation

**Key Components:**
- `MCPServer` class
- `call_tool()` method
- `get_server()` singleton
- Tool registration

**When to edit:** Adding new tools, changing server behavior

---

### mcp_server/tools.py (311 lines)
**Purpose:** 4 core MCP tools

**Tools Implemented:**
1. `get_all_properties()` - Fetch all properties
2. `filter_properties()` - Smart filtering by criteria
3. `score_properties()` - Multi-criteria scoring
4. `compare_properties()` - Side-by-side comparison

**When to edit:** Changing scoring logic, adding filters, new tools

---

### mcp_server/data_loader.py (73 lines)
**Purpose:** CSV data management

**Key Features:**
- Data caching
- Validation
- Structured access

**When to edit:** Changing data source, adding data validation

---

## 🧠 LLM Reasoning Layer

### llm/reasoning.py (213 lines)
**Purpose:** Local LLaMA integration

**Key Methods:**
- `generate_response()` - Core LLM call
- `recommend_property()` - Property recommendation
- `compare_properties_analysis()` - Comparison logic
- `explain_scores()` - Score explanations
- `generate_decision_summary()` - Final summary

**When to edit:** Changing LLM behavior, response format, reasoning logic

---

### llm/prompts.py (168 lines)
**Purpose:** Structured prompt templates

**Prompts:**
- Property recommendation
- Comparison analysis
- Score explanation
- Trade-off analysis
- System prompt (persona)

**When to edit:** Improving AI responses, changing advisor style

---

## 🛠️ Utilities Layer

### utils/scoring.py (121 lines)
**Purpose:** Scoring algorithms & helpers

**Functions:**
- `format_price()` - Indian price formatting
- `calculate_price_per_sqft()` - Efficiency metric
- `get_score_color()` - Color coding
- `get_score_badge()` - Score labels
- `get_property_highlights()` - Key features
- `calculate_value_score()` - Value analysis

**When to edit:** Changing scoring formulas, adding metrics

---

### utils/visualization.py (239 lines)
**Purpose:** Reusable UI components

**Components:**
- `render_property_card()` - Property display
- `render_comparison_table()` - Side-by-side view
- `render_score_chart()` - Visual scoring
- `render_ai_reasoning_box()` - AI explanation display
- `render_stat_card()` - Metric cards

**When to edit:** Improving UI, adding visualizations

---

## 📊 Data Files

### data/properties.csv (60 rows)
**Purpose:** Property dataset

**Columns:**
- property_id
- city
- locality
- price
- area_sqft
- bedrooms
- bathrooms
- amenities
- property_type
- furnishing
- proximity_score

**When to edit:** Adding properties, updating data

---

## 🧪 Test Files

### tests/test_mcp.py (112 lines)
**Purpose:** Test MCP tools

**Tests:**
1. get_all_properties
2. filter_properties
3. score_properties
4. compare_properties

**Run:** `python tests/test_mcp.py`

---

### tests/test_llm.py (116 lines)
**Purpose:** Test LLM integration

**Tests:**
1. Basic LLM response
2. Property recommendation
3. Comparison analysis
4. Decision summary

**Run:** `python tests/test_llm.py`

---

## 🚀 Setup & Run Scripts

### Windows
- **setup.bat** - Automated setup (venv + deps + Ollama check)
- **run.bat** - Launch application

### Mac/Linux
- **setup.sh** - Automated setup (venv + deps + Ollama check)
- **run.sh** - Launch application

---

## 📦 Dependencies (requirements.txt)

### Core Framework
- `streamlit==1.31.0` - UI framework
- `pandas==2.2.0` - Data manipulation
- `numpy==1.26.3` - Numerical operations

### MCP & LLM
- `mcp==0.9.0` - Model Context Protocol
- `ollama==0.1.6` - Local LLM integration

### Visualization
- `plotly==5.18.0` - Interactive charts
- `altair==5.2.0` - Declarative viz

### Utilities
- `streamlit-extras==0.3.6` - UI enhancements
- `python-dotenv==1.0.1` - Environment management
- `pydantic==2.6.0` - Data validation

---

## 🎯 Quick Reference: Where to Edit What

### To Change UI
→ **app.py** (main interface)
→ **utils/visualization.py** (components)

### To Change Scoring
→ **mcp_server/tools.py** (`score_properties` method)
→ **utils/scoring.py** (helper functions)

### To Change AI Responses
→ **llm/prompts.py** (prompt templates)
→ **llm/reasoning.py** (reasoning logic)

### To Add Properties
→ **data/properties.csv** (add rows)

### To Change Settings
→ **config.py** (all configuration)

### To Add New Tool
→ **mcp_server/tools.py** (add method to `PropertyTools`)
→ **mcp_server/server.py** (register in `get_available_tools()`)

---

## 📈 File Statistics

| Category | Files | Lines of Code |
|----------|-------|---------------|
| Application | 1 | ~512 |
| MCP Server | 4 | ~473 |
| LLM Layer | 3 | ~381 |
| Utils | 3 | ~360 |
| Tests | 2 | ~228 |
| Config | 1 | ~62 |
| Documentation | 7 | ~1,500 |
| **Total** | **21** | **~3,516** |

---

## 🔍 Code Quality Indicators

✅ **Modular** - 21 files, clear separation  
✅ **Documented** - 7 comprehensive guides  
✅ **Tested** - 2 test suites  
✅ **Configured** - Centralized settings  
✅ **Type-Hinted** - Throughout codebase  
✅ **Error-Handled** - Graceful failures  
✅ **Logged** - Debug-ready  

---

## 🎓 Learning Path

### Beginner (Understanding the System)
1. Read **START_HERE.md**
2. Run the app
3. Read **README.md**
4. Explore **app.py**

### Intermediate (Understanding Architecture)
1. Read **ARCHITECTURE.md**
2. Study **mcp_server/tools.py**
3. Study **llm/reasoning.py**
4. Run tests

### Advanced (Customization)
1. Modify scoring in **mcp_server/tools.py**
2. Enhance prompts in **llm/prompts.py**
3. Add visualizations in **utils/visualization.py**
4. Create new tools in **mcp_server/tools.py**

---

## 💡 Pro Tips

### Fast Navigation
- **Ctrl+P** (VS Code) - Quick file search
- **Ctrl+F** - Search within file
- **Ctrl+Shift+F** - Search across all files

### Key Files to Master
1. **app.py** - Understand user flow
2. **mcp_server/tools.py** - Understand data layer
3. **llm/prompts.py** - Understand AI reasoning

### Debug Mode
- Check **terminal output** for errors
- Look at **logs** for MCP/LLM calls
- Use **Streamlit inspector** (bottom right)

---

## 🚀 You're Now Oriented!

You know:
- ✅ Where every file is
- ✅ What each file does
- ✅ When to edit which file
- ✅ How to navigate the codebase

**Ready to build, customize, or demo!** 🎯

---

*This index is your map. Use it. Reference it. Build something amazing.* ✨
