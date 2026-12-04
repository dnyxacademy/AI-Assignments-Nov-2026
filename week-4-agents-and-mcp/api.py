import logging
import os
import time
from collections import defaultdict, deque
from threading import Lock
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from agri_agent.agent import Agent, BudgetExceeded

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger("agri-api")

app = FastAPI(title="Agriculture Knowledge Agent API", version="1.1.0")

_agent: Agent | None = None
_agent_lock = Lock()
_hits: dict[str, deque[float]] = defaultdict(deque)
_rate_lock = Lock()
RATE_LIMIT = max(1, int(os.getenv("RATE_LIMIT_PER_MINUTE", "10")))
WINDOW_SECONDS = 60


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    # Retained for API compatibility. A boolean alone is not sufficient
    # authorization for the agent's exact-action file-writing workflow.
    confirm_actions: bool = False


class AskResponse(BaseModel):
    answer: str
    sources: list[str]
    run_id: str
    steps: int
    tokens: int
    cost_usd: float
    tool_calls: list[dict[str, Any]]


def get_agent() -> Agent:
    global _agent
    if _agent is None:
        with _agent_lock:
            if _agent is None:
                # Public API deliberately uses the basic agent mode.
                # Side-effect tools remain disabled.
                _agent = Agent(enable_side_effects=False)
    return _agent


def check_rate_limit(caller: str) -> None:
    now = time.monotonic()
    with _rate_lock:
        bucket = _hits[caller]
        while bucket and now - bucket[0] >= WINDOW_SECONDS:
            bucket.popleft()
        if len(bucket) >= RATE_LIMIT:
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Try again later.",
            )
        bucket.append(now)


@app.get("/health")
def health():
    try:
        get_agent()
        ready = True
    except Exception as exc:
        logger.warning("health agent_ready=false error_type=%s", type(exc).__name__)
        ready = False
    return {"status": "ok", "agent_ready": ready}


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest, request: Request):
    # Use Railway's original client IP instead of its changing proxy IP.
    caller = request.headers.get("x-real-ip") or (
        request.client.host if request.client else "unknown"
    )
    check_rate_limit(caller)

    started = time.perf_counter()
    try:
        result = get_agent().ask(payload.question)
        latency_ms = (time.perf_counter() - started) * 1000

        # Never log the question, retrieved passages, or personal data.
        logger.info(
            "ask ok=true caller=%s question_length=%d latency_ms=%.2f "
            "tokens=%d cost_usd=%.8f run_id=%s",
            caller,
            len(payload.question),
            latency_ms,
            result["tokens"],
            result["cost_usd"],
            result["run_id"],
        )
        return result

    except BudgetExceeded:
        logger.warning("ask ok=false caller=%s outcome=budget_exceeded", caller)
        raise HTTPException(
            status_code=429,
            detail="The agent reached its configured token budget.",
        )
    except ValueError as exc:
        logger.warning(
            "ask ok=false caller=%s outcome=validation_error error_type=%s",
            caller,
            type(exc).__name__,
        )
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        # Log only the exception class, not request contents or traceback.
        logger.error(
            "ask ok=false caller=%s outcome=internal_error error_type=%s",
            caller,
            type(exc).__name__,
        )
        raise HTTPException(
            status_code=500,
            detail="The request could not be completed.",
        )
