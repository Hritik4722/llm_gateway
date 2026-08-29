from providers.openrouter import OpenrouterProvider
from providers.groq import GroqProvider
from providers.chatgpt import OpenaAiProvider



MODEL_MAP ={
    "llama-3.3-70b-versatile": GroqProvider,
    "qwen/qwen3-coder-30b-a3b-instruct" : OpenrouterProvider,
    "gpt-4o": OpenaAiProvider,
    "meta-llama/llama-prompt-guard-2-86m":GroqProvider
}

class Router:

    def get_provider(self, model):

        provider_class = MODEL_MAP.get(model)

        if not provider_class:
            raise ValueError( f"model is not supported")

        return provider_class()
