# Framework comparison — Custom Agent vs LangGraph

1. **What it simplifies:** LangGraph provides a structured way to define an agent workflow using a shared state, separate nodes and conditional edges. In my experiment, the routing node selected the calculation node, which executed the existing water calculation tool. The graph could then be compiled and invoked with an input state.

2. **What it adds:** LangGraph introduces additional concepts such as `StateGraph`, `TypedDict` state definitions, node registration, edge configuration, conditional routing and graph compilation. I also encountered a Python import-path issue when running the experiment from a subfolder, which I resolved by setting `PYTHONPATH` to the project root.

3. **Verdict for this project:** LangGraph makes workflow structure more explicit and easier to extend when workflows become complex. However, for this small agriculture assistant with only three tools and relatively simple routing, the custom Gemini function-calling loop is sufficient and has less framework overhead. The experiment demonstrated successful deterministic routing and calculation, but did not test an LLM-powered LangGraph agent.
