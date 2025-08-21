from openai import OpenAI

class OpenAIEmbeddings:
    def __init__(self, model_name="text-embedding-ada-002"):
        self.model_name = model_name

    def embed_text(self, text):
        response = OpenAI.Embedding.create(
            input=text,
            model=self.model_name
        )
        embeddings = response['data'][0]['embedding']
        return embeddings

    def embed_texts(self, texts):
        return [self.embed_text(text) for text in texts]