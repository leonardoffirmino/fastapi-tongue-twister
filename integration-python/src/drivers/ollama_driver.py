import requests
import json


class OllamaDriver:
    def __init__(self, base_url="http://localhost:3001"):
        self.base_url = base_url
        self.endpoint = f"{self.base_url}/generate"

    def send_prompt(self, prompt: str) -> str:
        payload = {
            "user_prompt": prompt,
        }

        try:
            response = requests.post(
                self.endpoint,
                json=payload,
                headers={"Content-Type": "application/json"},
            )
            response.raise_for_status()
            return response.json().get("response", "Erro ao obter resposta")

        except requests.exceptions.RequestException as e:
            return f"Erro na comunicação com Ollama: {str(e)}"

        except json.JSONDecodeError:
            return "Erro ao processar resposta da LLM"
