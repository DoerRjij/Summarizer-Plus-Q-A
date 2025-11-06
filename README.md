Summarizer Plus — Hybrid Text Summarization & Q&A App

Summarizer Plus is a hybrid summarization and document-question-answering tool built with Python and Streamlit.
It combines TextRank for extractive summaries, Ollama LLMs (like Gemma or LLaMA) for abstractive refinement, and a FAISS-powered RAG system for intelligent document-based Q&A.

🚀 Features

✅ Hybrid Summarization — Generates extractive summaries using TextRank and optionally refines them into natural, concise abstracts using Ollama LLMs.
✅ Multi-format Support — Upload and process PDF, DOCX, or TXT files.
✅ Intelligent Q&A (RAG) — Ask natural-language questions about your uploaded documents.
✅ Efficient Vector Search — Uses FAISS and Sentence Transformers for semantic similarity search.
✅ Lightweight and Local — Runs fully offline (except when using Ollama for LLM summarization).

🧩 Project Structure
summarizer-plus/
│
├── app.py                        # Streamlit main app
│
├── utils/
│   ├── embeddings.py             # Text embedding and FAISS index builder
│   ├── hybrid_summarizer.py      # Hybrid summarization pipeline (TextRank + LLM)
│   ├── summarizer.py             # Extractive summarizer using TextRank
│   ├── ollama_wrapper.py         # Helper functions to call Ollama models
│   ├── qa.py                     # RAG system for document-based Q&A
│   ├── text_cleaner.py           # Text cleaning and readability improvements
│   ├── text_extraction.py        # Text extraction from PDF, DOCX, and TXT
│
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation

🛠️ Installation
1️⃣ Clone the Repository
git clone https://github.com/yourusername/summarizer-plus.git
cd summarizer-plus

2️⃣ Create a Virtual Environment
python -m venv venv
source venv/bin/activate       # Mac/Linux
venv\Scripts\activate          # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

⚙️ Requirements

The app relies on the following key packages:

streamlit
sumy
textblob
python-docx
PyPDF2
nltk
sentence-transformers
faiss-cpu


💡 Install faiss-cpu manually if not included in your default environment:
pip install faiss-cpu

🧠 Using Ollama (Optional for LLM Summarization)

This app supports local LLM refinement via Ollama
.

Install Ollama
Download and install Ollama from ollama.ai/download
.

Pull your preferred model (e.g., gemma2, llama3.2)

ollama pull gemma2


The app will automatically detect if Ollama is installed and use it for summarization or question answering.

▶️ Run the App
streamlit run app.py


Then open the displayed local URL (usually http://localhost:8501
) in your browser.

🧩 How It Works
🧱 1. Document Processing

Uploaded documents are parsed via PyPDF2, python-docx, or text reading, and cleaned using text_cleaner.py.

🧠 2. Summarization

Extractive phase: Uses TextRank (via sumy) to select key sentences.

Abstractive phase (optional): Refines summaries through Ollama for readability and coherence.

🔍 3. RAG Q&A System

Text chunks are embedded using sentence-transformers/all-MiniLM-L6-v2.

Indexed with FAISS for semantic similarity search.

User questions retrieve top-matching chunks, and Ollama (if available) generates answers based on context.

🧾 Example Workflow

Upload your research papers, reports, or notes.

Choose your mode:

⚡ Fast Mode: TextRank-only summaries.

🤖 Enhanced Mode: TextRank + Ollama refinement.

View the summarized text.

Ask natural questions like:

“What are the main findings of the study?”
“Who were the participants?”

🧑‍💻 Example Code Snippet
from utils.hybrid_summarizer import hybrid_refine
text = "Artificial intelligence is transforming healthcare by improving diagnostics..."
summary = hybrid_refine(text, num_sentences=5, use_llm=True)
print(summary)

📦 Future Enhancements

🌍 Multi-language summarization

🧩 UI for comparing models

🧠 LLM fine-tuning hooks for custom style

💾 Save summaries and Q&A sessions

🧑‍🎓 Author

Ijagbemi Rejoice
💡 AI & Python Developer | Data + Language Enthusiast

🪪 License

MIT License © 2025 — Free for personal and academic use.