# Assignment 2 — Patterns, guardrails and traces

The implementation uses routing: model tool selection chooses arithmetic, study-note lookup, or a gated report write. The fixed-window API limiter is implemented in `../rate_limit.py`; request validation and safe logging are in `../api.py`.

The report writer is the side-effect tool. It requires confirmation, accepts only a simple `.md`/`.txt` filename, confines output to `agent_output/`, and caps content length. Arithmetic uses a narrow AST allowlist instead of `eval`. The loop caps at five model rounds and enforces a configurable token budget with an input reserve and capped completion. Since token estimation before a provider call is approximate, the provider's reported token usage is recorded and subsequent calls stop when the budget is exhausted.

JSONL records include run/step IDs, tool name, redacted arguments/results, token count, latency, optional cost, and success. Question text is not written by the API logger. Provider prices are not hard-coded: cost is only reported when both per-million rates are configured.

Run `python -m unittest -v` for the deterministic guardrail tests. `EVALUATION.md` contains ten outcome-scored model cases; their live pass rate and average spend/latency remain blank until run with the project provider. No LangGraph/agent-SDK experiment was performed here; the comparison in that file is explicitly a design note, not a measured claim.

