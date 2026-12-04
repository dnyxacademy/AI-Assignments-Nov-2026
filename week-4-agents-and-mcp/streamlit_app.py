import os

import requests
import streamlit as st

st.set_page_config(
    page_title="Agriculture Knowledge Assistant",
    page_icon="🌾",
    layout="centered",
)

st.title("🌾 Agriculture Knowledge Assistant")
st.caption(
    "Ask questions grounded in the indexed agricultural advisory documents. "
    "Answers may be incomplete when the source documents do not cover a topic."
)

api_url = st.sidebar.text_input(
    "API base URL",
    value=os.getenv("API_BASE_URL", "http://localhost:8000"),
).strip().rstrip("/")

if st.sidebar.button("Check API health"):
    try:
        health = requests.get(f"{api_url}/health", timeout=10)
        health.raise_for_status()
        st.sidebar.success(f"API status: {health.json()}")
    except requests.RequestException:
        st.sidebar.error("Could not reach the API. Check that FastAPI is running.")

question = st.text_area(
    "Ask an agriculture question",
    max_chars=500,
    placeholder="How can maize stem borer be managed?",
    help="Enter between 3 and 500 characters.",
)

ask_disabled = len(question.strip()) < 3

if st.button("Ask", type="primary", disabled=ask_disabled):
    try:
        with st.spinner("Searching the agriculture knowledge base..."):
            response = requests.post(
                f"{api_url}/ask",
                json={"question": question.strip()},
                timeout=120,
            )

        if response.ok:
            data = response.json()

            st.subheader("Answer")
            st.markdown(data.get("answer", "No answer was returned."))

            st.subheader("Sources")
            sources = data.get("sources") or []
            if sources:
                for source in sources:
                    st.markdown(f"- {source}")
            else:
                st.info("No document citations were returned.")

            with st.expander("Run details"):
                st.write(f"**Run ID:** `{data.get('run_id', 'N/A')}`")
                st.write(f"**Agent steps:** {data.get('steps', 'N/A')}")
                st.write(f"**Tokens:** {data.get('tokens', 'N/A')}")
                st.write(f"**Estimated cost (USD):** {data.get('cost_usd', 'N/A')}")
                st.write("**Tool calls**")
                st.json(data.get("tool_calls", []))

            st.caption(
                "Agricultural recommendations are drawn from the indexed documents. "
                "Verify time-sensitive pesticide and regulatory guidance with "
                "authoritative local sources before acting."
            )
        else:
            try:
                detail = response.json().get("detail", response.text)
            except ValueError:
                detail = response.text
            st.error(f"API returned HTTP {response.status_code}: {detail}")

    except requests.Timeout:
        st.error("The request timed out. The agent may still be processing; try again.")
    except requests.ConnectionError:
        st.error("Could not connect to FastAPI. Confirm the API is running at the URL in the sidebar.")
    except requests.RequestException as exc:
        st.error(f"Request failed: {type(exc).__name__}")
