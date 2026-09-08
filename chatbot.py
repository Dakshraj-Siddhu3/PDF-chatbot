import streamlit as st
from model import get_model
from pdf_processor import extracting_text
from chunks import chunkmaker
from embeddings import embeddings
from retrieval import retrieve
from llm import generate_answer
import os

@st.cache_resource  
def load_model():
    return get_model()

model = load_model()

if "chunks" not in st.session_state:
    st.session_state.chunks = None
if "chunk_embeddings" not in  st.session_state:
    st.session_state.chunk_embeddings = None
if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

def reset_pdf():# reset function
    st.session_state.chunks = None
    st.session_state.chunk_embeddings = None
    st.session_state.uploader_key += 1
    if os.path.exists("temp.pdf"):
        os.remove("temp.pdf")

st.title("PDF chatbot")
uploaded_file= st.file_uploader("Upload pdf: ",
        type = "pdf"
        ,key=f"pdf_uploader_{st.session_state.uploader_key}")

if uploaded_file:
    if st.session_state.chunks is None:
        with st.spinner("Processing your PDF..."):
            with open("temp.pdf","wb") as f:
                f.write(uploaded_file.getbuffer())

            text = extracting_text("temp.pdf")
            chunks = chunkmaker(text,chunk_size=500,overlap=150)
            chunk_embeddings = embeddings(chunks,model)

            st.session_state.chunks = chunks
            st.session_state.chunk_embeddings = chunk_embeddings

    question = st.text_input("Ask a question: ")

    if question :
        result = retrieve(
            question,
            st.session_state.chunks,
            st.session_state.chunk_embeddings,
            3,model
            )
        
        with st.spinner("Finding answer...."):
            answer = generate_answer(question,result)
            st.success(answer)

if st.button("reset pdf"):
    reset_pdf()
    st.rerun()