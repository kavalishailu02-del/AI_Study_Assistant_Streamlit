
import streamlit as st

def chat_ui():

    st.subheader("💬 Ask Questions")

    question = st.text_input(
        "Enter your question"
    )

    ask_button = st.button(
        "Ask AI"
    )

    return question, ask_button