# Assignment 2 — Agent Patterns, Guardrails and Traces

## Pattern selected: routing

The tool descriptions and model function calls route a request to document retrieval, arithmetic, or a confirmed note-writing operation. This is appropriate because the three actions have different input requirements and risk levels.

## Guardrails implemented

- **Token budget:** `AGENT_MAX_TOKENS` caps cumulative prompt plus output tokens per run. The agent stops with `BudgetExceeded` when exceeded.
- **Iteration cap:** `AGENT_MAX_STEPS` prevents an unbounded loop.
- **Side-effect confirmation:** the note writer returns `confirmation_required` unless explicit confirmation is passed. The API defaults `confirm_actions` to false.
- **Argument validation:** strict allowed argument names, numeric range checks, filename basename reduction, output-directory containment, and content length cap.
- **Tracing:** each model and tool step records run ID, step, inputs (redacted where needed), output summary, tokens, latency, cost estimate and success/error state.

## Evaluation

Run `python -m agri_agent.evaluation`. Ten outcome-based cases are included. The runner writes the results to `evaluation/results.json`. Report the actual pass rate, average latency and average cost from that file. Inspect each failed case and correct the evaluation label if it does not match the case's success definition.

## Framework comparison

The implementation uses a small custom loop first, as required. For the framework comparison, run `python 02-agent-patterns-and-traces/langgraph_comparison.py` after installing requirements. This is a small LangGraph routing graph; compare its explicit state/nodes/edges with the custom Gemini function-calling loop. Record three sentences in `FRAMEWORK_COMPARISON.md`: what the framework simplifies, what additional concepts it introduces, and whether it improves this small use case. Do not claim a framework experiment was run until it has actually been executed.
