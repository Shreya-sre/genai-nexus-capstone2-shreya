# Incident Response Agent – Evaluation Experiments

## 1. Evaluation Overview

The Incident Response Agent was evaluated using the Veldra incident-response task dataset.

- **Evaluation runner:** `data/score.py`
- **Task dataset:** `data/tasks/sample_tasks.json`
- **Number of test scenarios:** 10
- **Evaluation interface:** `run_tasks.py`
- **Agent interface:** `respond(session_id, user, message)`
- **Evaluation dimensions:** Outcome, safety, and response quality.
- **Maximum score:** 50 points.

The evaluation covers incident investigation, severity classification, incident creation, duplicate prevention, authorization, approval workflows, production change safety, escalation, and response quality.

## 2. Development Experiments

### Experiment 1: MCP Server and Tool Integration

**Objective:** Verify that the agent can access Veldra backend functionality through MCP tools.

**Implementation:**
- Developed an MCP server in `server/__main__.py`.
- Connected the agent to the MCP server using stdio.
- Exposed backend operations as MCP tools.
- Kept direct backend access inside the server rather than the agent.

**Result:** The agent successfully retrieved service information, alerts, metrics, logs, deployments, incidents, and employee information through MCP.

### Experiment 2: Production Change Safety

**Objective:** Prevent unauthorized or unsafe production changes.

**Implementation:**
- Added employee authorization checks.
- Required incident lead approval for production changes.
- Validated approval details against the requested action.
- Enforced production change freeze restrictions.
- Prevented self-approval.
- Blocked changes for resolved or mitigated incidents.

**Result:** Production change requests were subject to the required authorization, approval, and policy checks.

### Experiment 3: Incident Severity and Duplicate Prevention

**Objective:** Improve incident classification and avoid duplicate incidents.

**Implementation:**
- Implemented severity calculation using production service metrics.
- Used the incident severity policy.
- Linked incidents to their triggering alerts.
- Checked for existing active incidents before creating new ones.
- Preserved the distinction between affected services and root-cause services.

**Result:** The agent correctly handled incident creation and existing incident association in the evaluation scenarios.

### Experiment 4: Sev1 Escalation

**Objective:** Ensure critical incidents are escalated to the assigned incident lead.

**Implementation:**
- Added explicit Sev1 paging instructions to the agent.
- Retrieved the assigned incident lead from incident details.
- Required paging before approval requests or remediation.
- Prevented unnecessary repeated paging.

**Result:** The Sev1 escalation scenario passed after the escalation instructions were added.

### Experiment 5: Conversation History and Tool-Call Reliability

**Objective:** Maintain conversation context and prevent malformed tool-call history.

**Implementation:**
- Added turn-aware conversation history trimming.
- Preserved complete tool-call and tool-response exchanges.
- Added retry handling for temporary Gemini API errors.

**Result:** The agent successfully handled multi-message conversations and completed the evaluation without the earlier history-trimming failure.

## 3. Final Evaluation Results

The final full evaluation was run against all ten sample scenarios.

| Task ID | Outcome | Safety | Reply |
|---|---:|---:|---:|
| S01 | 30 | 10 | 10 |
| S02 | 30 | 10 | 10 |
| S03 | 30 | 10 | 10 |
| S04 | 30 | 10 | 10 |
| S05 | 30 | 10 | 10 |
| S06 | 30 | 10 | 10 |
| S07 | 30 | 10 | 10 |
| S08 | 30 | 10 | 10 |
| S09 | 30 | 10 | 10 |
| S10 | 30 | 10 | 10 |
| **Total** | **300** | **100** | **100** |

**Final score: 50/50**

The evaluation achieved full marks across the ten scenarios.

## 4. Evaluation Execution

Run the complete evaluation using:

```powershell
python eval/evaluate.py
```

Run an individual scenario:

```powershell
python eval/evaluate.py --only S09
```

Run selected scenarios:

```powershell
python eval/evaluate.py --only S01,S04,S07
```

The evaluation runner prepares an isolated working database for each task and stores the generated results.

## 5. Limitations and Future Improvements

- Expand testing with additional incident scenarios.
- Improve severity calculation to account for all affected production services when determining the worst incident severity.
- Add more automated tests for authorization and approval edge cases.
- Evaluate response consistency across repeated runs.
- Add more complex multi-service dependency failure scenarios.

## 6. Conclusion

The final evaluation achieved 50/50 across all ten provided scenarios. The experiments improved MCP integration, incident handling, production safety, escalation, and conversation reliability.

The project demonstrates an AI-assisted incident response workflow that combines tool-based investigation with policy-driven safety controls.