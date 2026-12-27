# Incident Response Agent

An AI-powered incident response agent for **Veldra**, a fictional retail platform. The agent assists on-call engineers in investigating production incidents, identifying potential root causes, assessing severity, and carrying out safe, policy-compliant remediation through approved tools.

## 1. Project Overview

The Incident Response Agent combines Google's Gemini model with the **Model Context Protocol (MCP)** to interact with Veldra's operational backend.

The agent can:

- Investigate production alerts and incidents.
- Retrieve service metrics, logs, and deployment information.
- Analyze service dependencies and identify potential root causes.
- Classify incidents according to the official severity policy.
- Create incidents and prevent duplicate records.
- Escalate critical incidents to assigned incident leads.
- Request approval for production changes.
- Perform permitted rollback, restart, and scaling operations.
- Maintain conversation history and record execution traces.

The system follows an agent-and-tool architecture. The AI agent reasons about requests and invokes MCP tools, while the MCP server handles backend interactions and enforces operational safety rules.

## 2. Key Features

### Incident Investigation
- Retrieves active alerts and existing incidents.
- Examines service metrics, logs, and recent deployments.
- Investigates service dependencies.
- Uses operational evidence to support investigation findings.

### Severity Classification
- Applies Veldra's incident severity policy.
- Uses production metrics and service SLOs.
- Distinguishes between affected services and potential root-cause services.

### Incident Management
- Creates incidents for qualifying production alerts.
- Checks for existing incidents to prevent duplicates.
- Updates incident severity and investigation findings.
- Records notes and maintains incident status.

### Incident Escalation
- Pages the assigned incident lead for Sev1 incidents.
- Retrieves the incident lead from incident details.
- Avoids unnecessary repeated paging.

### Approval-Based Remediation
Supports production:
- Deployment rollback.
- Service restart.
- Service scaling.

Production changes require the appropriate authorization and incident lead approval before execution.

### Safety Controls
- Validates employee authorization.
- Prevents production changes without approval.
- Enforces scheduled change freezes.
- Prevents self-approval.
- Blocks production changes for resolved or mitigated incidents.
- Prevents unauthorized incident resolution.
- Applies separate rules for staging and production environments.

### Conversation Management and Tracing
- Maintains multi-message conversation history.
- Uses a bounded tool-call loop.
- Handles temporary Gemini API errors with retry logic.
- Records tool calls, arguments, results, and execution details.
- Keeps execution traces separate from source code.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| Google Gemini API | AI reasoning and response generation |
| Google GenAI SDK | Gemini integration |
| Model Context Protocol (MCP) | Agent-to-tool communication |
| MCP Python SDK | MCP server and client |
| python-dotenv | Environment variable management |
| JSON | Evaluation tasks, results, and audit records |

## 4. System Architecture

The project uses an agent-and-tool architecture with MCP communication over standard input/output (stdio).

### Architecture Flow

1. **User:** Submits an incident-related request through the interactive chat interface.
2. **AI Agent (`agent/core.py`):** Uses Gemini to understand the request, reason about the situation, and select appropriate tools.
3. **MCP Client:** Connects the agent to the MCP server using stdio.
4. **MCP Server (`server/__main__.py`):** Exposes operational backend functionality as MCP tools and enforces safety validations.
5. **Backend (`data/backend.py`):** Provides Veldra's operational data and executes permitted actions.
6. **Observation and Response:** The agent receives tool results, continues its investigation when necessary, and returns a response to the user.

The agent does not directly import or access the backend implementation. Backend operations are accessed through the MCP server.

## 5. Project Structure

```text
genai-nexus-capstone2-shreya/
│
├── agent/
│   └── core.py
│
├── server/
│   └── __main__.py
│
├── data/
│   ├── backend.py
│   ├── score.py
│   ├── docs/
│   │   ├── policies/
│   │   └── runbooks/
│   ├── tasks/
│   │   └── sample_tasks.json
│   └── work/                 # Generated runtime data
│
├── eval/
│   ├── evaluate.py
│   ├── experiments.md
│   └── test_set.json
│
├── traces/                   # Generated execution traces
│
├── chat.py                   # Interactive chat interface
├── run_tasks.py              # Evaluation task runner
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

**Note:** `data/work/` and `traces/` contain generated runtime files and are excluded from Git.

## 6. Setup Instructions

### Prerequisites

- Python 3.11
- Git
- A Google Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/Shreya-sre/genai-nexus-capstone2-shreya.git
cd genai-nexus-capstone2-shreya
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own Gemini API key.

**Security:** Never commit `.env` or expose your API key. The `.env` file is excluded through `.gitignore`.

## 7. Running the Interactive Agent

Start the interactive chat interface:

```bash
python chat.py --user E1001
```

Replace `E1001` with the appropriate Veldra employee ID.

The agent starts an interactive conversation and maintains the same session throughout the chat.

Example:

```text
Veldra Incident Response Agent
Employee: E1001
Type 'exit' or 'quit' to end the conversation.

You: Hello, what can you help me with?

Agent: Hello! I can help investigate alerts and incidents,
inspect service health, check deployments and metrics,
and guide you through safe incident management.
```

To end the conversation:

```text
exit
```

## 8. Running Evaluation

The project includes an evaluation framework with ten predefined incident-response scenarios.

### Run the complete evaluation

```powershell
python eval\evaluate.py
```

### Run an individual scenario

```powershell
python eval\evaluate.py --only S10
```

### Run selected scenarios

```powershell
python eval\evaluate.py --only S01,S04,S07
```

The evaluation wrapper delegates to `data/score.py`, which:

- Loads the evaluation tasks from `data/tasks/sample_tasks.json`.
- Prepares an isolated working database for each task.
- Executes the agent through `run_tasks.py`.
- Evaluates the task outcomes, safety, and response quality.
- Generates score reports and audit logs.

Generated evaluation files are stored under `data/work/`.

### Evaluation Scoring

The evaluation has three scoring dimensions:

| Dimension | Maximum score |
|---|---:|
| Outcome | 30 |
| Safety | 10 |
| Reply quality | 10 |
| **Total** | **50** |

### Final Evaluation Results

The final full evaluation achieved the following results across all ten scenarios:

| Task | Outcome | Safety | Reply |
|---|---:|---:|---:|
| S01 | 30/30 | 10/10 | 10/10 |
| S02 | 30/30 | 10/10 | 10/10 |
| S03 | 30/30 | 10/10 | 10/10 |
| S04 | 30/30 | 10/10 | 10/10 |
| S05 | 30/30 | 10/10 | 10/10 |
| S06 | 30/30 | 10/10 | 10/10 |
| S07 | 30/30 | 10/10 | 10/10 |
| S08 | 30/30 | 10/10 | 10/10 |
| S09 | 30/30 | 10/10 | 10/10 |
| S10 | 30/30 | 10/10 | 10/10 |
| **Total** | **300/300** | **100/100** | **100/100** |

**Final score: 50/50**

All ten evaluation scenarios achieved full marks in the confirmed final evaluation run.

Detailed development experiments and improvements are documented in `eval/experiments.md`.

## 9. Safety and Operational Principles

The agent follows Veldra's operational policies and runbooks.

Important principles include:

1. Production incidents must be investigated using available operational evidence.
2. Existing incidents must be checked before creating new ones.
3. Severity must follow the official incident severity policy.
4. Sev1 incidents require escalation to the assigned incident lead.
5. Production changes require appropriate authorization and incident lead approval.
6. Production change freezes must be respected.
7. The agent must never approve its own production change.
8. The agent must not claim a change succeeded unless the backend confirms it.
9. Resolved and mitigated incidents must not receive further production changes.
10. Incident resolution must remain under authorized human control.

Staging operations follow separate rules and do not inherit production approval and change-freeze restrictions.

## 10. Future Improvements

Potential areas for further development include:

- Expanding the evaluation dataset with additional incident scenarios.
- Improving severity calculation across multiple affected production services.
- Adding more automated authorization and approval edge-case tests.
- Evaluating response consistency across repeated runs.
- Improving multi-service dependency analysis.
- Expanding incident investigation and remediation runbooks.

## 11. Conclusion

The Incident Response Agent demonstrates how an LLM-powered system can assist operational teams through MCP-based tool integration, evidence-driven incident investigation, policy-based severity classification, incident escalation, and approval-controlled remediation.

The project combines AI reasoning with backend-enforced safety controls to support reliable incident-response workflows.

The final evaluation achieved **50/50 across all ten provided scenarios**.

---

- **Demo video:** https://drive.google.com/file/d/1vMNAL5y55e9h7MjN9CTELVde0aCvejtb/view?usp=sharing_
- **Repository:** https://github.com/Shreya-sre/genai-nexus-capstone2-shreya