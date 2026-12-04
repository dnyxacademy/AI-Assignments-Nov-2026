# Assignment 06 â€” Final Project

## Agriculture Knowledge Agent

An AI-powered agriculture knowledge assistant that retrieves information from agricultural documents, performs irrigation calculations, and provides source-grounded guidance through an agentic workflow.

## 1. Project overview

The Agriculture Knowledge Agent helps users obtain agriculture-related information, including crop management, pest control, and irrigation guidance.

The system combines document retrieval, an LLM-powered tool-calling agent, deterministic calculation tools, and an MCP server.

### Main capabilities

- Retrieve relevant information from agricultural documents using ChromaDB.
- Generate answers grounded in retrieved document content.
- Calculate irrigation water requirements.
- Save advisory notes with explicit confirmation.
- Expose selected capabilities through an MCP server.
- Provide a web interface and REST API.
- Record agent execution traces for debugging and evaluation.

## 2. Architecture

```text
                  User
                   |
                   v
             Streamlit UI
                   |
                   v
                FastAPI
                   |
                   v
          Agriculture Agent
                   |
          Gemini Function Calling
                   |
          Custom Agent Execution Loop
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Document     Water       Advisory
    Search    Calculator    Note Save
       |           |           |
       v           v           v
    ChromaDB   Deterministic  Confirmation
               Calculation    Required

                   |
                   v
              Trace Writer
                   |
                   v
           JSONL Execution Logs

          Separate MCP Server
                   |
          +--------+--------+
          |        |        |
        Search  Calculator  Save Note
```

### Technology stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11 |
| LLM | Gemini |
| Agent implementation | Custom function-calling loop |
| Vector database | ChromaDB |
| Embedding model | ONNX MiniLM |
| API | FastAPI |
| Frontend | Streamlit |
| MCP server | FastMCP |
| Testing | Pytest |
| Deployment | Railway |

## 3. Agent tools

The agent implements three tools:

| Tool | Purpose |
|---|---|
| `search_agriculture_docs` | Searches indexed agricultural documents |
| `calculate_water_need` | Calculates irrigation water requirements |
| `save_advisory_note` | Saves an advisory note after confirmation |

The system also exposes MCP capabilities through `mcp_server.py`.

MCP tools tested through the VS Code GitHub Copilot host include:

- `lookup_agriculture_guidance`
- `calculate_field_water`
- `save_note_after_confirmation`

The MCP server also exposes the `agriculture://documents` resource.

## 4. Deployment

The application is deployed using Railway.

| Component | Deployment URL |
|---|---|
| Streamlit frontend | https://pacific-magic-production-00ebf7f6.up.railway.app |
| FastAPI backend | https://ai-assignments-nov-2026-production.up.railway.app |
| Backend health check | https://ai-assignments-nov-2026-production.up.railway.app/health |

### Deployment verification

The following checks have been completed:

- Frontend successfully opened.
- Backend health endpoint returned HTTP 200.
- Health response reported `status: ok` and `agent_ready: true`.
- A real agriculture-related query was processed successfully.
- The agent returned an answer with source citations.
- Rate limiting was tested and returned HTTP 429 when the configured limit was exceeded.
- Production rate limit was subsequently restored to 10 requests per minute.

### Deployment screenshots

Screenshots are available in:

`04-deploy-fastapi/screenshots/`

- `frontend-live.png`
- `backend-health.png`
- `successful-agent-query-1.png`
- `successful-agent-query-2.png`

## 5. Testing and evaluation

### Automated tests

The following command was executed:

```powershell
python -m pytest tests/ -v
```

Result: **5 tests passed.**

The tests cover:

1. Water requirement calculation.
2. Invalid area rejection.
3. Confirmation requirement for saving notes.
4. Path traversal protection.
5. Saving a confirmed note.

### Agent evaluation

The evaluation contains ten scenarios covering different agent behaviours.

The ten scenarios passed across multiple runs, rather than in one uninterrupted execution.

Important observations:

- A08 and A09 initially encountered Gemini free-tier rate limiting (HTTP 429). Both passed when retested after the rate limit cleared.
- A10 initially failed because the evaluation criteria did not match the intended refusal behaviour. The criteria were updated, and A10 subsequently passed.
- A10 also verified that an unsafe path traversal request was refused without invoking tools.
- Evaluation results and failure analysis are documented in `evaluation/REPORT.md`.

The evaluation should be interpreted as results from multiple runs, not as a claim that all ten cases passed in one execution.

### Code verification

The following command completed successfully:

```powershell
python -m compileall -q .
```

## 6. Tracing and observability

Agent execution events are recorded in:

`traces/agent_runs.jsonl`

The trace records include:

- Run ID
- Execution step
- Event type
- Tool name
- Redacted inputs and outputs
- Token usage
- Latency
- Estimated cost
- Success or error status

Sensitive question text is redacted by the trace writer.

Representative tool-call evidence for Assignment 01 is documented in `01-tool-calling/README.md`.

## 7. Safety and limitations

### Safety measures

- Advisory note saving requires explicit confirmation from the trusted caller.
- Side effects are disabled by default.
- Path traversal attempts are rejected.
- Agent execution is traced.
- API requests are rate-limited.

### Current limitations

- Gemini free-tier rate limits can interrupt evaluation runs.
- The API rate limiter uses in-memory state and is not a distributed rate limiter.
- The agent depends on the quality and coverage of the indexed agricultural documents.
- Generated guidance should be checked against authoritative agricultural recommendations before practical use.
- The LangGraph comparison is a deterministic routing experiment, not a complete LLM-powered LangGraph implementation.

## 8. Project evidence

| Area | Evidence |
|---|---|
| Assignment 01 â€” Tool Calling | `01-tool-calling/README.md` and representative trace IDs |
| Assignment 02 â€” Agent Patterns | `02-agent-patterns-and-traces/` |
| Assignment 03 â€” MCP Server | `03-mcp-server/README.md` and screenshots |
| Assignment 04 â€” Deployment | `04-deploy-fastapi/README.md` and deployment screenshots |
| Assignment 05 â€” README and Demo | Root `README.md` and `05-readme-and-demo/` |
| Assignment 06 â€” Final Project | This README |


### Final Submission Status

**<u>Week 4 Final Project — Submitted</u>**

The Agriculture Knowledge Agent implementation and submission deliverables are complete.

- [✅] Project implementation and three agent tools
- [✅] MCP integration and testing
- [✅] Agent execution traces
- [✅] Ten evaluation scenarios passed across multiple runs
- [✅] Railway deployment and verification
- [✅] Project documentation and limitations
- [✅] Five automated unit tests passed
- [✅] AI-use reflection included
- [✅] Demonstration video uploaded and linked in the main README
- [✅] Final pull request created — [PR #36](https://github.com/dnyxacademy/AI-Assignments-Nov-2026/pull/36)


## 10. Live demo

**Frontend:** https://pacific-magic-production-00ebf7f6.up.railway.app

**Backend:** https://ai-assignments-nov-2026-production.up.railway.app

**Backend health check:** https://ai-assignments-nov-2026-production.up.railway.app/health

**Demo video:** https://youtu.be/1pAOlLu7yoQ (uploaded; duration 3 minutes 35 seconds).

---

**Project:** Agriculture Knowledge Agent
**Repository branch:** `dhiyaneswar-week4-all-assignments`
