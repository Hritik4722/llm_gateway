from abc import ABC, abstractmethod

class LLMProvider(ABC):

    @abstractmethod
    async def chat(
        self,
        model : str,
        messages : list[dict] , 
        temperature : float,
        api_key : str
    ):
        pass

class ProviderError(Exception):
    def __init__(self, status_code, provider, message):
        self.message = message
        self.status_code=status_code
        self.provider=provider
        