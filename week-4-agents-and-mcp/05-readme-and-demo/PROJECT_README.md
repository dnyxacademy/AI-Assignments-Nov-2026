# AI-Powered Agriculture Advisory Assistant

An AI-powered agriculture advisory assistant designed to help farmers find useful information and guidance about irrigation and agricultural practices using an AI agent and an MCP server.

## Project Overview

Agriculture Advisory Assistant is a learning project developed as part of the Week 4 Agents and MCP assignment.

The project explores how AI agents can use tools and external resources to retrieve relevant agricultural information and provide responses to user queries.

## Key Features

- AI agent workflow using LangGraph.
- Local language model integration using Ollama.
- Tool calling for retrieving agricultural guidance.
- MCP server implementation.
- Access to agricultural guidance resources.
- Basic error handling and input validation.

## Project Architecture

The system follows an agent-based workflow.

```text
        User Question
              |
              v
        AI Agent
        (LangGraph)
              |
              v
        Tool Selection
              |
              v
        MCP Server
              |
              v
   Agricultural Information
              |
              v
       Local Ollama Model
              |
              v
       Generated Response
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Agent workflow |
| Ollama | Running a local language model |
| MCP | Connecting the agent with tools and resources |
| Google Colab | Notebook-based development |
| Git and GitHub | Version control |

## Project Structure

```text
week-4-agents-and-mcp/
|
|-- 01-tool-calling/
|   |-- 01_tool_calling_agent.ipynb
|
|-- 02-agent-patterns-and-traces/
|   |-- 02_agent_patterns_guardrails_traces.ipynb
|
|-- 03-mcp-server/
|
|-- 03-write-mcp-server/
|   |-- server.py
|   |-- README.md
|   |-- documents/
|   |   |-- irrigation.txt
|   |-- screenshots/
|
|-- 04-deploy-fastapi/
|
|-- 05-readme-and-demo/
|   |-- PROJECT_README.md
|
|-- 06-final-project/
```

## How It Works

1. The user submits an agriculture-related question.
2. The AI agent processes the question.
3. The agent selects an appropriate tool when required.
4. The MCP server provides access to agricultural information.
5. The language model uses the available information to generate a response.
6. The response is returned to the user.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama
- VS Code (recommended)

### Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Assignments-Nov-2026
```

### Install Dependencies

Install the dependencies listed in the relevant assignment's requirements file.

If a requirements file is not available, install the packages specified in the notebook or project instructions.

### Ollama Setup

Install Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:1b
```

Start Ollama before running the local model-based application.

### Run the MCP Server

The MCP server is located at:

```text
week-4-agents-and-mcp/03-write-mcp-server/server.py
```

Run it using the Python environment and dependencies configured for the project.

## Environment Variables

No environment variable values are published in this README.

| Variable | Purpose |
|---|---|
| Model configuration | Specifies the language model |
| API configuration | Used if an external API is configured |
| Server configuration | Used to configure the application |

Add only the environment variables actually used by your implementation.

## Evaluation Results

### Week 3 – RAG Evaluation

The Week 3 evaluation notebook contains the evaluation workflow. Actual evaluation results have not yet been recorded in this README.

| Metric | Status |
|---|---|
| Questions planned | 15 |
| Correct answers | Not measured |
| Incorrect answers | Not measured |
| Retrieval performance | Not measured |

### Week 4 – Agent Patterns Evaluation

**Status: Evaluation not yet executed.**

| Metric | Status |
|---|---|
| Test cases planned | 10 |
| Passed | Not measured |
| Failed | Not measured |
| Pass rate | Not measured |
| Average latency | Not measured |
| Framework | LangGraph |
| Model | Local Ollama |

The evaluation notebook has not yet been executed. Actual results will be added after testing.

## Failure Analysis

The following are expected limitations based on the design. They have not yet been verified through actual test execution.

1. **Incorrect or incomplete answers:** The agent may generate incomplete answers when the input question is unclear or information is insufficient.

2. **Tool execution errors:** The agent may fail to retrieve information if a tool receives invalid input or encounters an execution error.

3. **Hallucination:** The language model may generate information that is not supported by the retrieved documents.

These limitations require further testing and verification.

## Limitations and Future Improvements

### Current Limitations

- The system depends on the quality and availability of agricultural information.
- The AI model may generate inaccurate or incomplete responses.
- The agent's performance has not yet been fully evaluated.
- Tool execution may fail because of configuration or connection problems.
- Public deployment has not yet been verified.

### Future Improvements

- Improve document retrieval accuracy.
- Add stronger error handling and input validation.
- Evaluate the agent with more test cases.
- Improve response quality and reduce hallucinations.
- Add multilingual agricultural support.
- Deploy the application for public access.

## How I Used AI

I used AI assistance during development to understand concepts, generate code suggestions, and troubleshoot errors.

- **Where AI helped:** Understanding agent workflows, tool calling, prompt engineering, and MCP concepts.
- **Where I checked suggestions:** Reviewing generated code and configuration before using them.
- **Bug handling:** Checking errors during setup and correcting code and configuration when issues occurred.
- **Verification:** Using code inspection and available execution checks rather than blindly accepting AI-generated suggestions.

AI assistance supported my learning, but I am responsible for reviewing and verifying the final implementation.

## Demo

- **Live application:** Not deployed yet.
- **Project screenshots:** Add verified screenshots from the MCP server and application.
- **Demo video:** To be added after recording.

## Conclusion

This project helped me explore AI agent workflows, tool calling, local language models, and Model Context Protocol. It provided practical exposure to connecting AI agents with tools and resources for an agriculture-related use case.

## Author

Developed as part of the Week 4 Agents and MCP learning assignment.