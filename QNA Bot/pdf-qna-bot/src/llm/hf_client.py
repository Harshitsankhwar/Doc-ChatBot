from langchain import HuggingFaceHub
from langchain.llms import LLMChain
from langchain.prompts import PromptTemplate

class HFClient:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.llm = HuggingFaceHub(model_name=self.model_name)

    def generate_answer(self, question: str, context: str) -> str:
        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="Context: {context}\n\nQuestion: {question}\n\nAnswer:"
        )
        chain = LLMChain(llm=self.llm, prompt=prompt)
        answer = chain.run(context=context, question=question)
        return answer