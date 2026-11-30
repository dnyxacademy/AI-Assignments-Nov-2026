# Assignment 3 — MCP server

Implementation: `../mcp_server.py`, using the Python MCP SDK's stdio transport.

An MCP **host** is the user-facing application, such as a compatible desktop assistant. Its **client** manages the connection and protocol messages for a server. The **server** is this Python process exposing capabilities.

The server exposes `search_study_notes` and `calculate` as tools: the model can invoke these operations. It exposes `study://notes` as a resource: the host can read the notes as context. Each operation returns an error string for expected input or file errors instead of crashing the host conversation.

Install `pip install -r ../requirements.txt`. Register the server in an MCP-capable host using the absolute path to `mcp_server.py`, the Python interpreter from this environment, and the environment's working directory. Example configuration:

```json
{
  "mcpServers": {
    "study-support": {
      "command": "C:/path/to/venv/Scripts/python.exe",
      "args": ["C:/path/to/week-4-agents-and-mcp/mcp_server.py"],
      "env": {"PYTHONPATH": "C:/path/to/week-4-agents-and-mcp"}
    }
  }
}
```

Then restart the host, call `search_study_notes`, and read `study://notes`. The code is present, but connecting an existing server to the user's MCP host and capturing a genuine screenshot requires that desktop host session; no screenshot is fabricated or included.

