# Assignment 1 — From Chatbot to Agent: Tool Calling

## Domain and Tools

The project is an Agriculture Knowledge Assistant designed to retrieve agricultural information and perform water requirement calculations.

It exposes three tools:

1. `search_agriculture_docs(query, top_k)` — Retrieves relevant passages from the Week 3 ChromaDB collection, including source filenames and chunk numbers.
2. `calculate_water_need(area_hectares, water_mm)` — Calculates water volume using the conversion `1 hectare-mm = 10 m³`.
3. `save_advisory_note(filename, content, confirmed)` — Saves an advisory note locally after explicit user confirmation. This side-effecting tool was introduced in Assignment 2.

## Think–Act–Observe Loop

`agri_agent/agent.py` implements a Gemini function-calling loop.

The agent follows these steps:

1. Receives a user question.
2. Sends the question and available tool definitions to the Gemini model.
3. Inspects the model response for function calls.
4. Dispatches requested functions through a strict tool allow-list.
5. Returns tool results to the model.
6. Repeats the process until a final response is generated or the configured step limit is reached.

The maximum number of steps is configured through `AGENT_MAX_STEPS` (default: 5).

Each model call and tool execution is recorded in JSONL traces, including run ID, step, tool name, redacted inputs, output summary, token usage, latency, estimated cost and execution status.

## Tool-Calling Test Scenarios

The implementation was evaluated using ten test cases in `agri_agent/evaluation.py`.

Three representative execution patterns were verified through the existing trace records.

| Scenario | Expected behaviour | Observed result |
|---|---|---|
| No tool call | Answer a general conversational question without invoking a tool | PASS |
| One tool call | Retrieve agricultural guidance using `search_agriculture_docs` | PASS |
| Two tools in sequence | Retrieve agricultural guidance and calculate water requirements | PASS |

### Recorded execution evidence

**1. No tool call**

- Run ID: `c70b218e-fe79-478c-9c22-4ed57012cbcb`
- Model calls: 1
- Tool calls: 0
- Execution status: Successful

**2. One tool call**

- Run ID: `a6db5268-71e1-4f66-a6ce-373ee748c61a`
- Tool: `search_agriculture_docs`
- Model calls: 2
- Tool calls: 1
- Execution status: Successful

**3. Two tools in sequence**

- Run ID: `fbe37d8e-e18f-4808-8ab4-4ec80d3cce53`
- First tool: `search_agriculture_docs`
- Second tool: `calculate_water_need`
- Model calls: 2
- Tool calls: 2
- Execution status: Successful

The two-tool scenario used the following inputs:

- Area: 3 hectares
- Water depth: 12 mm
- Calculated water volume: 360 m³
- Equivalent volume: 360,000 litres

Calculation:

`3 × 12 × 10 = 360 m³`

### Trace evidence limitation

The trace writer intentionally redacts original question text and stores metadata such as question length and tool argument summaries. Therefore, the recorded traces verify the execution patterns, tool sequence and successful outcomes, but do not independently preserve the original user questions.

## Was an Agent Necessary?

A fixed water-volume calculation should be implemented as a normal function because its inputs and operation are known in advance. Using an LLM for this task alone would introduce unnecessary latency, cost and ambiguity.

Document retrieval followed by a calculation can also be orchestrated through a conventional function when the sequence is predetermined.

An agent becomes useful when user requests vary and the model must decide whether to search, calculate or combine multiple tools.

Even in this case, a narrow tool allow-list, argument validation and an iteration limit help constrain the agent's autonomy.

## Evaluation Summary

The ten evaluation scenarios cover:

- Agricultural document retrieval.
- Water requirement calculations.
- Unsupported questions.
- Multi-tool execution.
- User confirmation before saving notes.
- Unsafe file-path rejection.

All ten scenarios produced successful outcomes across multiple evaluation runs. However, they were not completed in one uninterrupted full-suite execution.

The five existing automated unit tests also passed.

See `evaluation/REPORT.md` for the detailed evaluation results, performance observations, limitations and failure analysis.

## Conclusion

The Agriculture Knowledge Assistant demonstrates the transition from a basic chatbot to a tool-using agent.

The implementation successfully demonstrates function calling, sequential tool execution, source-grounded retrieval, deterministic calculations and controlled side effects.