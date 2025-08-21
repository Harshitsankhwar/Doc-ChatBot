import os
import sys
from src.ingestion.pdf_loader import load_pdfs
from src.ingestion.text_splitter import split_text
from src.ingestion.preprocess import preprocess_text
from src.embeddings.openai_embeddings import generate_openai_embeddings
from src.embeddings.hf_embeddings import generate_hf_embeddings
from src.vectorstore.faiss_index import create_faiss_index

def ingest_pdfs(pdf_directory):
    if not os.path.exists(pdf_directory):
        print(f"Directory {pdf_directory} does not exist.")
        sys.exit(1)

    pdf_files = [f for f in os.listdir(pdf_directory) if f.endswith('.pdf')]
    if not pdf_files:
        print("No PDF files found in the directory.")
        return

    all_chunks = []
    for pdf_file in pdf_files:
        pdf_path = os.path.join(pdf_directory, pdf_file)
        print(f"Processing {pdf_path}...")
        text = load_pdfs(pdf_path)
        chunks = split_text(text)
        preprocessed_chunks = preprocess_text(chunks)
        all_chunks.extend(preprocessed_chunks)

    print("Generating embeddings...")
    openai_embeddings = generate_openai_embeddings(all_chunks)
    hf_embeddings = generate_hf_embeddings(all_chunks)

    print("Creating FAISS index...")
    create_faiss_index(openai_embeddings)

    print("Ingestion complete.")

if __name__ == "__main__":
    pdf_directory = sys.argv[1] if len(sys.argv) > 1 else './pdfs'
    ingest_pdfs(pdf_directory)