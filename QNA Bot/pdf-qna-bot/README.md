# PDF QnA Bot

This project is a PDF Question and Answer Bot that utilizes LangChain, FAISS, and OpenAI/HuggingFace language models to provide answers based on the content of uploaded PDF documents. The application features a user-friendly interface built with Streamlit, allowing users to upload PDFs and ask questions.

## Project Structure

```
pdf-qna-bot
├── src
│   ├── app.py                # Main Streamlit application logic
│   ├── ingestion              # Module for PDF ingestion
│   │   ├── pdf_loader.py      # Loads and chunks PDF documents
│   │   ├── text_splitter.py   # Splits text into manageable chunks
│   │   └── preprocess.py      # Preprocesses text chunks
│   ├── embeddings             # Module for generating embeddings
│   │   ├── openai_embeddings.py # OpenAI embeddings generation
│   │   └── hf_embeddings.py   # Hugging Face embeddings generation
│   ├── vectorstore           # Module for managing the FAISS index
│   │   └── faiss_index.py     # FAISS index management
│   ├── llm                   # Module for interfacing with LLMs
│   │   ├── openai_client.py   # OpenAI LLM client
│   │   └── hf_client.py       # Hugging Face LLM client
│   ├── chains                # Module for orchestrating QA process
│   │   └── qa_chain.py        # Question-answering chain
│   ├── utils                 # Utility functions and configurations
│   │   └── config.py          # Configuration settings
│   └── types                 # Type definitions
│       └── schemas.py         # Data schemas
├── scripts                   # Scripts for automation
│   └── ingest_pdfs.py         # Automates PDF ingestion
├── tests                     # Unit tests
│   └── test_ingest.py         # Tests for PDF ingestion functionality
├── requirements.txt          # Project dependencies
├── pyproject.toml           # Project metadata and dependencies
├── .env.example              # Example environment variables
├── Dockerfile                # Docker image instructions
└── README.md                 # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd pdf-qna-bot
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables by copying `.env.example` to `.env` and filling in the necessary values.

## Usage

1. Run the Streamlit application:
   ```
   streamlit run src/app.py
   ```

2. Upload your PDF documents through the interface.

3. Ask questions related to the content of the uploaded PDFs, and receive AI-generated answers.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.