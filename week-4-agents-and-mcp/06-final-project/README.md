# Agriculture Advisory Agent

## 1. Project Overview

The Agriculture Advisory Agent is an AI-powered assistant that helps users obtain basic agricultural information by asking questions in natural language.

The project combines document retrieval, an AI language model, LangGraph and the Model Context Protocol (MCP) to retrieve information from agriculture documents and generate understandable responses.

The current demonstration focuses on irrigation-related information.

## 2. Problem Statement

Farmers need access to useful agricultural information to make informed decisions about farming practices.

Finding relevant information across documents can take time. This project demonstrates how an AI assistant can retrieve information from agriculture documents and respond to user questions.

## 3. Objectives

- Build an AI-based agriculture question-answering assistant.
- Retrieve information from agriculture documents.
- Integrate MCP tools into an agent workflow.
- Generate answers using a local language model.
- Record agent execution traces.
- Evaluate document retrieval using test cases.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Runs the local language model |
| Llama 3.2 1B | Generates responses |
| LangGraph | Manages the agent workflow |
| LangChain MCP Adapters | Connects the agent to MCP tools |
| MCP | Provides agriculture document tools |
| CSV | Stores evaluation results |
| JSONL | Stores agent execution traces |

## 5. System Architecture

The system follows this workflow:

1. The user enters an agriculture-related question.
2. LangGraph manages the agent workflow.
3. The agent connects to the Agriculture MCP server.
4. The `list_agriculture_documents` tool lists available documents.
5. The `read_agriculture_document` tool reads the agriculture document.
6. The `lookup_guidance` tool searches for relevant information.
7. Retrieved information is passed to the Ollama language model.
8. The model generates an answer using the available document information.
9. The question, retrieved context, answer and tool names are recorded in a JSONL trace file.

## 6. MCP Tool Integration

The Agriculture MCP server provides three tools:

### 1. list_agriculture_documents

Lists the agriculture documents available to the system.

### 2. read_agriculture_document

Reads the content of a selected agriculture document.

### 3. lookup_guidance

Searches agriculture documents for information related to a user's question.

**Integration result:** All three MCP tools were successfully invoked during a local agent execution test.

The current agent workflow uses `irrigation.txt` for its document-reading step.

## 7. Sample Agent Execution

**Input:**

What is irrigation? Explain drip irrigation.

**Output:**

Irrigation is the process of supplying water to crops.

Drip irrigation delivers water directly to plant roots.

The response was generated using information retrieved from the available irrigation document.

## 8. Evaluation Results

The retrieval evaluation was conducted using 10 test cases.

| Evaluation Metric | Result |
|---|---:|
| Total test cases | 10 |
| Passed | 7 |
| Failed | 3 |
| Errors | 0 |
| Pass rate | 70% |

The detailed results are available in:

`agent_evaluation_results.csv`

**Evaluation scope:** These 10 tests evaluate document retrieval behavior through the MCP guidance tool. They are not a complete evaluation of the language model's answer quality or the entire agent workflow.

## 9. Failure Analysis

Three test cases failed:

1. Powdery mildew treatment on rose leaves.
2. Fertilizer recommendations for maize.
3. Wheat harvesting time.

The current agriculture document collection mainly contains irrigation information. Relevant information for these three topics was not available.

The evaluation highlights the need for a larger document collection and improved retrieval methods.

## 10. Agent Trace Logging

Agent execution traces are stored in:

`agent_traces.jsonl`

The trace file records:

- Timestamp of execution.
- User question.
- Retrieved document list.
- Retrieved document content.
- Search results.
- Generated answer.
- MCP tools called.

A successful execution trace was verified with all three MCP tool names:

- `list_agriculture_documents`
- `read_agriculture_document`
- `lookup_guidance`

## 11. Project Structure

```text
week-4-agents-and-mcp/
│
├── 03-write-mcp-server/
│   └── server.py
│
└── 06-final-project/
    ├── agriculture_agent.py
    ├── test_mcp_connection.py
    ├── evaluate_agent.py
    ├── agent_evaluation_results.csv
    ├── agent_traces.jsonl
    ├── EVALUATION_REPORT.md
    └── README.md
```

The agriculture document used in the current demonstration is stored in the MCP server's documents directory.

## 12. How to Run the Project

### Prerequisites

- Python 3
- Ollama
- Llama 3.2 1B model
- Required Python packages

### Step 1: Install Python packages

```powershell
python -m pip install langgraph langchain-ollama langchain-mcp-adapters mcp
```

Install any additional dependencies imported by the MCP server if they are not already installed.

### Step 2: Download the language model

```powershell
ollama pull llama3.2:1b
```

Make sure Ollama is running.

### Step 3: Test the MCP connection

From the repository root, run:

```powershell
python week-4-agents-and-mcp/06-final-project/test_mcp_connection.py
```

### Step 4: Run the agriculture agent

```powershell
python week-4-agents-and-mcp/06-final-project/agriculture_agent.py
```

Enter an agriculture-related question when prompted.

### Step 5: Run the evaluation

```powershell
python week-4-agents-and-mcp/06-final-project/evaluate_agent.py
```

The evaluation results are saved in `agent_evaluation_results.csv`.

**Setup note:** The current agent code uses a Windows-specific Python executable and local server path. These paths must be adjusted when running the project on another computer.

## 13. Limitations

- The current document collection is limited and focuses mainly on irrigation.
- The agent currently reads `irrigation.txt` directly during its document-reading step.
- Keyword-based retrieval may return irrelevant matches.
- The evaluation covers retrieval behavior rather than complete answer quality.
- The project has been tested locally; a publicly deployed demo has not yet been completed.
- A public demonstration video has not yet been prepared.

## 14. Future Improvements

- Add more agriculture documents covering crops, pests, diseases and fertilizers.
- Improve retrieval accuracy using embeddings and semantic search.
- Make document selection dynamic instead of using a fixed filename.
- Expand the evaluation dataset.
- Improve answer quality and source citations.
- Deploy the application for public access.
- Prepare a demonstration video.

## 15. How I Used AI

AI tools were used as learning and development assistants during this project.

They helped with:

- Understanding Python and agent workflow concepts.
- Developing and debugging the MCP server integration.
- Understanding LangGraph and MCP tool communication.
- Preparing the evaluation script.
- Identifying retrieval limitations.
- Improving project documentation.

The application was executed locally, and the reported evaluation results are based on actual test execution.

## 16. Conclusion

The Agriculture Advisory Agent demonstrates the integration of Python, LangGraph, Ollama and MCP for agriculture document retrieval and question answering.

The three MCP tools were successfully invoked during testing, and the agent generated an answer using retrieved irrigation information.

The retrieval evaluation achieved a 70% pass rate across 10 test cases. The identified failures provide clear directions for improving document coverage and retrieval accuracy.
