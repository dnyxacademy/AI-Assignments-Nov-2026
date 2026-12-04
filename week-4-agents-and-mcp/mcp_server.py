from mcp.server.fastmcp import FastMCP
from agri_agent.tools import search_agriculture_docs, calculate_water_need, save_advisory_note
from agri_agent.rag import get_collection

mcp = FastMCP("agriculture-knowledge-agent")

@mcp.tool()
def lookup_agriculture_guidance(query: str, top_k: int = 5) -> str:
    """Search indexed agriculture advisory PDFs for crop, pest, disease,
    irrigation and soil guidance. Returns passages with filename and chunk.
    Use for document-grounded factual questions; do not use for arithmetic
    or current weather/market information."""
    try:
        result = search_agriculture_docs(query, top_k)
        if not result["hits"]:
            return "No relevant passages were found in the indexed documents."
        return "\n\n".join(
            f"[Source: {h['source']}, chunk {h['chunk']}]\n{h['text']}"
            for h in result["hits"]
        )
    except Exception as exc:
        return f"Document lookup unavailable: {type(exc).__name__}: {exc}"

@mcp.tool()
def calculate_field_water(area_hectares: float, water_mm: float) -> str:
    """Calculate water volume from hectares and millimetres of water depth.
    This is arithmetic, not an agronomic recommendation."""
    try:
        return str(calculate_water_need(area_hectares, water_mm))
    except Exception as exc:
        return f"Calculation failed: {type(exc).__name__}: {exc}"

@mcp.tool()
def save_note_after_confirmation(filename: str, content: str, confirmed: bool = False) -> str:
    """Save a local text note. Only set confirmed=true after the human user
    explicitly approves saving this exact note. Never save secrets or personal data."""
    try:
        return str(save_advisory_note(filename, content, confirmed))
    except Exception as exc:
        return f"Save failed: {type(exc).__name__}: {exc}"

@mcp.resource("agriculture://documents")
def available_documents() -> str:
    """List source filenames in the agriculture knowledge collection."""
    try:
        collection = get_collection()
        data = collection.get(include=["metadatas"])
        names = sorted({m.get("filename","unknown") for m in data.get("metadatas",[])})
        return "\n".join(names) if names else "No indexed documents."
    except Exception as exc:
        return f"Document list unavailable: {type(exc).__name__}: {exc}"

if __name__ == "__main__":
    mcp.run()
