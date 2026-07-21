from .sub_agent import SubAgent

class BrowserAgent(SubAgent):
    def __init__(self, provider, tools: dict):
        super().__init__("BrowserAgent", provider, tools, system_hint="You are a browser automation expert.")

    async def run_subtask(self, subtask_description: str, context: str = "") -> str:
        # Simplistic routing:
        if "fetch" in subtask_description.lower():
            # Extract URL from task
            return await self.tool_executor.execute_single("web_fetch", {"url": subtask_description})
        return await self.tool_executor.execute_single("web_search", {"query": subtask_description})
