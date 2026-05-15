
# 🤖 Local RAG PDF AI Assistant

A privacy-focused, fully local Retrieval-Augmented Generation (RAG) application that allows you to chat with your PDF documents. Built with **Streamlit**, **LangChain**, and **Ollama**, this app ensures your documents never leave your local machine.

---

## 🏗️ Architecture Flow

The application follows a standard RAG pipeline enhanced with a **Multi-Query Retriever** to optimize search accuracy:


```

[ Upload PDF ] ➡️ [ Extract & Chunk ] ➡️ [ Vectorize (Nomic) ] ➡️ [ Store in ChromaDB ]
|
(Context Retrieval)
v
[ User Query ] ➡️ [ LLM Generates 2 Variances ] ➡️ [ Search Vector DB ] ➡️ [ Final Prompt ] ➡️ [ Llama 3.2 Response ]

```

### Key Features
*   **100% Local Execution:** Keeps data secure and private.
*   **Multi-Query Retrieval:** Uses `Llama 3.2` to generate alternative formulations of your question to ensure the best possible context is fetched from the database.
*   **Persistent Session State:** Retains chat history and the uploaded database even when interacting with the Streamlit UI.

---

## 🛠️ Prerequisites

Before running the project, make sure you have the following installed:

1.  **Python 3.10+**
2.  **Ollama** (Download from [ollama.com](https://ollama.com))

### Pull Required Local Models
Open your terminal and pull the models used in this project:

```bash
# LLM for reasoning and multi-query generation
ollama pull llama3.2

# Embedding model for vectorizing PDF text
ollama pull nomic-embed-text

```

---

## 🚀 Getting Started

### 1. Clone or Set Up the Project

Create a new directory for your project and copy the application script into a file named `app.py`.

### 2. Install Dependencies

Install the required packages using `pip`:

```bash
pip install streamlit langchain langchain-community langchain-ollama langchain-text-splitters chromadb unstructured pdf2image pdfminer-six

```

> **Note:** `UnstructuredPDFLoader` may require system-level dependencies like `libmagic` or `poppler` depending on your OS. If you face installation issues, you can substitute it with `PyPDFLoader` (`pip install pypdf`).

### 3. Run the Application

Start the Streamlit server from your terminal:

```bash
streamlit run app.py

```

---

## 📖 How to Use

1. **Launch the App:** Open the local URL provided by Streamlit (usually `http://localhost:8501`).
2. **Upload a PDF:** Use the sidebar on the left to upload your document. Wait for the `PDF Loaded!` success message.
3. **Chat:** Ask questions about your document in the input box at the bottom. The system will retrieve context locally and generate an accurate response based *only* on the document contents.

---

## 🧠 Tech Stack

* **Frontend:** [Streamlit](https://streamlit.io/)
* **Orchestration:** [LangChain](https://www.langchain.com/)
* **Vector Database:** [ChromaDB](https://www.trychroma.com/)
* **Local Models (via Ollama):**
* **LLM:** `llama3.2` (3B parameter lightweight model)
* **Embeddings:** `nomic-embed-text` (High-performing context text embedding)



```

```