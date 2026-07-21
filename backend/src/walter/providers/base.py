from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Dict, Any, Generator, Optional

@dataclass
class Message:
    role: str  # user, assistant, system, tool
    content: str

class BaseProvider(ABC):
    name: str = "base"
    supports_tools: bool = False

    def __init__(self, model: str = None, api_key: str = None, **kwargs):
        self.model = model
        self.api_key = api_key
        self.kwargs = kwargs

    @abstractmethod
    def chat(self, messages: List[Message], system: str = None, stream: bool = True) -> Generator[str, None, None] | str:
        pass

    def chat_with_tools(self, messages: List[Message], system: str = None, tools: List[dict] = None) -> Any:
        raise NotImplementedError(f"{self.name} does not support native tool calling")
