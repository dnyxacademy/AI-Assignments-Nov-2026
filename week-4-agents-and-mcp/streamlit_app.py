"""Small UI for the Week 4 study-support agent."""
import streamlit as st

from agent_core import run_agent

st.set_page_config(page_title="Study Support Agent", page_icon="📚")
st.title("📚 Study Support Agent")
st.caption("Demo corpus only. Do not enter confidential or personal student information.")
question = st.text_area("What would you like help studying?", max_chars=1000)
if st.button("Ask", disabled=not question.strip()):
    try:
        with st.spinner("Working…"):
            result = run_agent(question, confirm_side_effects=False)
        st.write(result["answer"])
        st.caption(f"Run {result['run_id']} · {result['tokens']} tokens · reported cost: {result['cost_usd']}")
        with st.expander("Trace steps"):
            st.json(result["steps"])
        if result.get("pending_action"):
            st.session_state["pending_report"] = result["pending_action"]
    except Exception as exc:
        st.error(f"The request could not be completed: {exc}")

if st.session_state.get("pending_report"):
    from agent_core import write_report
    proposal = st.session_state["pending_report"]
    st.warning(f"The agent proposed writing {proposal['filename']!r}. Review the exact text below.")
    st.text_area("Proposed report", proposal.get("content", ""), height=160, disabled=True)
    if st.button("Confirm and write this report"):
        try:
            st.success(write_report(proposal["filename"], proposal["content"], confirmed=True))
            del st.session_state["pending_report"]
        except Exception as exc:
            st.error(f"Report was not written: {exc}")

