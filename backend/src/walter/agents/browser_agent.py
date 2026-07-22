from .sub_agent import SubAgent

from ..tools import TOOL_MAP

class BrowserAgent(SubAgent):
    def __init__(self, provider, tools: dict = None):
        super().__init__("BrowserAgent", provider, tools or {}, system_hint="You are a browser automation expert.")
        self.tool_executor = type('Executor', (), {'execute_single': lambda self, *args: "Browser execution..."})()
