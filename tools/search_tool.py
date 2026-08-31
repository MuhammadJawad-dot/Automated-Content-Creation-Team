from tavily import TavilyClient
from crewai.tools import tool

from config import TAVILY_API_KEY


tavily_client = TavilyClient(
    api_key=TAVILY_API_KEY
)


@tool("Web Search")
def web_search(query: str) -> str:
    """
    Search the web for reliable and current information.

    Args:
        query: The search query.

    Returns:
        Search results containing titles, URLs, and content.
    """

    try:

        response = tavily_client.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = []

        for result in response.get("results", []):

            title = result.get("title", "")
            url = result.get("url", "")
            content = result.get("content", "")

            results.append(
                f"""
TITLE:
{title}

URL:
{url}

CONTENT:
{content}
"""
            )

        if not results:
            return "No search results were found."

        return "\n-------------------------\n".join(results)

    except Exception as e:

        return f"Web search failed: {str(e)}"