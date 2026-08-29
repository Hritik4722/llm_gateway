import httpx
from providers.base import LLMProvider, ProviderError


class GroqProvider(LLMProvider):

    async def chat(self, model : str, messages : list[dict] , temperature : int, api_key : str):
        model = model.lower()
        async with httpx.AsyncClient() as client:
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }

            json_data={
                "model":model,
                "messages" : messages,
                "temperature" : temperature,
            }

            response = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json=json_data
            )

        if response.is_error:
            raise ProviderError(
                status_code=response.status_code,
                provider="groq",
                message=response.text
            )

        data = response.json()

        return {
            "content" : data["choices"][0]["message"]["content"],
            "model" : data["model"],
            "provider" : "openrouter",
            "usage" : data["usage"]
        }
