# Week 4 submission note

The implementation scaffold and local guardrails are in this folder. The agent has two read-only tools (arithmetic and local study-note lookup) and a side-effect tool that writes only after confirmation. It uses a maximum-step loop, pre-request token reserve, optional provider-rate cost estimates, and redacted JSONL traces. FastAPI adds request validation, a per-client fixed-window rate limit, and logs request length rather than question text. The MCP server exposes lookup/calculation tools and a read-only notes resource.

## Items that still need the user's accounts or live interaction

- Add the provider API key privately and run the ten model-based agent evaluation cases; fill measured success, average cost, and latency in EVALUATION.md.
- Connect the server to an MCP-compatible desktop host, verify an existing MCP server as required by the brief, and capture the real host screenshot.
- Deploy the API/UI to Hugging Face Spaces or Railway, set secrets there, run the required live health/ask/rate-limit checks, and add the real URL.
- Record and link a genuine two-minute demo video.
- Perform the clean-clone install test after adding deployment configuration.

The folder contains no live URL, screenshot, video, or provider-derived numbers because none has been produced. Never put credentials, student records, or fabricated evidence in the repository.

