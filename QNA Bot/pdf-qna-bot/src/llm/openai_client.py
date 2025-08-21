from langchain import OpenAI

class OpenAIClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.llm = OpenAI(api_key=self.api_key)

    def generate_answer(self, prompt):
        response = self.llm(prompt)
        return response['choices'][0]['text'].strip() if 'choices' in response else None