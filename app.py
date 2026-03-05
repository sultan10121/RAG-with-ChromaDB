import streamlit as st
import tempfile

from loaders.file_loader import load_file
from engines.rag_engine import store_text, retrieve_docs
from engines.wiki_engine import search_wikipedia
from engines.groq_engine import choose_source, ask_llm
from utils.db_utils import clear_database


st.set_page_config(page_title="Smart Multimodal RAG", layout="wide")
st.title("🤖 Smart Multimodal RAG Assistant")


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Sidebar controls
with st.sidebar:
    st.header("Controls")
    if st.button("Clear Vector DB"):
        clear_database()
        st.success("Database cleared")
    if st.button("Clear Chat"):
        st.session_state.chat_history = []


# Upload files
uploaded_files = st.file_uploader(
    "Upload Documents or Images",
    accept_multiple_files=True
)

if uploaded_files:
    all_text = ""
    for file in uploaded_files:
        ext = file.name.split(".")[-1].lower()
        with tempfile.NamedTemporaryFile(delete=False, suffix="."+ext) as tmp:
            tmp.write(file.read())
            path = tmp.name
        text = load_file(path, ext)
        all_text += text
    if all_text:
        store_text(all_text)
        st.success("Documents stored successfully!")


query = st.chat_input("Ask your question")

if query:

    # FIRST: Try retrieving from documents
    rag_answer = retrieve_docs(query)

    wiki_text = None
    wiki_link = None
    llm_answer = None

    # CASE 1 → Document match found
    if rag_answer:

        # Document always shown
        # Pick one other source
        source = choose_source(query)

        if source == "WIKIPEDIA":
            wiki_text, wiki_link = search_wikipedia(query)
        else:
            llm_answer = ask_llm(query)

    # CASE 2 → No document match
    else:
        # Pick best source between Wikipedia or LLM
        source = choose_source(query)

        if source == "WIKIPEDIA":
            wiki_text, wiki_link = search_wikipedia(query)
        else:
            llm_answer = ask_llm(query)


    col1, col2, col3 = st.columns(3)

    # DOCUMENT ANSWER
    with col1:
        st.subheader("📄 Document Answer")
        if rag_answer:
            st.write(rag_answer)
        else:
            st.info("No relevant document answer")

    # WIKIPEDIA ANSWER
    with col2:
        st.subheader("🌍 Wikipedia Answer")
        if wiki_text:
            st.write(wiki_text)
            if wiki_link:
                st.markdown(f"[Read Full Article]({wiki_link})")
        else:
            st.info("Wikipedia not used")

    # GROQ / LLM ANSWER
    with col3:
        st.subheader("⚡ Groq LLM Answer")
        if llm_answer:
            st.write(llm_answer)
        else:
            st.info("LLM not used")