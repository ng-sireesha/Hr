import requests
from app.utils.config import Config


class LLMService:

    @staticmethod
    def generate_response(
        prompt: str
    ):

        response = requests.post(
           Config.OLLAMA_URL,
            json={
                "model": Config.MODEL_NAME,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        return result["response"]