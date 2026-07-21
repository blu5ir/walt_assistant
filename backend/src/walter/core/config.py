"""Walter AI Core Configuration."""

from dataclasses import dataclass, field
from typing import Dict, Optional

@dataclass
class WalterConfig:
    """Central configuration for Walter AI."""

    # LLM Provider
    provider: str = "ollama"
    model_chat: str = "qwen3:8b"
    model_code: str = "qwen2.5-coder:7b"
    model_vision: str = "qwen2.5-vl:7b"
    ollama_host: str = "http://localhost:11434"

    # Voice
    wake_word: str = "walter"
    stt_engine: str = "faster-whisper"
    tts_engine: str = "piper"

    # Memory
    memory_db: str = "memory/walter.db"
    vector_db: str = "memory/chroma_db"

    # Agent
    max_agent_iterations: int = 15
    agent_timeout: int = 120

    # Performance
    startup_target_seconds: float = 5.0
    wake_latency_ms: int = 300
    voice_response_ms: int = 2000

    # Security
    confirm_before_delete: bool = True
    confirm_before_install: bool = True
    confirm_shell_commands: bool = True

    # UI
    theme: str = "cyber-purple"
    avatar_model: str = "assets/avatar.glb"
    glassmorphism: bool = True

    # Registered sub-agents
    registered_agents: Dict[str, str] = field(default_factory=lambda: {
        "CodingAgent": "Handles code generation, debugging, and review.",
        "MemoryAgent": "Stores and retrieves user facts, preferences, and history.",
        "BrowserAgent": "Searches the web, reads pages, and automates browsers.",
        "FileAgent": "Reads, writes, and manages files and folders.",
        "TerminalAgent": "Executes shell commands safely.",
        "VisionAgent": "Understands screenshots, images, and screen content.",
        "PlannerAgent": "Decomposes complex tasks and delegates to other agents.",
    })
