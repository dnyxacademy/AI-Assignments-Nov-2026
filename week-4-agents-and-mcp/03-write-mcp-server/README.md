# Agri-Advisor MCP Server

## Overview
A Python MCP server that searches agricultural documents.

## MCP Architecture
- Host: Visual Studio Code
- Client: MCP client integrated into VS Code
- Server: Python Agri-Advisor MCP server

## Tool: lookup_guidance
Searches agricultural documents using keyword matching.
Input: query and top_k.
Output: Matching passages with document information.

## Resource: docs://list
Lists the available agriculture documents.

## Tool vs Resource
A tool performs an action such as searching documents.
A resource provides information that the host can read.

## Error Handling
The server handles empty queries, invalid top_k values,
missing documents and file-reading errors.

## Requirements
- Python 3.11+
- MCP Python SDK 1.x
- PyMuPDF

## Run
python server.py

## Transport
stdio

## Documents
Place PDF, TXT or Markdown files inside the documents folder.
