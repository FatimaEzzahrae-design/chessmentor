
import requests


class LLMAgent:

    def __init__(self, model="qwen3:8b"):

        self.model = model
        self.api_url = "http://localhost:11434/api/generate"

    def generate_explanation(self, prompt):

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=1000
            )

            response.raise_for_status()

            result = response.json()

            return result["response"]

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Erreur de communication avec Ollama : {error}"
            )
