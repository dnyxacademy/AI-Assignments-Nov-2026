# Week 4 — Agents, MCP and shipping

**Project:** Study Support Agent, continuing the education domain already used in Week 3.

This folder follows the repository's Week 1 layout: one submission overview and six numbered assignment folders. The original brief README files remain in place; each folder adds its own solution notes or implementation.

## Folder map

| Assignment folder | Implementation |
|---|---|
| 01-tool-calling | `agent_core.py`; `01-tool-calling/SOLUTION.md` documents the tools and loop |
| 02-agent-patterns-and-traces | `agent_core.py`, `rate_limit.py`; guardrails are documented in `02-agent-patterns-and-traces/SOLUTION.md` |
| 03-mcp-server | `mcp_server.py`; setup is in `03-mcp-server/SOLUTION.md` |
| 04-deploy-fastapi | `api.py`, `streamlit_app.py`, `requirements.txt` |
| 05-readme-and-demo | `05-readme-and-demo/SOLUTION.md` and `HOW_I_USED_AI.md` |
| 06-final-project | `06-final-project/SOLUTION.md` and `EVALUATION.md` |

Shared files: `data/study_notes.md` (original demo corpus), `test_agent_core.py`, and `test_api.py`.

## Architecture

```text
User → Streamlit UI or FastAPI /ask → capped OpenAI tool loop
                                      ├─ calculator (safe arithmetic parser)
                                      ├─ study note lookup (local read-only corpus)
                                      └─ report writer (confirmation + confined folder)
MCP host → stdio MCP server → study note lookup / calculator
Every agent run → redacted JSONL trace
```

The sample notes are original general study guidance for demonstration. They are not the student's Week 3 document corpus, are not a substitute for it, and contain no real student records.

## Run locally

1. Create a virtual environment and install `pip install -r requirements.txt`.
2. Copy `.env.example` to `.env` and set `OPENAI_API_KEY` in the shell or your secret manager. Never commit `.env`.
3. Start the interface with `streamlit run streamlit_app.py` or the API with `uvicorn api:app --host 127.0.0.1 --port 8000`.
4. Check `GET /health`, then send `POST /ask` with `{"question":"How can I use active recall?"}`.
5. Run the dependency-free checks with `python -m unittest -v`.

For local MCP, register `mcp_server.py` as a stdio server in a compatible host; see assignment 03. Do not expose it to untrusted clients.

## Environment settings

| Name | Purpose |
|---|---|
| `OPENAI_API_KEY` | Provider credential; keep outside source control |
| `OPENAI_MODEL` | Chat model name |
| `INPUT_COST_PER_1M`, `OUTPUT_COST_PER_1M` | Optional provider pricing inputs used for trace cost estimates; leave unset if unknown |
| `RATE_LIMIT_REQUESTS` | Per-IP requests allowed per 60-second window |
| `AGENT_TRACE_PATH` | JSONL trace destination |

## Results and current limits

Offline deterministic tool and guardrail checks are recorded in `EVALUATION.md`. Model-based ten-case success, token cost, latency, MCP-host screenshot, live service deployment, deployed URL checks, and a spoken demo video require provider/account credentials and an actual run. No fabricated results or demo links are included. See `WEEK_NOTE.md` for the exact completion checklist.

