from smolagents import tool, DuckDuckGoSearchTool
import requests
from .errors import BadRequestError

search_tool = DuckDuckGoSearchTool()


@tool
def fetch_contributors(repo: str) -> list:
    """Fetch contributors for a GitHub repository.
    Args:
        repo: Repository in 'owner/name' format.
    """
    parts = repo.split("/")
    if len(parts) != 2 or not all(parts):
        raise BadRequestError("Repository must use 'owner/name' format")

    url = f"https://api.github.com/repos/{repo}/contributors"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return [(c["login"], c["contributions"]) for c in resp.json()[:20]]
