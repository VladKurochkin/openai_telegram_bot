import asyncio
import sys
from openai import AsyncOpenAI
from config import OPENAI_API_KEY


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
        except Exception as e:
            print(f"Error: {e}")
            raise

async def main():
    client = OpenAiClient()
    reply = await client.ask("Hi, what's up? What is the capital of Ukraine?")
    print(reply)

#if __name__ == "__main__":
#   asyncio.run(main())

if __name__ == "__main__":
    if sys.platform.startswith("win"):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
