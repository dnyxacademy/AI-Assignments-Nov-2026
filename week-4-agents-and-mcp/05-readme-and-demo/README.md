# Assignment 5 ” README and Demo Video

## Project documentation

The Agriculture Knowledge Agent project documentation has been updated to reflect the implemented system and its verified deployment.

The main project README is available at:

`../README.md`

It documents:

- Project purpose and architecture.
- Technology stack and project structure.
- Installation and environment configuration.
- Agent tools and MCP integration.
- FastAPI endpoints and Streamlit frontend.
- Public Railway deployment URLs.
- Evaluation results and observed failures.
- Safety measures and current limitations.

## Deployment evidence

The application is deployed on Railway.

- **Streamlit frontend:** https://pacific-magic-production-00ebf7f6.up.railway.app
- **FastAPI backend:** https://ai-assignments-nov-2026-production.up.railway.app
- **Health endpoint:** https://ai-assignments-nov-2026-production.up.railway.app/health

Deployment screenshots are stored in `../04-deploy-fastapi/screenshots/`.

## Evaluation and failure analysis

The ten agent evaluation scenarios (A01â€“A10) produced successful outcomes across multiple runs. They were not completed in one uninterrupted full-suite execution.

The evaluation report is available at:

`../evaluation/REPORT.md`

It records the Gemini API rate-limit interruption, subsequent retests, the A10 evaluation-criteria correction, and the limitations of the results.

All five automated unit tests passed.

## AI-use reflection

`HOW_I_USED_AI.md` documents how AI assistance was used during development, an example of an incorrect deployment assumption, an evaluation issue identified during testing, and the checks used before accepting suggestions.

## Demo Video

The demonstration video has been uploaded.

**[Watch the Agriculture Knowledge Agent demonstration](https://youtu.be/1pAOlLu7yoQ)**

## Submission Status

**Assignment 5 — Submitted.**

The project documentation, deployment evidence, evaluation report, AI-use reflection, and demonstration video are included in the repository.
