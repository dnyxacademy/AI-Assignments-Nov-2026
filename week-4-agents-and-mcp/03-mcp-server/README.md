# Assignment 3 — Write an MCP Server

## Overview

This project exposes the agriculture RAG knowledge base and supporting utilities through a Python **Model Context Protocol (MCP) server**. The server uses FastMCP and the standard input/output (stdio) transport so an MCP-capable host can launch it as a local process.

## Host, client and server

- **Host:** Visual Studio Code with GitHub Copilot Chat in Agent mode.
- **Client:** VS Code's MCP client, which manages the protocol connection to the configured server.
- **Server:** This project's Python process (`mcp_server.py`), which exposes agriculture tools and a document-list resource.

The host is the application the user interacts with. The client manages the protocol connection. The server provides the tools and resources that the host can make available to the model.

## Exposed capabilities

### Tools

- `lookup_agriculture_guidance(query, top_k)` — searches the agriculture RAG collection and returns retrieved passages with source PDF filenames and chunk labels.
- `calculate_field_water(area_hectares, water_mm)` — calculates the water volume required for a field.
- `save_note_after_confirmation(filename, content, confirmed)` — writes a note only when explicit confirmation is supplied.

### Resource

- `agriculture://documents` — read-only resource that lists the document filenames indexed in ChromaDB.

A **tool** is an action the model can invoke. A **resource** is read-only context a host can fetch. The document resource lists indexed filenames; it does not perform a semantic search.

## Requirements and setup

1. Use the project's Python virtual environment.
2. Install the pinned dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Configure the required environment variables in `.env` using `.env.example` as a template. Do not commit `.env` or API keys.
4. Ensure the ChromaDB collection is available at the configured `CHROMA_PATH`.

The MCP SDK is constrained to version 1.x in `requirements.txt` (`mcp[cli]>=1.0.0,<2.0.0`) because this server uses the v1 `mcp.server.fastmcp.FastMCP` API.

## Run locally

From the `week-4-agents-and-mcp` directory:

```powershell
python .\mcp_server.py
```

The server uses stdio transport. When launched by an MCP host, it normally waits for protocol messages and does not need to print a startup banner. For normal host use, configure the host to launch the process rather than starting a separate server terminal manually.

## Connect to VS Code GitHub Copilot

Create a `.mcp.json` file in the `week-4-agents-and-mcp` workspace root:

```json
{
  "mcpServers": {
    "agricultureMCP": {
      "command": "C:\\dynx\\AI-Assignments-Nov-2026\\week-4-agents-and-mcp\\.venv\\Scripts\\python.exe",
      "args": [
        "mcp_server.py"
      ]
    }
  }
}
```

The command above is the local Windows path used during development. Update it if the project is cloned to a different location or if the virtual environment is stored elsewhere.

Then:

1. Open the project folder in VS Code.
2. Open the Command Palette and run **MCP: List Servers**.
3. Select `agricultureMCP` and start it. Accept the workspace trust prompt if VS Code displays one.
4. Open GitHub Copilot Chat in **Agent** mode and ensure the agriculture MCP tools are enabled in the tools picker.

## Host integration test

The server was started from VS Code GitHub Copilot and the `lookup_agriculture_guidance` MCP tool was invoked from Copilot Chat with the query:

> maize stem borer management

Copilot reported a successful tool invocation and displayed retrieved passages with source filenames and chunk numbers. The visible results included passages from:

- `Insect-pests-of-maize-and-their-management.pdf` — chunks 13, 14, 17 and 19.
- `maize-diseases-and-their-management.pdf` — chunk 0.

This confirms that the VS Code host connected to the MCP server and successfully invoked the agriculture lookup tool. The disease-document result is less directly relevant to the stem-borer query and is a useful retrieval-quality limitation to investigate.

### Additional host-level tests

The other two capabilities were also tested successfully through GitHub Copilot Chat in VS Code Agent mode:

- **`calculate_field_water` tool:** called with `area_hectares=2` and `water_mm=50`. The MCP tool returned `water_volume_m3=1000.0` and `water_volume_litres=1000000.0`.
- **`agriculture://documents` resource:** Copilot used the host's **Read MCP resource** action and returned the indexed PDF filenames. The resource listed 10 agriculture PDFs.

Together, these tests verify that the host can invoke both calculation and retrieval tools and read the server's document-list resource.

## Error handling and safety

- Tool errors should be returned as readable messages so a failed lookup or calculation does not unnecessarily terminate the host session.
- The note-writing tool is a side effect and requires explicit confirmation.
- Keep `.env`, API keys, local ChromaDB files, and private source documents out of version control.
- Treat retrieved agricultural guidance as source material, not automatically as current regulatory or pesticide-use advice. Verify time-sensitive recommendations against authoritative local guidance.

## Evidence

The three genuine VS Code screenshots have been saved in `03-mcp-server/screenshots/` as:

- `mcp-resource-read-1.png` — successful `lookup_agriculture_guidance` call, showing retrieved passages, PDF filenames and chunk numbers.
- `mcp-resource-read-2.png` — successful `calculate_field_water` call for a 2-hectare field and 50 mm water depth, returning 1,000 m³ (1,000,000 litres).
- `mcp-resource-read-3.png` — successful read of the `agriculture://documents` resource, showing the indexed PDF filenames.

These screenshots document successful host-level testing of all three exposed capabilities through VS Code GitHub Copilot. Keep the filenames consistent with the actual files in the screenshots folder.

## Limitations and next improvements

- Evaluate retrieval relevance for queries that return passages from adjacent but not directly relevant agriculture documents.
- Improve retrieval relevance for queries that return passages from adjacent but not directly relevant agriculture documents.
- Record representative success and failure cases in the assignment evaluation notes.
