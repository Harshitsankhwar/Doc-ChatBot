from langchain.embeddings import OpenAIEmbeddings, HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI, HuggingFaceHub

class QAChain:
    def __init__(self, embedding_model='openai', llm_model='openai'):
        self.embedding_model = self._initialize_embedding_model(embedding_model)
        self.llm_model = self._initialize_llm_model(llm_model)
        self.vectorstore = FAISS(embedding_function=self.embedding_model)

    def _initialize_embedding_model(self, model_type):
        if model_type == 'openai':
            return OpenAIEmbeddings()
        elif model_type == 'huggingface':
            return HuggingFaceEmbeddings()
        else:
            raise ValueError("Unsupported embedding model type. Choose 'openai' or 'huggingface'.")

    def _initialize_llm_model(self, model_type):
        if model_type == 'openai':
            return OpenAI()
        elif model_type == 'huggingface':
            return HuggingFaceHub()
        else:
            raise ValueError("Unsupported LLM model type. Choose 'openai' or 'huggingface'.")

    def add_documents(self, documents):
        embeddings = self.embedding_model.embed_documents(documents)
        self.vectorstore.add_documents(embeddings)

    def answer_question(self, question):
        retrieval_qa = RetrievalQA(llm=self.llm_model, retriever=self.vectorstore.as_retriever())
        return retrieval_qa.run(question)