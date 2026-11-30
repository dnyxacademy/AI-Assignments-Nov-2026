# Assignment 4 — FastAPI service

`../api.py` exposes `GET /health` and `POST /ask`. The body is validated by Pydantic and caps question length at 1,000 characters. A per-IP fixed-window limiter returns HTTP 429 after the configured request count. Logs include run ID, elapsed milliseconds, usage, optional estimated cost, and question length, but omit question contents. Side-effect tools are disabled for API calls.

Run locally from this folder with `uvicorn api:app --host 127.0.0.1 --port 8000`; test `/health` and send `{"question":"How does active recall work?"}` to `/ask`. The local Streamlit UI is `../streamlit_app.py`.

The limiter is process-local and suitable only for a single-process demonstration. Use a shared store and trusted proxy configuration for a public multi-instance service. A live deploy and deployed URL checks need an authorized hosting account and secrets; they are not claimed here.

