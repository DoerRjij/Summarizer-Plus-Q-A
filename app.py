# app.py
import streamlit as st
import tempfile, os
from utils.text_extraction import load_document
from utils.hybrid_summarizer import hybrid_refine
from utils.qa import RAGIndex, answer_with_rag

st.set_page_config(page_title="Summarizer Plus", page_icon="🧠")

st.title("🧠 Summarizer Plus — Hybrid (TextRank → LLM)")

uploaded_files = st.file_uploader(
    "Upload PDFs, DOCX, or TXT",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

# 🔄 Summarization Mode
use_llm_option = st.radio(
    "Choose summarization mode:",
    ["⚡ Fast (TextRank only)", "🤖 Enhanced (TextRank + Ollama)"],
    index=1
)
use_llm = (use_llm_option == "🤖 Enhanced (TextRank + Ollama)")

# 🧠 Create RAG Index once per session
if "rag" not in st.session_state:
    st.session_state.rag = RAGIndex()

if uploaded_files:
    summaries = []

    for uploaded_file in uploaded_files:
        suffix = os.path.splitext(uploaded_file.name)[1]

        # Store into temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        # Extract text
        doc = load_document(tmp_path)

        # 📝 Summarize
        summary = hybrid_refine(
            doc["text"],
            num_sentences=6,
            use_llm=use_llm
        )
        summaries.append((uploaded_file.name, summary))

        # ✅ Add to RAG once
        if uploaded_file.name not in st.session_state.rag.doc_names:
            st.session_state.rag.add_document(uploaded_file.name, doc["text"])

    st.subheader("📄 Summaries")
    for name, summary in summaries:
        st.markdown(f"### {name}")
        st.write(summary)

# Q&A Section
st.markdown("---")
st.subheader("🔍 Ask Questions About Your Documents")
question = st.text_input("Enter your question:")

if st.button("Ask") and question.strip():
    answer = answer_with_rag(st.session_state.rag, question, top_k=3)
    st.write("**Answer:**")
    st.write(answer)
