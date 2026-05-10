"""Streamlit UI for BrandBrain AI MVP."""

import os
import tempfile

import streamlit as st

from app.agent import BrandBrainAgent


st.set_page_config(page_title="BrandBrain AI", page_icon="🧠", layout="wide")

st.title("🧠 BrandBrain AI")
st.caption("RAG-powered content strategy agent built with Microsoft AI Foundry")

with st.sidebar:
    st.header("Upload brand knowledge")
    uploaded_file = st.file_uploader(
        "Upload a brand document",
        type=["txt", "md", "pdf", "csv", "docx"],
    )

    setup_clicked = st.button("Create BrandBrain Agent", type="primary")

if "agent" not in st.session_state:
    st.session_state.agent = None

if "agent_ready" not in st.session_state:
    st.session_state.agent_ready = False

if setup_clicked:
    if uploaded_file is None:
        st.warning("Please upload a brand document first.")
    else:
        with st.spinner("Creating vector store, uploading file, and creating agent..."):
            suffix = os.path.splitext(uploaded_file.name)[1]

            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                temp_file.write(uploaded_file.getbuffer())
                temp_file_path = temp_file.name

            agent = BrandBrainAgent()
            setup_result = agent.setup_from_file(temp_file_path)

            st.session_state.agent = agent
            st.session_state.agent_ready = True
            st.session_state.setup_result = setup_result

        st.success("Agent is ready.")
        st.json(st.session_state.setup_result)

st.subheader("Ask your brand agent")

question = st.text_area(
    "Enter your question",
    value="Analyze this brand and suggest 5 content pillars with reasoning.",
    height=120,
)

ask_clicked = st.button("Ask BrandBrain AI")

if ask_clicked:
    if not st.session_state.agent_ready or st.session_state.agent is None:
        st.warning("Please upload a document and create the agent first.")
    elif not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating grounded response..."):
            answer = st.session_state.agent.ask(question)

        st.markdown("### Response")
        st.write(answer)
