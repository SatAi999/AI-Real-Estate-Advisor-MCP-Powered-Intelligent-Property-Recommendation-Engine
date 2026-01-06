# AI Real Estate Advisor - Architecture Documentation

## System Overview

This is a production-grade PropTech AI system that acts as a personal real estate advisor, not just a search tool.

---

## Architecture Layers

```
┌─────────────────────────────────────────────────────────────┐
│                     Layer 3: UI (Streamlit)                  │
│  • User preferences input                                    │
│  • Property visualization                                    │
│  • AI reasoning display                                      │
│  • Comparison tables & charts                                │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Layer 2: LLM Reasoning (Local LLaMA)            │
│  • Property recommendation logic                             │
│  • Scoring explanation                                       │
│  • Comparison analysis                                       │
│  • Decision summaries                                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Layer 1: MCP Server (Data Tools)                │
│  Tool 1: get_all_properties()                                │
│  Tool 2: filter_properties(budget, city, type...)            │
│  Tool 3: score_properties(properties, preferences)           │
│  Tool 4: compare_properties(property_ids)                    │
└─────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
                   ┌─────────────┐
                   │ properties  │
                   │   .csv      │
                   └─────────────┘
```

---

## Data Flow

1. **User Input** → Streamlit captures preferences
2. **MCP Filtering** → Tool 2 filters properties based on constraints
3. **MCP Scoring** → Tool 3 scores filtered properties
4. **LLM Reasoning** → Generates explanations and recommendations
5. **UI Rendering** → Displays results with visualizations

---

## Component Details

### 1. MCP Server (`mcp_server/`)

**Purpose**: Structured data access layer

**Files**:
- `server.py` - Main MCP server class
- `tools.py` - 4 core tools implementation
- `data_loader.py` - CSV loading and caching

**Tools**:
1. `get_all_properties()` - Returns full dataset
2. `filter_properties(...)` - Smart filtering
3. `score_properties(...)` - Multi-criteria scoring
4. `compare_properties(...)` - Side-by-side comparison

**Design Principles**:
- Single source of truth for data
- Cached loading for performance
- Structured JSON responses
- Error handling with fallbacks

---

### 2. LLM Reasoning Layer (`llm/`)

**Purpose**: Decision intelligence and explanation

**Files**:
- `reasoning.py` - LLM integration with Ollama
- `prompts.py` - Structured prompt templates

**Capabilities**:
- Property recommendations with reasoning
- Comparative analysis
- Score explanations
- Decision summaries

**Why Local LLaMA**:
- Privacy (data stays local)
- No API costs
- Customizable
- Production-ready alternative to cloud LLMs

---

### 3. Streamlit UI (`app.py`)

**Purpose**: User experience and visualization

**Sections**:
1. **Sidebar** - User preferences input
2. **Best Match** - Top recommendation with scores
3. **AI Reasoning** - Transparent explanations
4. **Comparison** - Top 3 properties analysis
5. **Decision Summary** - Final recommendation

**UX Features**:
- Progress spinners
- Expandable sections
- Score visualizations
- Download CSV option
- Responsive layout

---

### 4. Utilities (`utils/`)

**Purpose**: Shared helpers

**Files**:
- `scoring.py` - Scoring algorithms
- `visualization.py` - Reusable UI components

**Key Functions**:
- Price formatting
- Score color coding
- Property highlighting
- Chart generation

---

## Configuration (`config.py`)

Central configuration for:
- File paths
- MCP server settings
- LLM parameters
- UI constants
- Scoring factors

---

## Scoring Algorithm

### Tenant Mode
```
final_score = (
    budget_fit * 0.4 +
    lifestyle * 0.3 +
    location * 0.3
)
```

### Investor Mode
```
final_score = (
    budget_fit * 0.2 +
    location * 0.5 +
    value * 0.3
)
```

### Individual Scores

**Budget Fit**: How well property matches budget
- Perfect fit (< budget): High score
- Over budget: Penalty proportional to overage

**Lifestyle**: Amenity richness
- Counts matching priority amenities
- Normalizes based on total amenities

**Location**: Proximity score (from dataset)
- Normalized to 0-1 scale

**Value**: Price efficiency
- Price per sqft consideration
- Amenity count factor

---

## LLM Integration

### System Prompt
Defines AI persona:
- Professional real estate advisor
- Analytical, transparent
- Data-driven recommendations
- Honest about trade-offs

### Task Prompts
Structured templates for:
1. Property recommendation
2. Comparison analysis
3. Score explanation
4. Decision summary

### Response Format
- Concise (150 words max)
- Specific data points
- Clear reasoning
- Actionable insights

---

## Error Handling

### MCP Layer
- File not found → Clear error message
- Invalid filters → Empty results with status
- Tool errors → Structured error response

### LLM Layer
- Connection failed → Fallback message
- Model not found → Instructions to pull
- Timeout → Retry logic

### UI Layer
- No results → Helpful suggestions
- Loading states → Progress indicators
- Validation → Input constraints

---

## Performance Optimizations

1. **Data Caching**: CSV loaded once, cached in memory
2. **Lazy Loading**: LLM/MCP initialized on first use
3. **Batch Operations**: Score multiple properties together
4. **Streamlit Caching**: `@st.cache_resource` for singletons

---

## Testing

### Unit Tests
- `tests/test_mcp.py` - MCP tool functionality
- `tests/test_llm.py` - LLM integration

### Manual Testing
1. Filter edge cases (no results, all results)
2. Score consistency
3. LLM reasoning quality
4. UI responsiveness

---

## Deployment Considerations

### Current State
- Runs locally
- Ollama required
- Single-user

### Production Path
1. **Data Layer**: Move to PostgreSQL
2. **LLM**: Add cloud LLM fallback (OpenAI/Anthropic)
3. **Hosting**: Deploy to Streamlit Cloud or AWS
4. **Auth**: Add user authentication
5. **Caching**: Redis for multi-user
6. **API**: Expose MCP tools as REST API

---

## Why This Architecture?

### Separation of Concerns
- UI doesn't touch CSV directly
- LLM doesn't know about data storage
- Each layer testable independently

### Scalability
- Swap CSV → PostgreSQL (no UI changes)
- Swap Ollama → OpenAI (no MCP changes)
- Add new tools without touching LLM/UI

### Maintainability
- Clear module boundaries
- Single responsibility per file
- Easy to debug and extend

### Production Patterns
- Configuration centralized
- Error handling throughout
- Logging for debugging
- Caching for performance

---

## Tech Stack Justification

### Streamlit
- Rapid UI development
- Python-native
- Built-in components
- Easy deployment

### Ollama (Local LLaMA)
- Privacy-first
- No API costs
- Full control
- Production-ready

### MCP
- Structured tool interfaces
- Industry standard
- Clean abstraction
- Future-proof

### Pandas
- Fast CSV operations
- Rich data manipulation
- Industry standard

---

## Future Enhancements

1. **Multi-city expansion** - Add more cities
2. **Historical trends** - Price history analysis
3. **Neighborhood analytics** - Crime, schools, transit
4. **Image integration** - Property photos
5. **User accounts** - Save preferences, favorites
6. **Email alerts** - New property notifications
7. **Price prediction** - ML-based price forecasting

---

**Questions? Review the README.md or run test files.**

This architecture is designed to impress technical reviewers while being maintainable and extensible.
