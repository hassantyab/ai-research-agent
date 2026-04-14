import os
import io
import contextlib
import httpx
from bs4 import BeautifulSoup
from tavily import TavilyClient
from langchain_core.tools import tool

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_search(query: str) -> str:
    """Search the web for current information on any topic."""
    results = tavily.search(query=query, max_results=3)
    return "\n\n".join([r["content"] for r in results["results"]])


@tool
def fetch_url(url: str) -> str:
    """Fetch and read the text content of a webpage given its URL."""
    resp = httpx.get(url, timeout=10, follow_redirects=True)
    soup = BeautifulSoup(resp.text, "html.parser")
    return soup.get_text(separator="\n", strip=True)[:3000]


@tool
def python_repl(code: str) -> str:
    """Execute Python code and return the printed output. Useful for calculations and data analysis."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(code, {})
        return buf.getvalue() or "Code ran successfully with no output."
    except Exception as e:
        return f"Error: {e}"
