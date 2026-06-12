
import streamlit as st

def upload_pdf():

    st.subheader("📄 Upload Notes")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    return uploaded_file