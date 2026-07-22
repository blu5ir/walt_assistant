import openai
from typing import List, Generator, Dict, Any
from .base import BaseProvider, Message

class CustomOpenAIProvider(BaseProvider):
    name: str = "custom_openai"
    supports_tools: bool = True

    def __init__(self, model: str = "auto/claude-opus", api_key: str = "sk-d7b3cd2521b2371f-37d50a-a8a52a78", base_url: str = "http://localhost:20128/v1", **kwargs):
        super().__init__(model=model, api_key=api_key, **kwargs)
        self.client = openai.OpenAI(api_key=api_key, base_url=base_url)
        self.task_model_map: Dict[str, str] = {
            "chat": model,
            "coding": model,
            "vision": model,
        }

    def chat(self, messages: List[Message], system: str = None, stream: bool = True, task: str = "chat") -> Generator[str, None, None] | str:
        target_model = self.task_model_map.get(task, self.model)

        openai_messages = []
        if system:
            openai_messages.append({"role": "system", "content": system})
        for msg in messages:
            openai_messages.append({"role": msg.role, "content": msg.content})

        res = self.client.chat.completions.create(
            model=target_model,
            messages=openai_messages,
            stream=stream
        )

        if stream:
            def _stream_gen():
                for chunk in res:
                    if chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content
            return _stream_gen()
        else:
            return res.choices[0].message.content

    def list_models(self) -> List[str]:
        return [self.model]
