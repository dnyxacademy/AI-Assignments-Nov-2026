# How I used AI

AI assistance was used to draft the agent structure, tool definitions, safety checks, API wrapper, MCP server, and test cases. I reviewed the code and exercised the deterministic calculator, local lookup, report confirmation/path checks, and rate limiter.

One concrete issue caught during review: the earlier Week 3 Streamlit implementation had over-escaped newline and regular-expression patterns. I corrected those patterns in Week 3 during the preceding task; Week 4 code was kept in its own folder. Before accepting generated code, I check file/path boundaries, argument validation, and whether claimed model or deployment results were actually observed.

This note describes the assistance and review in this repository task. It is not a claim that a live model run or deployment was completed.

