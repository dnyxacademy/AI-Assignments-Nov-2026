"""FastAPI wrapper with validation, fixed-window in-memory rate limiting and privacy-safe logs."""
from __future__ import annotations

import logging
import os
import time

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from agent_core import run_agent
from rate_limit import check_rate_limit

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger("week4_api")
app = FastAPI(title="Study Support Agent", version="1.0.0")


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


class AskResponse(BaseModel):
    answer: str
    sources: list[str]
    run_id: str
    tokens: int
    cost_usd: float | None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest, request: Request):
    client_key = request.client.host if request.client else "unknown"
    if not check_rate_limit(client_key):
        raise HTTPException(status_code=429, detail="Rate limit reached; retry after one minute.")
    started = time.perf_counter()
    try:
        result = run_agent(payload.question, confirm_side_effects=False)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("ask failed q_len=%d", len(payload.question))
        raise HTTPException(status_code=502, detail="The model request failed.") from exc
    elapsed = (time.perf_counter() - started) * 1000
    logger.info("ask ok=true run_id=%s latency_ms=%.2f tokens=%d cost_usd=%s q_len=%d",
                result["run_id"], elapsed, result["tokens"], result["cost_usd"], len(payload.question))
    sources = sorted({step.get("tool", "") for step in result["steps"] if step.get("tool") == "lookup_study_notes"})
    return AskResponse(answer=result["answer"], sources=sources, run_id=result["run_id"],
                       tokens=result["tokens"], cost_usd=result["cost_usd"])

