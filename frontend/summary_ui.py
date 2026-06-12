
import streamlit as st

def summary_ui():

    st.subheader("📝 Summary Generator")

    summary_button = st.button(
        "Generate Summary"
    )

    return summary_button