import openai

openai.api_key = 'YOUR_OPENAI_API_KEY'

class ChatAgent:
    def __init__(self):
        pass

    def ask(self, question):
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": question}]
        )
        return response.choices[0].message.content
