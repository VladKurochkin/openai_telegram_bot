from src.settings.config import OPENAI_API_KEY
from openai import AsyncOpenAI, OpenAIError
import logging

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

class OpenAiClient:
    def __init__(self):
        self._client = AsyncOpenAI(api_key=OPENAI_API_KEY)

    async def ask(self, user_message: str, system_prompt: str = "You are a helpful assistant") -> str:
        try:
            response = await self._client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ]
            )
            return response.choices[0].message.content
        except OpenAIError as e:
            logging.error(f"OpenAI Error (ask): {e}")
            raise

openai_client = OpenAiClient()

async def ask_gpt(user_input: str, prompt: str, *, context_label: str = "") -> str:
    try:
        logging.info(f"GPT запит [{context_label}]: {user_input}")
        response = await openai_client.ask(user_input, prompt)
        logging.info(f"GPT відповідь [{context_label}]: {response}")
        return response
    except Exception as e:
        logging.error(f"Помилка в ask_gpt [{context_label}]: {e}")
        return "Вибачте, сталася помилка. Спробуйте пізніше."