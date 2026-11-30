
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

SERVER_PATH = (
    r"C:\Users\amirtha\AI-Assignments-Nov-2026"
    r"\week-4-agents-and-mcp\03-write-mcp-server\server.py"
)

async def main():
    client = MultiServerMCPClient({
        "agri-advisor": {
            "transport": "stdio",
            "command": r"C:\python314\python.exe",
            "args": [SERVER_PATH],
        }
    })

    tools = await client.get_tools()

    print("MCP CONNECTION SUCCESSFUL!")
    print("\nAvailable MCP tools:")

    for tool in tools:
        print("-", tool.name)

    print("\nTesting irrigation guidance tool:")

    lookup_tool = next(
        tool for tool in tools
        if tool.name == "lookup_guidance"
    )

    result = await lookup_tool.ainvoke({
        "query": "irrigation",
        "top_k": 5
    })

    print(result)

asyncio.run(main())
