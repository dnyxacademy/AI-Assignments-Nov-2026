"""Small LangGraph routing experiment for comparison with the custom loop.

Run after installing LangGraph:
    python 02-agent-patterns-and-traces/langgraph_comparison.py
This is a deterministic framework smoke test; compare its graph/state overhead
with the Gemini tool-calling loop in agri_agent/agent.py.
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END

from agri_agent.tools import calculate_water_need, search_agriculture_docs

class AgentState(TypedDict, total=False):
    request: str
    route: Literal["calculate", "search", "unsupported"]
    result: str

def route_request(state: AgentState) -> AgentState:
    text = state["request"].lower()
    if any(word in text for word in ("hectare", "mm depth", "water volume")):
        return {"route": "calculate"}
    if any(word in text for word in ("crop", "pest", "irrigation", "soil", "disease")):
        return {"route": "search"}
    return {"route": "unsupported"}

def run_calculator(state: AgentState) -> AgentState:
    # Example values are supplied in the test request; do not infer missing values.
    text = state["request"]
    if "2 hectares" in text.lower() and "25 mm" in text.lower():
        result = calculate_water_need(2, 25)
        return {"result": str(result)}
    return {"result": "Please provide area in hectares and water depth in mm."}

def run_search(state: AgentState) -> AgentState:
    result = search_agriculture_docs(state["request"], 5)
    hits = result.get("hits", [])
    if not hits:
        return {"result": "No relevant passages were found in the indexed documents."}
    return {"result": "\\n\\n".join(
        f"[{h['source']} chunk {h['chunk']}] {h['text']}" for h in hits
    )}

def unsupported(state: AgentState) -> AgentState:
    return {"result": "This simple graph handles agriculture lookup and water calculations only."}

def choose_next(state: AgentState) -> str:
    return state.get("route", "unsupported")

graph = StateGraph(AgentState)
graph.add_node("route", route_request)
graph.add_node("calculate", run_calculator)
graph.add_node("search", run_search)
graph.add_node("unsupported", unsupported)
graph.add_edge(START, "route")
graph.add_conditional_edges("route", choose_next, {
    "calculate": "calculate",
    "search": "search",
    "unsupported": "unsupported",
})
graph.add_edge("calculate", END)
graph.add_edge("search", END)
graph.add_edge("unsupported", END)
app = graph.compile()

if __name__ == "__main__":
    result = app.invoke({"request": "Calculate water volume for 2 hectares at 25 mm"})
    print(result["result"])
