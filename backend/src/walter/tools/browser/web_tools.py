"""Browser agent tools for web interactions."""
import httpx

class BrowserTools:
    """Operations for web research."""
    @staticmethod
    async def fetch(url: str) -> str:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url)
                return response.text[:5000] # Return truncated content for LLMs
        except Exception as e:
            return f"Error fetching URL: {e}"
