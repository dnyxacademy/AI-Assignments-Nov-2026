"""MCP server exposing the study-note lookup tool and a read-only resource."""
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from agent_core import lookup_study_notes, safe_calculate

mcp = FastMCP("study-support")
NOTES = Path(__file__).resolve().parent / "data" / "study_notes.md"


@mcp.tool()
def search_study_notes(query: str, top_k: int = 3) -> str:
    """Search general study support notes by a short question or topic.

    Use for revision methods and study planning. Results include a source label.
    This tool cannot access student records. Returns a clear message on invalid input.
    """
    try:
        hits = lookup_study_notes(query, top_k)
        if not hits:
            return "No matching study notes were found."
        return "\n\n".join(f"[{hit['source']}] {hit['passage']}" for hit in hits)
    except (ValueError, OSError) as exc:
        return f"Study note search unavailable: {exc}"


@mcp.tool()
def calculate(expression: str) -> str:
    """Calculate basic arithmetic for a study question; rejects names and code."""
    try:
        return safe_calculate(expression)
    except (ValueError, SyntaxError) as exc:
        return f"Calculation rejected: {exc}"


@mcp.resource("study://notes")
def study_notes_resource() -> str:
    """Read the bundled general study-support notes as context."""
    try:
        return NOTES.read_text(encoding="utf-8")
    except OSError as exc:
        return f"Study notes unavailable: {exc}"


if __name__ == "__main__":
    mcp.run(transport="stdio")

