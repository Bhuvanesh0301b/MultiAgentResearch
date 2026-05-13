import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv("D:/MultiAgentResearch/.env")

class BaseAgent:
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
        self.max_tokens = int(os.getenv("MAX_TOKENS", 4096))

    def run(self, user_message: str) -> str:
        print(f"[{self.name}] Processing...")
        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=self.max_tokens,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ]
        )
        return response.choices[0].message.content or ""