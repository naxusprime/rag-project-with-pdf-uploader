import streamlit as st
import os
import tempfile
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama.chat_models import ChatOllama
from langchain_core.runnables import RunnablePassthrough
from langchain_classic.retrievers import MultiQueryRetriever

# --- Page Config ---
st.set_page_config(page_title="PDF AI Assistant", layout="wide")
st.title("🤖 Chat with your PDF")

# --- Initialize Session State ---
# This keeps your data alive when the app reruns
if "vector_db" not in st.session_state:
    st.session_state.vector_db = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Sidebar: Upload Section ---
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF", type="pdf")
    
    if uploaded_file and st.session_state.vector_db is None:
        with st.spinner("Processing PDF... Please wait."):
            # Save to temp file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name

            # Load and Split
            loader = UnstructuredPDFLoader(tmp_path)
            data = loader.load()
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            chunks = text_splitter.split_documents(data)

            # Create Vector DB
            st.session_state.vector_db = Chroma.from_documents(
                documents=chunks,
                embedding=OllamaEmbeddings(model="nomic-embed-text"),
                collection_name="local-rag"
            )
            os.remove(tmp_path)
            st.success("PDF Loaded! You can now ask questions.")

# --- Chat Interface ---

# 1. Display Chat History
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 2. Ask Question Box (This is the chat_input)
if user_query := st.chat_input("Type your question here..."):
    # Add user message to UI
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate Response
    if st.session_state.vector_db is not None:
        with st.chat_message("assistant"):
            with st.spinner("Searching document..."):
                # Define LLM and Chain
                llm = ChatOllama(model="llama3.2")
                
                # Multi-Query Retrieval Logic
                QUERY_PROMPT = PromptTemplate(
                    input_variables=["question"],
                    template="Generate 2 different versions of the question: {question}"
                )
                retriever = MultiQueryRetriever.from_llm(
                    st.session_state.vector_db.as_retriever(), 
                    llm, 
                    prompt=QUERY_PROMPT
                )

                # RAG Chain
                template = "Answer based ONLY on context:\n{context}\nQuestion: {question}"
                prompt = ChatPromptTemplate.from_template(template)
                
                chain = (
                    {"context": retriever, "question": RunnablePassthrough()}
                    | prompt | llm | StrOutputParser()
                )
                
                # Get Result
                response = chain.invoke(user_query)
                st.markdown(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
    else:
        st.error("Please upload a PDF first in the sidebar!")