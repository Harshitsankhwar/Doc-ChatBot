from PyPDF2 import PdfReader

def load_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

def chunk_text(text, chunk_size=1000):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])
    return chunks

def load_and_chunk_pdf(file_path, chunk_size=1000):
    text = load_pdf(file_path)
    return chunk_text(text, chunk_size)