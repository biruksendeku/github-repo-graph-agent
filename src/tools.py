from smolagents import tool, DuckDuckGoSearchTool
import requests

search_tool = DuckDuckGoSearchTool()


@tool
def fetch_contributors(repo: str) -> list:
    """Fetch contributors for a GitHub repository.
    Args:
        repo: Repository in 'owner/name' format.
    """
    url = f"https://api.github.com/repos/{repo}/contributors"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return [(c["login"], c["contributions"]) for c in resp.json()[:20]]
