import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def web_search(query: str) -> str:
    """Search the web and return relevant information."""

    response = tavily_client.search(
        query=query,
        max_results=5
    )

    results = response.get("results", [])

    if not results:
        return "No relevant information found."

    formatted_results = []

    for result in results:
        title = result.get("title", "")
        content = result.get("content", "")
        url = result.get("url", "")

        formatted_results.append(
            f"Title: {title}\n"
            f"Content: {content}\n"
            f"URL: {url}"
        )

    return "\n\n".join(formatted_results)