# Week 3 note — Generative AI and retrieval

**Domain:** Education and student learning support, as specified in the existing Week 3 branch.

## Included work

- Vimal_Week3_Generative_AI_RAG.ipynb contains the guided exercises for LLM calls, prompt comparisons, Pydantic validation, document retrieval, evaluation, and safety.
- app.py is the Streamlit PDF/TXT assistant. It extracts text, chunks with overlap, embeds passages, shows the five retrieved passages, and requests a grounded answer with source/chunk citations.
- SAFETY.md covers injection, privacy, redaction, provenance, and accepted risks.
- SOURCES.md is the source register for the documents used in an actual run.

## Validation and limitations

The app source was reviewed and corrected for escaped newline/regex patterns, empty extracted text, chunk parameter validation, and whitespace-only questions. A full empirical run is not represented as complete: the repository has no permission-cleared ten-document education corpus or provider credential. The notebook contains unfilled evaluation placeholders and cannot truthfully report live temperature outputs, prompt scores, extraction retry counts, retrieval/answer metrics, reranker latency, or injection observations until it is run.

Before calling the empirical assignment complete, add ten permission-cleared educational sources to SOURCES.md, run the notebook with a provider key stored only in the environment/Colab Secrets, replace the 15 evaluation placeholders with questions grounded in those sources, and record observed scores and latency. Do not commit an API key or private student information.

## Safety limits

Regex redaction is only a demonstration and will miss identifiers. Prompt defenses reduce but do not eliminate injection. The app is a read-only study aid, not for grading, diagnosis, ranking, or individual student decisions. Scanned PDFs need OCR.
