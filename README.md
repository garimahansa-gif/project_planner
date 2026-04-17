# Project Planner - Multi-Crew AI System

A sophisticated project planning system powered by **CrewAI** and **Streamlit** that orchestrates multiple AI teams to research, design, estimate, and review software projects.

## Table of Contents
- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

## Features

**Research Crew** - Researches project requirements and technologies  
**Architecture Crew** - Designs system architecture and technical solutions  
**Estimation Crew** - Estimates timeline, resources, and effort  
**Review Crew** - Reviews and synthesizes findings into a final plan  
**Parallel Execution** - Crews run concurrently for efficiency  
**Streamlit UI** - Interactive web interface for easy project planning  
**Tracing & Monitoring** - LangSmith integration for execution tracking  

## Architecture

The system uses a **Flow-based orchestration** with 4 specialized crews:

```
                    START
                      ↓
            ┌─────────────────────┐
            │   decide_research   │
            │   Sequential start  │
            └──────────┬──────────┘
                       │
     ┌─────────────────┼─────────────────┐
     ▼                 ▼                 ▼
  ROUTER        ARCHITECTURE        ESTIMATION
     │           (Parallel)         (Parallel)
     ├─ research_needed → RESEARCH
     └─ research_skipped → SKIP
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
    RESEARCH      ARCHITECTURE    ESTIMATION
    RESULT        RESULT          RESULT
        └──────────────┼──────────────┘
                       ▼
        ┌─────────────────────────────┐
        │    FINAL REVIEW             │
        │    (Synthesize all crews)   │
        └─────────────────────────────┘
                       ▼
                 FINAL PLAN OUTPUT
```

**Crews Used:**
- **ResearchCrew** - Gathers market insights and technology research
- **ArchitectureCrew** - Designs system architecture 
- **EstimationCrew** - Provides effort estimation and timeline
- **ReviewCrew** - Reviews all inputs and creates final comprehensive plan

## Prerequisites

Before you start, ensure you have:

- **Python 3.10 - 3.13** (check with `python --version`)
- **UV Package Manager** (see installation below)
- **API Keys** (at least one of the following):
  - **Anthropic API Key** (Claude) - Recommended
  - **OpenAI API Key** (GPT models) - Optional
  - **LangSmith API Key** - Optional (for monitoring)

### Get Your API Keys

1. **Anthropic Claude** (Recommended)
   - Go to: https://console.anthropic.com/
   - Create account → Generate API key

2. **OpenAI** (Optional)
   - Go to: https://platform.openai.com/api-keys
   - Create account → Generate API key

3. **LangSmith** (Optional - for monitoring)
   - Go to: https://smith.langchain.com/
   - Create account → Copy API key

## Installation

### Step 1: Install UV Package Manager

**Windows (PowerShell):**
```powershell
powershell -Command "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify installation:
```bash
uv --version
```

### Step 2: Clone or Download Project

```bash
# If using Git
git clone <your-github-url> project_planner
cd project_planner

# Or download ZIP and extract
cd project_planner
```

### Step 3: Create `.env` File

```bash
# Copy the example file
copy .env.example .env          
cp .env.example .env            
```

Edit `.env` and add your API keys (see [Configuration](#configuration) section below).

### Step 4: Install Dependencies

```bash
# This will create virtual environment and install all dependencies
uv sync
```

**On Windows, if you see PowerShell errors:**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.venv\Scripts\Activate.ps1
```

**Verify installation:**
```bash
python --version          # Should be 3.10+
pip list                  # Should show crewai, streamlit, anthropic
```

## Configuration

### Environment Variables

Edit your `.env` file with the following:

```env
# Required 
# Choose ONE: Anthropic (recommended) OR OpenAI
ANTHROPIC_API_KEY=sk-ant-...         
OPENAI_API_KEY=sk-...                

# Optional
# LangSmith - For monitoring and debugging (free tier available)
LANGSMITH_API_KEY=lsv2_pt_...
LANGSMITH_PROJECT=project_planner_demo
CREWAI_TRACING_ENABLED=true
```

**Which model to use?**
- **Anthropic Claude** - Excellent reasoning, works great for planning
- **OpenAI GPT-4** - Powerful but costs more
- **LangSmith** - FREE tier available, helps debug your crews

### Minimal Setup (Just Anthropic)

```env
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

## Usage

### Option 1: Run with Streamlit UI (Recommended)

```bash
streamlit run src/project_planner/app.py
```

This opens the interactive web interface at `http://localhost:8501` where you can:
- Enter your project description
- Choose whether to include research
- View real-time crew execution
- Get comprehensive project plan output

### Option 2: Run from Command Line

```bash
# Using project script
uv run project_planner main:kickoff

# Or direct Python
python src/project_planner/main.py
```

### Option 3: Run in Interactive Mode

```bash
python
>>> from project_planner.crews.research_crew.research_crew import ResearchCrew
>>> crew = ResearchCrew()
>>> result = crew.kickoff({"project": "Build an e-commerce platform"})
>>> print(result)
```

## Project Structure

```
project_planner/
│
├── src/project_planner/
│   ├── __init__.py
│   ├── main.py                 # Flow orchestration & CLI entry point
│   ├── app.py                  # Streamlit web interface
│   │
│   ├── crews/
│   │   ├── research_crew/
│   │   │   ├── research_crew.py
│   │   │   └── config/
│   │   │       ├── agents.yaml
│   │   │       └── tasks.yaml
│   │   │
│   │   ├── architecture_crew/
│   │   │   ├── architecture_crew.py
│   │   │   └── config/
│   │   │       ├── agents.yaml
│   │   │       └── tasks.yaml
│   │   │
│   │   ├── estimation_crew/
│   │   │   ├── estimation_crew.py
│   │   │   └── config/
│   │   │       ├── agents.yaml
│   │   │       └── tasks.yaml
│   │   │
│   │   └── review_crew/
│   │       ├── review_crew.py
│   │       └── config/
│   │           ├── agents.yaml
│   │           └── tasks.yaml
│   │
│   └── tools/
│       ├── __init__.py
│       └── custom_tool.py
│
├── tests/                      # Unit tests (expand as needed)
│
├── .env.example               # Environment template (copy to .env)
├── .gitignore                 # Git exclusions
├── .venv/                     # Virtual environment (auto-created)
├── pyproject.toml             # Project configuration & dependencies
├── uv.lock                    # Locked dependency versions
├── AGENTS.md                  # CrewAI reference guide
└── README.md                  # This file
```

## Example Usage

### Streamlit Web Interface

```bash
streamlit run src/project_planner/app.py
```

**Input:**
- Project Description: "Build a real-time collaborative document editor"
- Include Research: Check

**Output:**
- Research findings on similar systems
- Proposed architecture with tech stack
- Effort estimation (team size, timeline)
- Final comprehensive project plan

### Command Line

```bash
uv run project_planner main:kickoff
```

**Input:** Interactive prompts or edit `src/project_planner/main.py`

**Output:** Comprehensive plan printed to console

## How It Works

1. **Decide Research** - Randomly decides whether to include research phase
2. **Route** - Branches to research or skip based on decision
3. **Parallel Execution:**
   - Run research (if enabled)
   - Run architecture design
   - Run estimation
4. **Gather Results** - Collects output from research or skip
5. **Final Review** - ReviewCrew synthesizes all inputs into final plan
6. **Output** - Returns comprehensive project plan

Each crew is independently autonomous and makes its own decisions within its domain.

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'streamlit'`

**Solution:** Run dependency installation
```bash
uv sync --force-reinstall
```

### Issue: `ANTHROPIC_API_KEY not found`

**Solution:** 
1. Copy `.env.example` to `.env`
2. Add your actual API key to `.env`
3. Verify file is in root directory (same level as `pyproject.toml`)

**Check .env location:**
```bash
# Windows
dir .env

# macOS/Linux
ls -la .env
```

### Issue: `Python version error`

**Solution:** Check Python version
```bash
python --version          # Must be 3.10 - 3.13
```

If wrong version, install Python 3.10+ or create venv with specific version:
```bash
uv venv --python 3.11
```

### Issue: Virtual environment issues

**Solution:** Recreate virtual environment
```bash
# Delete old environment
rm -r .venv              # macOS/Linux
rmdir /s .venv           # Windows

# Recreate
uv sync
```

### Issue: CrewAI/Streamlit import errors after update

**Solution:** Clear cache and reinstall
```bash
uv sync --force-reinstall
python -m pip cache purge
```

### Issue: API key authentication errors

**Solution:**
1. Verify API key is valid on provider website
2. Check `.env` file has correct format: `KEY=value` (no quotes)
3. Ensure `.env` is in project root
4. Restart terminal/Python process after editing `.env`

## Deployment

### Local Development
```bash
streamlit run src/project_planner/app.py
```

### Streamlit Cloud Deployment

1. Push project to GitHub
2. Go to https://streamlit.io/cloud
3. Connect GitHub repository
4. Add API keys in Streamlit Cloud secrets
5. Deploy!

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| crewai | 1.10.1 | AI crew orchestration |
| streamlit | ≥1.24.0 | Web interface |
| anthropic | - | Claude API (via crewai) |
| lancedb | ≥0.30.1 | Vector database |
| langsmith | ≥0.7.22 | Tracing & monitoring |
| opentelemetry | ≥0.48.1 | Instrumentation |

All dependencies are locked in `uv.lock` for reproducibility.

## License

This project is provided as-is for educational purposes.

## Contributing

To contribute:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test locally with `streamlit run src/project_planner/app.py`
5. Submit a pull request

## Questions?

- **CrewAI Docs:** https://docs.crewai.com
- **Streamlit Docs:** https://docs.streamlit.io
- **Anthropic Docs:** https://docs.anthropic.com
- **LangSmith Docs:** https://docs.smith.langchain.com

---
