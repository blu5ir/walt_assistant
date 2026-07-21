import ollama
from typing import List, Generator
from .base import BaseProvider, Message

class OllamaProvider(BaseProvider):
    name: str = "ollama"
    supports_tools: bool = True

    def __init__(self, model: str = "qwen2.5:7b", host: str = "http://localhost:11434", **kwargs):
        super().__init__(model=model, **kwargs)
        self.host = host
        self.client = ollama.Client(host=host)

    def chat(self, messages: List[Message], system: str = None, stream: bool = True) -> Generator[str, None, None] | str:
        ollama_messages = []
        if system:
            ollama_messages.append({"role": "system", "content": system})

        for msg in messages:
            ollama_messages.append({"role": msg.role, "content": msg.content})

        res = self.client.chat(model=self.model, messages=ollama_messages, stream=stream)
        if stream:
            def _stream_gen():
                for chunk in res:
                    yield chunk['message']['content']
            return _stream_gen()
        else:
            return res['message']['content']
