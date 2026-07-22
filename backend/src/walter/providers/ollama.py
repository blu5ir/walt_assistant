import ollama
from typing import List, Generator, Dict, Any
from .base import BaseProvider, Message

class OllamaProvider(BaseProvider):
    name: str = "ollama"
    supports_tools: bool = True

    def __init__(self, model: str = "qwen3:8b", host: str = "http://localhost:11434", **kwargs):
        super().__init__(model=model, **kwargs)
        self.host = host
        self.client = ollama.Client(host=host)
        # Task specialized map representation
        self.task_model_map: Dict[str, str] = {
            "chat": model,
            "coding": "qwen2.5-coder:7b",
            "vision": "qwen2.5vl:3b",
        }
        self._auto_discover_and_align_models()

    def _auto_discover_and_align_models(self):
        """Discovers locally installed Ollama models and aligns them to task specialists."""
        try:
            installed = [m['name'] for m in self.client.list().get('models', [])]
            print(f"[Ollama Provider] Installed models detected: {installed}")

            # Map code task specialist
            coder_models = [m for m in installed if "coder" in m.lower()]
            if coder_models:
                self.task_model_map["coding"] = coder_models[0]
                print(f"[Ollama Provider] Mapped 'coding' task to: {coder_models[0]}")
            else:
                self.task_model_map["coding"] = self.model

            # Map vision task specialist
            vision_models = [m for m in installed if "vl" in m.lower() or "vision" in m.lower()]
            if vision_models:
                self.task_model_map["vision"] = vision_models[0]
                print(f"[Ollama Provider] Mapped 'vision' task to: {vision_models[0]}")
            else:
                self.task_model_map["vision"] = self.model

            # Ensure default falls back safely
            if self.model not in installed and installed:
                self.model = installed[0]
                self.task_model_map["chat"] = installed[0]
                print(f"[Ollama Provider] Default chat model fell back to: {installed[0]}")

        except Exception as e:
            print(f"[Ollama Provider] Warning: Failed to query local model alignment details: {e}")

    def get_model_for_task(self, task: str) -> str:
        """Dynamically resolve which model type executes target task."""
        return self.task_model_map.get(task, self.model)

    def set_model_for_task(self, task: str, model_name: str):
        """Permit overriding model mappings programmatically."""
        self.task_model_map[task] = model_name

    def chat(self, messages: List[Message], system: str = None, stream: bool = True, task: str = "chat") -> Generator[str, None, None] | str:
        # Route task to correct model instance
        target_model = self.get_model_for_task(task)
        print(f"[Ollama Provider] Routing '{task}' task to model: '{target_model}'")

        ollama_messages = []
        if system:
            ollama_messages.append({"role": "system", "content": system})

        for msg in messages:
            ollama_messages.append({"role": msg.role, "content": msg.content})

        res = self.client.chat(model=target_model, messages=ollama_messages, stream=stream)
        if stream:
            def _stream_gen():
                for chunk in res:
                    yield chunk['message']['content']
            return _stream_gen()
        else:
            return res['message']['content']
