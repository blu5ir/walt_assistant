"""
Walter AI — Web Search & Fetch Tool
Covers: DuckDuckGo search, URL fetching, summarisation-ready content.
"""

import httpx
from typing import Optional
import re


DDG_SEARCH_URL = "https://html.duckduckgo.com/html/"


def web_search(query: str, max_results: int = 5) -> str:
    """Search the web using DuckDuckGo and return formatted results.

    Args:
        query: The search query string.
        max_results: Maximum number of results to return.

    Returns:
        Formatted search results with title, url, and snippet.
    """
    try:
        headers = {"User-Agent": "Mozilla/5.0 (compatible; WalterAI/1.0)"}
        with httpx.Client(timeout=15, headers=headers, follow_redirects=True) as client:
            res = client.post(DDG_SEARCH_URL, data={"q": query})
            res.raise_for_status()
            html = res.text

        # Extract results via regex (light-weight, no BS4 dependency)
        results = []
        pattern = re.compile(
            r'<a rel="nofollow" class="result__a" href="([^"]+)"[^>]*>(.+?)</a>.*?'
            r'<a class="result__snippet"[^>]*>(.+?)</a>',
            re.DOTALL,
        )
        for m in pattern.finditer(html):
            url = m.group(1)
            title = re.sub(r'<[^>]+>', '', m.group(2)).strip()
            snippet = re.sub(r'<[^>]+>', '', m.group(3)).strip()
            results.append(f"[{title}]\n{url}\n{snippet}")
            if len(results) >= max_results:
                break

        if not results:
            return f"No results found for: {query}"
        return f"Search results for '{query}':\n\n" + "\n\n".join(results)

    except httpx.TimeoutException:
        return f"Search failed: Connection timed out."
    except Exception as e:
        return f"Search failed: {e}"


def web_fetch(url: str, max_chars: int = 8000) -> str:
    """Fetch the text content of a webpage.

    Args:
        url: URL to fetch.
        max_chars: Maximum characters to return (to fit LLM context).

    Returns:
        Plain-text page content truncated to max_chars.
    """
    try:
        if not url.startswith("http"):
            url = "https://" + url

        headers = {"User-Agent": "Mozilla/5.0 (compatible; WalterAI/1.0)"}
        with httpx.Client(timeout=15, headers=headers, follow_redirects=True) as client:
            res = client.get(url)
            res.raise_for_status()
            html = res.text

        # Strip tags and normalise whitespace
        text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'[ \t]+', ' ', text)
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())

        if len(text) > max_chars:
            text = text[:max_chars] + f"\n\n... [truncated at {max_chars} chars]"

        return f"Page content from {url}:\n\n{text}"

    except httpx.TimeoutException:
        return f"Fetch failed: Timed out loading {url}"
    except httpx.HTTPStatusError as e:
        return f"Fetch failed: HTTP {e.response.status_code} — {url}"
    except Exception as e:
        return f"Fetch failed: {e}"
