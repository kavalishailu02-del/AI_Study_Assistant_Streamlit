
import streamlit as st

def quiz_ui():

    st.subheader("🎯 Quiz Generator")

    quiz_button = st.button(
        "Generate Quiz"
    )

    return quiz_button