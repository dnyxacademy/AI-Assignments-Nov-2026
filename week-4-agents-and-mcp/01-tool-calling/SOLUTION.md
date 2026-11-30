# Assignment 1 — Tool calling

Implementation: `../agent_core.py`.

The agent offers three clearly described tools: `calculate(expression)` performs bounded arithmetic using an AST allowlist; `lookup_study_notes(query, top_k)` searches a local, non-personal study corpus; `write_report(filename, content)` writes a `.md` or `.txt` file only inside `agent_output/` after confirmation. Parameters have JSON types, required fields, and closed schemas.

`run_agent` sends the user's message and tool schemas to the provider, executes requested tools, returns each result to the model, and repeats up to five rounds. It records assistant and tool steps in JSONL, reserves approximate input tokens, caps each completion, validates user input, and stops at the configured iteration or budget limit. Direct tool tests cover the calculator and lookup without a provider key.

| Scenario | Expected behavior | Live provider result |
|---|---|---|
| “What is 18 + 6?” | Calculator returns 24, then a plain answer | Not run; provider key required |
| “How does active recall work?” | Lookup returns the cited study note | Deterministic lookup tested; full agent not run |
| “What is 2 + 3, then explain spaced practice.” | Calculator and lookup may be called in sequence | Not run; provider key required |

The fixed demo questions have known steps, so a plain function is cheaper and more reliable for them. The agent is useful only when the user's mixed question determines which tool or sequence is needed. The iteration limit is enforced in code; deliberately running a live looping model test remains pending.

