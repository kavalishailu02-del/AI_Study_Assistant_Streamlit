
import streamlit as st

def show_home():
    st.set_page_config(
        page_title="AI Study Assistant",
        page_icon="📚",
        layout="wide"
    )

    st.title("📚 AI Study Assistant")
    st.markdown("---")

    st.write("""
    Upload your study materials and let AI help you:
    - Ask questions
    - Generate summaries
    - Create quizzes
    - Build study plans
    """)