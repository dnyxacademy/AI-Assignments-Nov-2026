import json
import time
import uuid
from pathlib import Path
from typing import Any

class Trace:
    def __init__(self, run_id: str | None = None, path: str = "traces/agent_runs.jsonl"):
        self.run_id = run_id or str(uuid.uuid4())
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.started = time.perf_counter()
        self.step = 0
        self.total_tokens = 0
        self.total_cost_usd = 0.0

    def record(self, *, event: str, tool: str | None = None,
               inputs: Any = None, output: Any = None, tokens: int = 0,
               latency_ms: float = 0.0, ok: bool = True,
               cost_usd: float = 0.0, error: str | None = None):
        self.step += 1
        self.total_tokens += int(tokens or 0)
        self.total_cost_usd += float(cost_usd or 0)
        row = {
            "run_id": self.run_id,
            "step": self.step,
            "event": event,
            "tool": tool,
            "inputs": inputs,
            "output": output,
            "tokens": int(tokens or 0),
            "latency_ms": round(float(latency_ms), 2),
            "cost_usd": round(float(cost_usd), 8),
            "ok": bool(ok),
            "error": error,
            "elapsed_ms": round((time.perf_counter() - self.started) * 1000, 2),
        }
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")
