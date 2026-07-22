from typing import Dict, Any
from .sub_agent import SubAgent
from ..providers.base import BaseProvider

class CodingAgent(SubAgent):
    """Handles code generation, debugging, and review."""
    def __init__(self, provider: BaseProvider, tools: Dict[str, Any] = None):
        super().__init__("CodingAgent", provider, tools, system_hint="You are an expert software engineer. Generate, debug, and review code.")

class FileAgent(SubAgent):
    """Handles file system operations."""
    def __init__(self, provider: BaseProvider, tools: Dict[str, Any] = None):
        super().__init__("FileAgent", provider, tools, system_hint="You are a file system expert. Manage files and directories.")

class VisionAgent(SubAgent):
    """Handles screenshots and image understanding."""
    def __init__(self, provider: BaseProvider, tools: Dict[str, Any] = None):
        super().__init__("VisionAgent", provider, tools, system_hint="You have vision capabilities. Analyze images and screen content.")
