"""Dependency-free fixed-window limiter used by the API and its tests."""
import os
import time
from collections import defaultdict, deque

WINDOW_SECONDS = 60
MAX_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "10"))
_requests: dict[str, deque[float]] = defaultdict(deque)


def check_rate_limit(key: str, now: float | None = None) -> bool:
    now = time.monotonic() if now is None else now
    queue = _requests[key]
    while queue and now - queue[0] >= WINDOW_SECONDS:
        queue.popleft()
    if len(queue) >= MAX_REQUESTS:
        return False
    queue.append(now)
    return True

