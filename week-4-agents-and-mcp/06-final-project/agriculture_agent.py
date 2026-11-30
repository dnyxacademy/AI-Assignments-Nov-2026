
import asyncio
import json
from datetime import datetime
from pathlib import Path
from typing import TypedDict

from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.graph import StateGraph, START, END


SERVER_PATH = (
    r"C:\Users\amirtha\AI-Assignments-Nov-2026"
    r"\week-4-agents-and-mcp\03-write-mcp-server\server.py"
)

TRACE_FILE = Path(__file__).with_name("agent_traces.jsonl")


class AgentState(TypedDict):
    question: str
    context: str
    answer: str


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

    tool_map = {tool.name: tool for tool in tools}

    required_tools = [
        "list_agriculture_documents",
        "read_agriculture_document",
        "lookup_guidance"
    ]

    for name in required_tools:
        if name not in tool_map:
            raise RuntimeError(f"MCP tool not found: {name}")

    list_tool = tool_map["list_agriculture_documents"]
    read_tool = tool_map["read_agriculture_document"]
    lookup_tool = tool_map["lookup_guidance"]

    model = ChatOllama(
        model="llama3.2:1b",
        temperature=0
    )

    async def retrieve_information(state: AgentState):

        print("\n1. Listing agriculture documents...")

        document_list = await list_tool.ainvoke({})

        print("Available documents:")
        print(document_list)

        print("\n2. Reading agriculture document...")

        # Read the first available document.
        # This project currently has irrigation.txt.
        document_content = await read_tool.ainvoke({
            "filename": "irrigation.txt"
        })

        print("Document read successfully!")

        print("\n3. Searching for relevant guidance...")

        search_result = await lookup_tool.ainvoke({
            "query": state["question"],
            "top_k": 5
        })

        if isinstance(search_result, list):
            search_context = "\n".join(
                str(item.get("text", ""))
                for item in search_result
                if isinstance(item, dict)
            )
        else:
            search_context = str(search_result)

        context = (
            "DOCUMENT LIST:\n"
            + str(document_list)
            + "\n\nDOCUMENT CONTENT:\n"
            + str(document_content)
            + "\n\nSEARCH RESULTS:\n"
            + search_context
        )

        return {"context": context}

    async def generate_answer(state: AgentState):

        context = state["context"]

        if (
            not context.strip()
            or "No relevant information found" in context
        ):
            return {
                "answer": (
                    "The available documents do not contain "
                    "enough relevant information to answer "
                    "this question."
                )
            }

        messages = [
            (
                "system",
                "You are an Agriculture Advisory Assistant. "
                "Answer using only relevant information from "
                "the agriculture documents. Do not invent facts. "
                "If the documents do not answer the question, "
                "clearly say that information is unavailable."
            ),
            (
                "human",
                f"Question: {state['question']}\n\n"
                f"Retrieved information:\n{context}"
            )
        ]

        response = await model.ainvoke(messages)

        return {"answer": response.content}

    workflow = StateGraph(AgentState)

    workflow.add_node("retrieve", retrieve_information)
    workflow.add_node("answer", generate_answer)

    workflow.add_edge(START, "retrieve")
    workflow.add_edge("retrieve", "answer")
    workflow.add_edge("answer", END)

    agent = workflow.compile()

    print("\n==============================")
    print(" AGRICULTURE ADVISORY ASSISTANT")
    print("==============================")

    question = input("\nAsk your agriculture question: ").strip()

    if not question:
        print("Please enter a question.")
        return

    result = await agent.ainvoke({
        "question": question,
        "context": "",
        "answer": ""
    })

    print("\nAGENT RESPONSE:")
    print("----------------")
    print(result["answer"])

    trace = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "retrieved_context": result["context"],
        "answer": result["answer"],
        "tools_called": required_tools
    }

    with open(TRACE_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(trace, ensure_ascii=False) + "\n")

    print("\nTrace saved successfully!")
    print("File:", TRACE_FILE)


if __name__ == "__main__":
    asyncio.run(main())
