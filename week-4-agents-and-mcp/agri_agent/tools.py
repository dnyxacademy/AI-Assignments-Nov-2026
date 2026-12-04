import json
import math
import os
from pathlib import Path
from typing import Any

from .config import settings

def search_agriculture_docs(query: str, top_k: int = 5) -> dict[str, Any]:
    """Search the indexed agricultural advisory PDFs for factual crop, pest,
    irrigation, soil, disease or farming guidance. Use this tool when the
    answer should be grounded in the user's agriculture document collection.
    Do not use it for arithmetic or to invent current weather/market data.
    """
    from .rag import lookup_documents
    return lookup_documents(query, top_k)

def calculate_water_need(area_hectares: float, water_mm: float) -> dict[str, float]:
    """Calculate a simple gross water volume from field area and water depth.
    Use when the user provides both area in hectares and water depth in mm.
    One hectare-millimetre equals 10 cubic metres. This is arithmetic only;
    it is not an agronomic recommendation for crop water requirements.
    """
    if not math.isfinite(area_hectares) or not math.isfinite(water_mm):
        raise ValueError("Inputs must be finite numbers.")
    if not 0 < area_hectares <= 10000:
        raise ValueError("area_hectares must be greater than 0 and at most 10000.")
    if not 0 <= water_mm <= 2000:
        raise ValueError("water_mm must be between 0 and 2000.")
    volume_m3 = area_hectares * water_mm * 10
    return {
        "area_hectares": area_hectares,
        "water_depth_mm": water_mm,
        "water_volume_m3": round(volume_m3, 3),
        "water_volume_litres": round(volume_m3 * 1000, 1),
    }

def save_advisory_note(filename: str, content: str, confirmed: bool = False) -> dict[str, str]:
    """Save a user-approved advisory note under the agent_output directory.
    This tool changes a local file, so it MUST only be called after the user
    explicitly confirms. The filename is reduced to a basename and cannot
    escape the output directory. Do not save secrets or personal data.
    """
    if confirmed is not True:
        return {"status": "confirmation_required", "message": "Ask the user to confirm saving this note."}
    if not isinstance(content, str) or not content.strip() or len(content) > 10000:
        raise ValueError("content must be a non-empty string of at most 10000 characters.")
    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("filename must be a non-empty string.")
    # Reject both POSIX and Windows path separators. This matters when the
    # application runs on Linux but receives a Windows-style path.
    if (
        Path(filename).name != filename
        or "/" in filename
        or "\\" in filename
        or filename in {".", ".."}
        or "\x00" in filename
    ):
        raise ValueError("Path components and invalid characters are not allowed in filenames.")
    safe_name = filename
    if len(safe_name) > 100:
        raise ValueError("Filename is too long.")
    if not safe_name.lower().endswith(".txt"):
        safe_name += ".txt"
    safe_dir = Path(os.getenv("AGENT_OUTPUT_DIR", settings.output_dir)).resolve()
    safe_dir.mkdir(parents=True, exist_ok=True)
    target = (safe_dir / safe_name).resolve()
    if not target.is_relative_to(safe_dir):
        raise ValueError("Refused: path escapes the output directory.")
    target.write_text(content, encoding="utf-8")
    return {"status": "saved", "filename": safe_name}

TOOL_FUNCTIONS = {
    "search_agriculture_docs": search_agriculture_docs,
    "calculate_water_need": calculate_water_need,
    "save_advisory_note": save_advisory_note,
}

def execute_tool(name: str, arguments: dict[str, Any]) -> Any:
    if name not in TOOL_FUNCTIONS:
        raise ValueError(f"Unknown tool: {name}")
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object.")
    if name == "search_agriculture_docs":
        if set(arguments) - {"query", "top_k"}:
            raise ValueError("Unexpected search arguments.")
        return search_agriculture_docs(**arguments)
    if name == "calculate_water_need":
        if set(arguments) - {"area_hectares", "water_mm"}:
            raise ValueError("Unexpected calculator arguments.")
        return calculate_water_need(**arguments)
    if name == "save_advisory_note":
        if set(arguments) - {"filename", "content", "confirmed"}:
            raise ValueError("Unexpected save arguments.")
        return save_advisory_note(**arguments)
    raise ValueError("Tool dispatch failed.")
