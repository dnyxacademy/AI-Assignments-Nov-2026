# Agriculture Knowledge Agent — Week 4 Final Project

A tool-using agriculture knowledge assistant built on the Week 3 RAG corpus. It retrieves passages from agricultural PDFs, calculates transparent field-water volumes, and can save a user-confirmed note. The same capabilities are exposed through a Gemini function-calling agent, an MCP server, a FastAPI service and a Streamlit demo.

> **Status:** The agent, MCP server, FastAPI backend and Streamlit frontend are implemented. The application is deployed on Railway and publicly accessible. The backend health check, real agriculture queries, and HTTP 429 rate-limit test have been verified. Ten evaluation cases passed across multiple runs (not one uninterrupted full-suite run), and all five automated unit tests passed.

## Architecture

```mermaid
flowchart TD
    U[User / Streamlit UI] --> API[FastAPI /ask]
    API --> AG[Gemini Agent Loop]
    AG -->|tool call| RAG[Chroma + MiniLM document lookup]
    AG -->|tool call| CALC[Water-volume calculator]
    AG -->|confirmed tool call| SAVE[Safe note writer]
    RAG --> DOCS[Week 3 agriculture PDF chunks]
    AG --> TR[JSONL traces]
    MCP[MCP Host] --> MC[MCP Client]
    MC --> MS[MCP Server]
    MS --> RAG
    MS --> CALC
    MS --> SAVE
    AG --> ANS[Answer + citations]
    ANS --> API
    API --> U
```

## Project Structure

- `agri_agent/agent.py` — Capped Gemini think/act/observe loop.
- `agri_agent/tools.py` — Document lookup, water calculator and guarded note writer.
- `agri_agent/rag.py` — Adapter for the Week 3 Chroma collection.
- `agri_agent/tracing.py` — JSONL trace writer.
- `agri_agent/evaluation.py` — Ten-case evaluation runner.
- `mcp_server.py` — MCP tools and `agriculture://documents` resource.
- `api.py` — FastAPI `/ask` and `/health` endpoints with request validation and per-IP rate limiting.
- `streamlit_app.py` — Streamlit UI that displays answers and citations.
- `ingest_pdfs.py` — Optional way to rebuild Chroma from the Week 3 PDFs.

## Setup

Tested setup target: Python 3.11.

1. Clone the repository and enter this directory.

2. Create a virtual environment:

   ```bash
   python -m venv .venv

   # Windows PowerShell
   .venv\Scripts\Activate.ps1

   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env`, then set `GEMINI_API_KEY` in your environment. Never commit `.env`.

5. Put the Week 3 agriculture PDFs in `data/documents/` (the directory is ignored by Git). If your Week 3 `chroma_db/` is available, place it at the configured path. Otherwise rebuild it:

   ```bash
   python ingest_pdfs.py --input-dir data/documents --db-dir chroma_db
   ```

   For scanned PDFs, run the OCR workflow from Week 3 before indexing.

6. Run the local tests:

   ```bash
   pytest -q
   ```

7. Run the API and UI in separate terminals:

   ```bash
   uvicorn api:app --reload
   ```

   ```bash
   streamlit run streamlit_app.py
   ```

## Environment Variables

| Name | Purpose |
|---|---|
| `GEMINI_API_KEY` | Gemini API credential |
| `GEMINI_MODEL` | Model identifier |
| `CHROMA_PATH` | Persistent Chroma directory |
| `CHROMA_COLLECTION` | Chroma collection name |
| `EMBEDDING_MODEL` | Sentence-transformers model |
| `AGENT_OUTPUT_DIR` | Safe directory for confirmed notes |
| `AGENT_MAX_STEPS` | Maximum model/tool loop steps |
| `AGENT_MAX_TOKENS` | Token budget per request |
| `RATE_LIMIT_PER_MINUTE` | API request limit per caller |
| `INPUT_COST_PER_MILLION` | Current provider input price used for estimate |
| `OUTPUT_COST_PER_MILLION` | Current provider output price used for estimate |
| `API_BASE_URL` | FastAPI base URL used by Streamlit |

## Run the Ten-Case Evaluation

After configuring the API key and Chroma corpus:

```bash
python -m agri_agent.evaluation
```

The runner writes `evaluation/results.json` and JSONL traces to `traces/agent_runs.jsonl`.

It reports pass rate, average latency and average estimated cost. Cost is only meaningful if the two pricing environment variables match the current price sheet for the chosen model.

The evaluator uses outcome checks that should be reviewed against actual answers. Do not report a pass rate without inspecting failures.

## MCP Server

The MCP server exposes three tools:

- `lookup_agriculture_guidance(query, top_k)` — Read-only RAG search.
- `calculate_field_water(area_hectares, water_mm)` — Water-volume calculation.
- `save_note_after_confirmation(filename, content, confirmed)` — Side effect requiring confirmation.

It also exposes the `agriculture://documents` resource.

See `03-mcp-server/README.md` for host setup. MCP host integration was tested using GitHub Copilot in VS Code.

## API

The FastAPI service exposes:

- `GET /health` — Service health.
- `POST /ask` — Ask an agriculture-related question.

Example request body:

```json
{
  "question": "What do my documents say about maize pests?",
  "confirm_actions": false
}
```

Example local requests:

```bash
curl http://localhost:8000/health
```

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What do my documents say about maize pests?","confirm_actions":false}'
```

The API caps question length at 500 characters and applies an in-memory rate limit per caller.

The public API uses Railway's `X-Real-IP` header to identify the original caller rather than relying on the changing internal proxy address.

For multi-worker production deployment, replace the in-memory limiter with Redis or a platform gateway. The current in-memory limiter operates per application process and is not shared across multiple workers.

Logs omit question text and retrieved passages to reduce personal-data exposure.

## Deployment — Railway

The application is deployed on Railway with separate backend and frontend services.

### Public Deployment URLs

| Component | Public URL |
|---|---|
| FastAPI Backend | https://ai-assignments-nov-2026-production.up.railway.app |
| Streamlit Frontend | https://pacific-magic-production-00ebf7f6.up.railway.app |

### Deployment Verification

The following checks were completed against the public deployment:

1. **Backend health check:** The `/health` endpoint returned:

   ```json
   {
     "status": "ok",
     "agent_ready": true
   }
   ```

2. **Real API query:** A public `POST /ask` request successfully returned an agriculture-related answer with document citations.

3. **Rate-limit verification:**
   - The first request returned HTTP 200 OK.
   - A second request within the 60-second window returned HTTP 429 Too Many Requests.
   - The response was:

     ```json
     {
       "detail": "Rate limit exceeded. Try again later."
     }
     ```

4. **Rate-limit configuration:** The production setting was restored to `RATE_LIMIT_PER_MINUTE=10` after testing.

5. **Frontend verification:** The public Streamlit URL was opened in a browser, and the Agriculture Knowledge Agent interface loaded successfully.

### Live Demo

**[Open Agriculture Knowledge Agent — Streamlit](https://pacific-magic-production-00ebf7f6.up.railway.app)**

**[Open FastAPI Backend](https://ai-assignments-nov-2026-production.up.railway.app)**

**[Check API Health](https://ai-assignments-nov-2026-production.up.railway.app/health)**

## Results

### Week 3 RAG Evaluation

Previously measured in Assignment 05:

| Retrieval Method | Answer Quality |
|---|---:|
| Vector-only | 9.5/15 (63.33%) |
| Hybrid | 11/15 (73.33%) |

These are the recorded Week 3 results, not Week 4 agent evaluation results.

### Week 4 Agent Evaluation

The ten evaluation cases (A01–A10) passed across multiple runs.

| Evaluation Cases | Result |
|---|---|
| A01–A07 | Passed in initial evaluation |
| A08–A09 | Passed in subsequent individual runs |
| A10 | Passed in a separate individual run |

**Important:** These results were collected across multiple runs. They were not produced by one uninterrupted full-suite execution.

Additional verification:

- Automated unit tests: **5/5 passed**
## Demo Video

**Agriculture Knowledge Agent � Week 4 Demonstration**

[Watch the project demonstration](https://youtu.be/1pAOlLu7yoQ)

**Duration:** 3 minutes 35 seconds.
