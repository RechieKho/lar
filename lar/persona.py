from ollama import Client

class Persona(object):
    """
    A Large Language Model (LLM) persona.
    """

    def __init__(self, context: str = "You are a helpful assistant", ollama_host: str = "http://localhost:11434"):
        self.context = context

        self._client = Client(host=ollama_host)

    def __call__(self, prompt: str) -> str:
        """
        Generate a response based on the prompt and the persona's context.
        """

        response = self._client.chat(
            model="llama3.2",
            messages=[
                {"role": "system", "content": self.context},
                {"role": "user", "content": prompt}
            ]
        )

        return response['message']['content'].strip()