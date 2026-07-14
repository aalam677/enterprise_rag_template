import os
import streamlit as st

from ingestion import (
    process_file,
    load_default_document
)

from chatbot import ask_question

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="Enterprise Advanced RAG Assistant",
    page_icon="🤖",
    layout="wide"
)

# ======================================
# LOAD DEFAULT DOCUMENT
# ======================================

if "default_doc_loaded" not in st.session_state:

    try:

        result = load_default_document()

        st.session_state.default_doc_loaded = True

        st.session_state.default_load_message = result

    except Exception as e:

        st.session_state.default_load_message = (
            f"Error loading default document: {e}"
        )

# ======================================
# HEADER
# ======================================

st.title("🤖 Enterprise Advanced RAG Assistant")

st.caption(
    "Advanced Retrieval-Augmented Generation (RAG) System"
)

# ======================================
# SIDEBAR
# ======================================

with st.sidebar:

    st.header("📚 Knowledge Base")

    if "default_load_message" in st.session_state:

        st.success(
            st.session_state.default_load_message
        )

    st.info(
        "Default Policy: "
        "HDFC-Surgicare-Plan-101N043V01.pdf"
    )

    st.divider()

    st.header("📤 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload PDF / DOCX / TXT",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if uploaded_files:

        os.makedirs(
            "docs",
            exist_ok=True
        )

        for file in uploaded_files:

            file_path = os.path.join(
                "docs",
                file.name
            )

            with open(
                file_path,
                "wb"
            ) as f:

                f.write(
                    file.getbuffer()
                )

            try:

                result = process_file(
                    file_path
                )

                st.success(result)

            except Exception as e:

                st.error(str(e))

# ======================================
# CHAT MEMORY
# ======================================

if "messages" not in st.session_state:

    st.session_state.messages = []

# ======================================
# DISPLAY CHAT HISTORY
# ======================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

# ======================================
# CHAT INPUT
# ======================================

prompt = st.chat_input(
    "Ask a question about your documents..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user"
    ):
        st.markdown(prompt)

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Searching documents..."
        ):

            try:

                answer = ask_question(
                    prompt
                )

            except Exception as e:

                answer = (
                    f"Error: {str(e)}"
                )

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# ======================================
# FOOTER
# ======================================

st.divider()

st.caption(
    "Enterprise RAG Assistant | "
    "OpenAI + ChromaDB + Streamlit"
)