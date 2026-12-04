# Assignment 4 — Deploy It as a Service

## Overview

The Agriculture Knowledge Agent is deployed as a public application using Railway.

The deployment consists of two services:

- **FastAPI backend:** Handles agent requests, tool execution, health checks and rate limiting.
- **Streamlit frontend:** Provides a user interface for submitting agriculture-related questions and viewing answers with source citations.

## Live Deployment

| Component | Public URL |
|---|---|
| FastAPI Backend | https://ai-assignments-nov-2026-production.up.railway.app |
| Streamlit Frontend | https://pacific-magic-production-00ebf7f6.up.railway.app |

### Backend Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Returns service and agent readiness status |
| POST | `/ask` | Processes an agriculture question using the agent |

### API Behaviour

`POST /ask` accepts:

- `question`: A question between 3 and 500 characters.
- `confirm_actions`: Optional boolean controlling whether explicitly confirmed side effects are permitted.

The response includes:

- Generated answer
- Source citations
- Run ID
- Number of agent steps
- Token usage
- Estimated cost
- Tool-call summary

## Deployment Verification

The public deployment was tested after deployment.

### 1. Health Check

Endpoint:

`GET https://ai-assignments-nov-2026-production.up.railway.app/health`

Observed response:

```json
{
  "status": "ok",
  "agent_ready": true
}
```

Result: HTTP 200 — PASS.

### 2. Real Agriculture Query

A real agriculture question about maize pests was submitted through the public `/ask` endpoint.

Observed behaviour:

- The API successfully processed the question.
- The agent invoked the document retrieval tool.
- The response included agricultural information and source citations.
- A valid run ID and execution metadata were returned.

Result: HTTP 200 — PASS.

### 3. Rate-Limit Verification

The API implements a per-client-IP in-memory sliding-window rate limiter.

The rate-limit behaviour was tested by temporarily configuring:

`RATE_LIMIT_PER_MINUTE=1`

Two requests were submitted within the rate-limit window.

| Request | Observed HTTP status | Result |
|---|---:|---|
| First request | 200 | PASS |
| Second request | 429 | PASS |

The second request returned:

```json
{
  "detail": "Rate limit exceeded. Try again later."
}
```

After verification, the production configuration was restored to:

`RATE_LIMIT_PER_MINUTE=10`

The deployment was subsequently updated successfully.

### 4. Frontend Verification

The public Streamlit frontend was opened successfully.

The application interface loaded and was accessible through its public Railway URL.

Result: PASS.

## Safety and Operational Considerations

- API secrets are stored in Railway environment variables.
- `.env.example` contains variable names and blank values only.
- `.env`, source PDFs and the ChromaDB database are not committed as secrets or deployment configuration.
- The API validates incoming questions.
- Side-effecting operations require explicit confirmation.
- A per-client-IP sliding-window rate limiter protects the API.
- Request logging records execution metadata without logging the full question or retrieved document passages.
- The Streamlit interface displays answers and source citations.

### Rate-Limiter Implementation

The rate limiter uses an in-memory sliding window.

The application uses Railway's `X-Real-IP` header to identify the original client IP instead of relying on the changing internal proxy address.

**Limitation:** The limiter uses in-memory state within the application process. It is not a distributed rate limiter shared across multiple application instances. A shared store would be preferable for a horizontally scaled production deployment.

## Run Locally

Start the FastAPI backend:

```bash
uvicorn api:app --reload
```

Start the Streamlit frontend in another terminal:

```bash
streamlit run streamlit_app.py
```

## Environment Configuration

Configure the required environment variables before starting the application.

The Gemini API key and other deployment settings should be configured through the platform's environment-variable or secrets interface.

Never commit API keys or other secrets to GitHub.

## Deployment Architecture

```text
             User
              |
       Streamlit Frontend
          (Railway)
              |
          FastAPI
          (Railway)
              |
       Agriculture Agent
              |
       Gemini Function Calling
              |
       ---------------------
       |         |         |
     Search   Calculator  Save Note
       |
     ChromaDB
```

## Deployment Results

| Verification | Result |
|---|---|
| Railway backend deployment | PASS |
| Railway frontend deployment | PASS |
| Public health endpoint | PASS |
| Real agriculture query | PASS |
| Source citation response | PASS |
| HTTP 429 rate-limit verification | PASS |
| Production limit restored to 10 requests/minute | PASS |

## Limitations and Future Improvements

1. The current rate limiter uses in-memory state and is not shared across multiple application instances.
2. A distributed rate limiter using Redis or another shared store would improve scalability.
3. Additional monitoring and structured production metrics could improve observability.
4. The system should be tested under concurrent load before handling larger production traffic.

## Conclusion

The Agriculture Knowledge Agent was successfully deployed using Railway, with separate FastAPI and Streamlit services.

The public health endpoint, real agriculture query, source citation behaviour and rate-limiting mechanism were verified.

The deployment demonstrates how a locally developed tool-using AI agent can be exposed through a public API and an interactive web interface.