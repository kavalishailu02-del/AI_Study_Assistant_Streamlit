
import streamlit as st
import ollama
from pypdf import PdfReader
from docx import Document

# Page Settings
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="wide"
)

# Session State
if "file_content" not in st.session_state:
    st.session_state["file_content"] = ""

# Sidebar Navigation
menu = st.sidebar.radio(
    "🎓 AI Study Assistant",
    [
        "🏠 Home",
        "📂 Upload File",
        "🤖 Ask Questions",
        "📚 Summarizer",
        "ℹ️ About"
    ]
)

# HOME
if menu == "🏠 Home":

    st.title("🎓 AI Study Assistant")

    st.write("""
    Welcome to AI Study Assistant

    Features:
    - Upload Study Materials
    - Ask Questions
    - Summarize Notes
    - Works with Ollama
    """)

# UPLOAD FILE
elif menu == "📂 Upload File":

    st.header("📂 Upload Study Material")

    uploaded_file = st.file_uploader(
        "Upload PDF, DOCX, TXT, PY, JAVA, C, CPP",
        type=["pdf", "docx", "txt", "py", "java", "c", "cpp"]
    )

    if uploaded_file:

        content = ""

        extension = uploaded_file.name.split(".")[-1].lower()

        if extension == "pdf":

            pdf = PdfReader(uploaded_file)

            for page in pdf.pages:

                text = page.extract_text()

                if text:
                    content += text + "\n"

        elif extension == "docx":

            doc = Document(uploaded_file)

            for para in doc.paragraphs:
                content += para.text + "\n"

        else:

            content = uploaded_file.read().decode(
                "utf-8",
                errors="ignore"
            )

        st.session_state["file_content"] = content

        st.success("File Uploaded Successfully")

        st.text_area(
            "Preview",
            content[:5000],
            height=300
        )

# ASK QUESTIONS
elif menu == "🤖 Ask Questions":

    st.header("🤖 Ask Questions")

    question = st.text_area(
        "Ask any study-related question"
    )

    if st.button("Get Answer"):

        if question.strip() == "":
            st.error("Please enter a question")

        else:

            file_content = st.session_state["file_content"]

            if file_content:

                prompt = f"""
                Study Material:

                {file_content[:10000]}

                Question:
                {question}

                Answer based on the uploaded material.
                If not found, answer using your knowledge.
                """

            else:

                prompt = question

            with st.spinner("Thinking..."):

                response = ollama.chat(
                    model="phi",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                st.subheader("Answer")

                st.write(
                    response["message"]["content"]
                )

# SUMMARIZER
elif menu == "📚 Summarizer":

    st.header("📚 Notes Summarizer")

    if st.button("Generate Summary"):

        content = st.session_state["file_content"]

        if content == "":
            st.error("Upload a file first")

        else:

            response = ollama.chat(
                model="phi",
                messages=[
                    {
                        "role": "user",
                        "content":
                        f"Summarize these notes:\n\n{content[:10000]}"
                    }
                ]
            )

            st.write(
                response["message"]["content"]
            )

# ABOUT
elif menu == "ℹ️ About":

    st.title("ℹ️ About")

    st.write("""
    AI Study Assistant

    Built using:
    - Streamlit
    - Ollama
    - Phi Model

    Features:
    - File Upload
    - Question Answering
    - Notes Summarization
    """)