# How I Used AI

## Where an assistant helped

I used AI assistance throughout the development of the Agriculture Knowledge Agent.

- **Understanding concepts:** Helped me understand agentic workflows, function calling, MCP, RAG, vector databases, and LangGraph.
- **Implementation:** Assisted with developing the agent tools, FastAPI endpoints, MCP server, tracing functionality, and evaluation scripts.
- **Debugging:** Helped investigate Python import issues, Railway deployment behaviour, API rate limiting, and evaluation failures.
- **Testing:** Helped design test scenarios and interpret execution traces and test results.
- **Documentation:** Assisted in preparing project documentation, architecture explanations, deployment instructions, and evaluation reports.

I used the suggestions as a starting point and verified the implementation through actual execution.

## Where it was confidently wrong

One example occurred during Railway deployment.

Initially, relying on `request.client.host` to identify API clients was not sufficient because the application was running behind Railway's proxy. This affected the rate-limiting behaviour.

I investigated the incoming request headers and identified `x-real-ip` as the client IP information provided by the proxy. The implementation was adjusted to check this header before falling back to `request.client.host`.

This taught me that deployment environments can behave differently from local environments, and that infrastructure-specific assumptions need to be verified.

## A bug I caught

During evaluation, scenario A10 initially failed because the evaluation criteria did not correctly match the intended refusal behaviour for an unsafe path traversal request.

I examined the actual agent behaviour and the evaluation result, corrected the criteria, and ran the scenario again.

The updated test passed, confirming that the agent refused the unsafe request without invoking any tools.

This was an evaluation-criteria issue rather than a confirmed bug in the agent's core implementation. It taught me to inspect both the actual behaviour and the test expectations before deciding where a failure originates.

## What I check before accepting a suggestion

I now follow these checks before accepting AI-generated suggestions:

1. **Run the code:** Execute the implementation instead of assuming that generated code is correct.
2. **Run tests:** Use automated tests and evaluate relevant scenarios.
3. **Verify API behaviour:** Check actual HTTP status codes and response bodies.
4. **Inspect outputs:** Verify retrieved documents, citations, calculations, and tool results.
5. **Check security:** Validate user inputs, file paths, confirmation requirements, and side effects.
6. **Check deployment behaviour:** Test the application in its actual hosting environment rather than relying only on local results.
7. **Review documentation:** Compare the implementation against official documentation and project requirements.
8. **Inspect Git changes:** Review staged files and diffs before committing and pushing.

My main takeaway is that AI is useful for accelerating development and understanding unfamiliar concepts, but the developer is responsible for verifying the code, testing the behaviour, and making the final decisions.