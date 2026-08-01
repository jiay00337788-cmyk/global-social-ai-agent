"""Streamlit entry point for the Global Social AI Agent."""

from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv


load_dotenv()


st.set_page_config(page_title="Global Social AI Agent", page_icon="🌐")

st.title("🌐 Global Social AI Agent")
st.caption("A starter interface for an AI assistant focused on global social workflows.")

api_key_configured = bool(os.getenv("OPENAI_API_KEY"))

with st.sidebar:
    st.header("Configuration")
    if api_key_configured:
        st.success("OPENAI_API_KEY is configured.")
    else:
        st.warning("Add OPENAI_API_KEY to your .env file to enable model calls.")

st.subheader("Agent Workspace")

user_prompt = st.text_area(
    "What would you like the agent to help with?",
    placeholder="Draft multilingual campaign ideas, summarize trends, or plan social posts...",
)

if st.button("Generate Response"):
    if not user_prompt.strip():
        st.error("Please enter a prompt before generating a response.")
    else:
        st.info(
            "This starter app is ready for an AI backend integration. "
            "Your prompt was captured successfully."
        )
        st.write(user_prompt)
