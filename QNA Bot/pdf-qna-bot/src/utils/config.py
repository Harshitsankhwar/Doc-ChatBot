# Configuration settings and constants used throughout the application

import os

class Config:
    # OpenAI API settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = "text-davinci-003"  # or any other model you prefer

    # Hugging Face API settings
    HF_API_KEY = os.getenv("HF_API_KEY")
    HF_MODEL = "distilbert-base-uncased"  # or any other model you prefer

    # FAISS index settings
    FAISS_INDEX_PATH = "faiss_index.bin"

    # PDF ingestion settings
    PDF_CHUNK_SIZE = 512  # Number of tokens per chunk
    PDF_OVERLAP_SIZE = 50  # Number of tokens to overlap between chunks

    # Streamlit settings
    STREAMLIT_PORT = 8501
    STREAMLIT_TITLE = "PDF QnA Bot"