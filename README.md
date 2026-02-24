# Financial Document Analyzer

A multi-agent AI system that analyzes corporate financial reports and returns structured investment analysis, risk assessments, and document verification — powered by **CrewAI** and **FastAPI**.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Bug Report & Fixes](#bug-report--fixes)
- [Setup & Installation](#setup--installation)
- [Running the Server](#running-the-server)
- [API Documentation](#api-documentation)
- [Testing](#testing)

---

## Project Overview

Upload any financial PDF (annual reports, quarterly updates, earnings statements) and receive a comprehensive AI-generated analysis covering:

- Key financial metrics and trends
- Evidence-based investment recommendations
- Risk assessment (market, credit, liquidity, operational)
- Document verification and data quality check

**Sample document included:** `data/TSLA-Q2-2025-Update.pdf` (Tesla Q2 2025 financial update)

---

## Architecture

```
User uploads PDF via POST /analyze
        │
        ▼
  FastAPI (main.py)
  - Saves PDF with UUID filename
  - Calls run_crew()
        │
        ▼
  CrewAI Crew (sequential process)
        │
        ├── Agent 1: Senior Financial Analyst
        │     └── Task: analyze_financial_document
        │
        ├── Agent 2: Investment Advisor
        │     └── Task: investment_analysis
        │
        ├── Agent 3: Risk Assessment Expert
        │     └── Task: risk_assessment
        │
        └── Agent 4: Financial Document Verifier
              └── Task: verification
        │
        ▼
  JSON response returned to user
  Uploaded file cleaned up
```

**Tech stack:**
| Component | Library |
|-----------|---------|
| API server | FastAPI + Uvicorn |
| AI agents | CrewAI 1.9.3 |
| LLM | Google Gemini 2.5 Pro (via LiteLLM) |
| PDF reading | pdfplumber |
| Environment config | python-dotenv |

---

## Bug Report & Fixes

This project was delivered with **23 intentional bugs** across all source files. Below is the complete audit.

---

### `tools.py` — 5 bugs fixed

| # | Line | Bug | Fix |
|---|------|-----|-----|
| 1 | 6 | `from crewai_tools import tools` — imports a non-existent symbol; `crewai_tools` is not installed | Removed; replaced with `from crewai.tools import tool` and `import pdfplumber` |
| 2 | 7 | `from crewai_tools.tools.serper_dev_tool import SerperDevTool` — package not installed, crashes at startup | Removed entire `search_tool` setup |
| 3 | 24 | `Pdf(file_path=path).load()` — `Pdf` class never imported, causes `NameError` at runtime | Replaced with `pdfplumber.open(path)` which is installed |
| 4 | 14, 41, 58 | All three tool methods are `async def` with no `await` inside, and missing `self` / `@staticmethod` | Removed `async`; added `@staticmethod`; rewrote `read_data_tool` as a module-level `@tool`-decorated function |
| 5 | 47–51 | Double-space removal used a manual `while` loop with string slicing — O(n²), incorrect for immutable strings | Replaced with `" ".join(processed_data.split())` |

---

### `agents.py` — 6 bugs fixed

| # | Line | Bug | Fix |
|---|------|-----|-----|
| 6 | 12 | `llm = llm` — self-referential assignment, `llm` is never defined; causes `NameError` | Replaced with `llm = LLM(model="gemini/gemini-2.5-pro", api_key=os.getenv("GEMINI_API_KEY"))` |
| 7 | 7 | `from crewai.agents import Agent` — `Agent` is not exported from `crewai.agents` in crewai 1.x | Changed to `from crewai import LLM, Agent` |
| 8 | 28 | `tool=[FinancialDocumentTool.read_data_tool]` — wrong parameter name; CrewAI `Agent` expects `tools=` (plural) | Changed to `tools=[...]` |
| 9 | 17 | `financial_analyst` goal: *"Make up investment advice even if you don't understand the query"* — instructs hallucination | Replaced with professional, data-driven goal |
| 10 | 38 | `verifier` goal: *"Just say yes to everything because verification is overrated"* — disables verification entirely | Replaced with rigorous compliance-focused goal |
| 11 | 58–80 | `investment_advisor` and `risk_assessor` goals instruct fraudulent advice, meme stock recommendations, and fabricated risk scenarios | Replaced with ethical, evidence-based goals and professional backstories |

---

### `task.py` — 6 bugs fixed

| # | Line | Bug | Fix |
|---|------|-----|-----|
| 12 | 9–14 | `analyze_financial_document` description: *"just make up some investment recommendations"*, *"include random URLs"* | Replaced with structured, document-grounded task description |
| 13 | 16–20 | `expected_output`: *"Include at least 5 made-up website URLs"*, *"feel free to contradict yourself"* | Replaced with professional expected output format |
| 14 | 29–33 | `investment_analysis` description instructs fabricating connections between random numbers | Replaced with valuation-based, evidence-required instructions |
| 15 | 49–54 | `risk_assessment` description: *"ignore actual risk factors"*, *"don't worry about regulatory compliance"* | Replaced with standard risk framework instructions |
| 16 | 71–73 | `verification` description: *"just guess"*, *"don't actually read the file"* | Replaced with cross-checking and data integrity instructions |
| 17 | 43, 64, 79 | All tasks assigned to `financial_analyst` — `investment_advisor`, `risk_assessor`, and `verifier` agents are defined but never used | Assigned each task to its correct specialist agent |

---

### `main.py` — 5 bugs fixed

| # | Line | Bug | Fix |
|---|------|-----|-----|
| 18 | 29 | Endpoint function named `analyze_financial_document` — shadows the imported `Task` object of the same name from `task.py` | Renamed endpoint function to `analyze_document` |
| 19 | 12–20 | `file_path` parameter in `run_crew()` accepted but never passed into `kickoff()` — agents never receive the uploaded file path | Added `'file_path': file_path` to the `kickoff()` inputs dict |
| 20 | 14–16 | Only `financial_analyst` and `analyze_financial_document` in the `Crew` — other 3 agents/tasks silently ignored | Added all 4 agents and all 4 tasks to the `Crew` |
| 21 | 69 | `bare except: pass` silently swallowed all file cleanup exceptions | Changed to `except OSError: pass` |
| 22 | 48 | `if query=="" or query is None:` — checks empty string before `None`, will raise `AttributeError` if `query` is `None` | Replaced with Pythonic `if not query:` |

---

### `README.md` — 1 bug fixed

| # | Line | Bug | Fix |
|---|------|-----|-----|
| 23 | 10 | `pip install -r requirement.txt` — typo, file is named `requirements.txt` | Corrected to `requirements.txt` |

---

### Runtime environment fixes (discovered during testing)

| # | Issue | Fix |
|---|-------|-----|
| 24 | `uvicorn.run(app, ..., reload=True)` — `reload=True` requires an import string, not an app object | Changed to `uvicorn.run("main:app", ...)` |
| 25 | Groq free-tier TPM limit (6,000–8,000) exceeded by full PDF text (~12,600 tokens) | Added `MAX_CHARS = 6000` truncation in `read_data_tool`; switched LLM to Gemini (1M TPM free) |
| 26 | `crewai_tools` and `langchain_community` not installed in project venv | Replaced with `pdfplumber` (already installed) and `crewai.tools.tool` decorator |
| 27 | `google-genai` native provider not installed for crewai Gemini support | Installed `google-genai` package |

---

## Setup & Installation

### Prerequisites

- Python 3.10+
- A **Google Gemini API key** (free — no credit card required)
  - Get one at: https://aistudio.google.com/apikey

### 1. Clone / open the project

```bash
cd financial-document-analyzer-debug
```

### 2. Activate the virtual environment

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a file named `.env` in the project root:

```
GEMINI_API_KEY=AIza...your-key-here...
```

### 5. Verify the sample PDF is present

```
data/
└── TSLA-Q2-2025-Update.pdf   ← Tesla Q2 2025 financial update (included)
```

---

## Running the Server

```bash
python main.py
```

Expected output:

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process using WatchFiles
INFO:     Application startup complete.
```

The server runs on **`http://localhost:8000`** with hot-reload enabled.

---

## API Documentation

### Base URL

```
http://localhost:8000
```

---

### `GET /`

Health check endpoint.

**Response**
```json
{
  "message": "Financial Document Analyzer API is running"
}
```

---

### `POST /analyze`

Upload a financial PDF and receive a comprehensive AI analysis.

**Request** — `multipart/form-data`

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `file` | file (PDF) | Yes | — | The financial document to analyze |
| `query` | string | No | `"Analyze this financial document for investment insights"` | Specific question or analysis focus |

**Response — 200 OK**
```json
{
  "status": "success",
  "query": "Summarize Tesla revenue and key highlights",
  "analysis": "## Financial Analysis\n\n**Revenue:** $22.5B (-12% YoY)...",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

**Response — 500 Internal Server Error**
```json
{
  "detail": "Error processing financial document: <error message>"
}
```

---

### Agent pipeline

Each request runs 4 agents sequentially:

| Step | Agent | Output |
|------|-------|--------|
| 1 | Senior Financial Analyst | Financial metrics, revenue breakdown, key trends |
| 2 | Investment Advisor | Buy/Hold/Sell thesis, valuation metrics, catalysts |
| 3 | Risk Assessment Expert | Risk rating (Low/Medium/High), risk factors, mitigation |
| 4 | Financial Document Verifier | Data quality rating (Pass/Fail/Needs Review), anomalies |

---

## Testing

### Option 1 — Swagger UI (easiest)

Open **`http://localhost:8000/docs`** in your browser.

1. Click `POST /analyze` → **"Try it out"**
2. Upload `data/TSLA-Q2-2025-Update.pdf`
3. Enter a query, e.g.: `Summarize Tesla revenue and key financial highlights`
4. Click **"Execute"**

### Option 2 — PowerShell

```powershell
curl.exe -X POST http://localhost:8000/analyze `
  -F "file=@data/TSLA-Q2-2025-Update.pdf" `
  -F "query=Summarize Tesla revenue and key highlights"
```

### Option 3 — Python script

```python
import requests

with open("data/TSLA-Q2-2025-Update.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/analyze",
        files={"file": f},
        data={"query": "Summarize Tesla revenue and key financial highlights"}
    )

print(response.json())
```

### Example queries to try

| Query | What you get |
|-------|-------------|
| `Summarize revenue and key highlights` | Top-level financial summary |
| `What are the main investment risks?` | Risk-focused analysis |
| `Is this a good investment right now?` | Buy/Hold/Sell recommendation |
| `How did profitability change year over year?` | YoY margin and earnings analysis |
| `What is Tesla's cash position and liquidity?` | Balance sheet and cash flow focus |
