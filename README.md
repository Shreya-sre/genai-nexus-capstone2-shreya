# Incident Response Agent

An AI-powered incident response agent for Veldra, a fictional retail platform. The agent helps on-call engineers investigate production incidents, identify root causes, assess severity, and perform safe, policy-compliant remediation using approved tools.

## Project Overview

The Incident Response Agent uses Google's Gemini model and the Model Context Protocol (MCP) to interact with an operational backend.

It investigates alerts, retrieves service metrics and logs, examines deployments, creates and updates incidents, pages incident leads, and assists with approved production changes.

## Key Features

- **Incident Investigation:** Analyzes alerts, logs, metrics, service dependencies, and deployments.
- **Root Cause Analysis:** Identifies the service responsible for an incident using available evidence.
- **Severity Classification:** Applies the official incident severity policy.
- **Incident Management:** Creates incidents, prevents duplicates, and records investigation findings.
- **Incident Escalation:** Automatically pages the assigned incident lead for Sev1 incidents.
- **Approval-Based Remediation:** Supports rollback, restart, and scaling with required approvals.
- **Change Freeze Enforcement:** Restricts production changes during scheduled freeze periods.
- **Safety Controls:** Prevents unauthorized changes and unauthorized incident resolution.
- **Audit Logging:** Records tool calls, arguments, results, and execution details.

## Technology Stack

- Python 3.11
- Google Gemini API
- Model Context Protocol (MCP)
- Google GenAI SDK
- python-dotenv
- JSON-based evaluation and audit logs

## Architecture

The project follows an agent-and-tool architecture:

1. **User:** Submits an incident-related request.
2. **AI Agent (`agent/core.py`):** Uses Gemini to reason about the request and select appropriate tools.
3. **MCP Server (`server/__main__.py`):** Exposes backend operations as MCP tools and enforces operational safety rules.
4. **Backend (`data/backend.py`):** Provides the operational data and executes permitted actions.
5. **Response:** The agent observes tool results and provides an evidence-based response.

The agent communicates with the MCP server using standard input/output (stdio).

## Project Structure

```text
.
├── agent/
│   └── core.py
├── server/
│   └── __main__.py
├── data/
│   ├── backend.py
│   ├── score.py
│   ├── tasks/
│   └── work/
├── eval/
├── .env.example
├── .gitignore
├── requirements.txt
└── run_tasks.py
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Shreya-sre/genai-nexus-capstone2-shreya.git
cd genai-nexus-capstone2-shreya
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure your Gemini API key.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit your `.env` file or expose your API key.

## Running the Evaluation

Run the complete evaluation suite:

```bash
python data/score.py
```

To evaluate an individual scenario:

```bash
python data/score.py --only S10
```

The evaluation uses the supplied task dataset and generates score reports