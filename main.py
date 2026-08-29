from routers import Router
import os
import json
import asyncio
from providers.base import ProviderError
from dotenv import load_dotenv

load_dotenv()

async def main():

    router = Router()

    provider = router.get_provider("meta-llama/llama-prompt-guard-2-86m")

    api_key = os.getenv("GROQ_API_KEY")
    messages =[{
        "role":"user",
        "content":"hey what is your name?" 
    }]
    model = "meta-llama/llama-prompt-guard-2-86m"
    # model = "qwen/qwen3-coder-30b-a3b-instruct"
    temperature = 0.3
    try:
        response = await provider.chat(model=model,messages=messages,temperature=temperature,api_key=api_key)
        print(response)
    except ProviderError  as e:
         print("Provider:", e.provider)
         print("Status:", e.status_code)
         print("Message:", e.message)
    

asyncio.run(main())