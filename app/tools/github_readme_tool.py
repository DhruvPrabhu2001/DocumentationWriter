import os
from crewai.tools import BaseTool
import requests
from typing import List

# Constants assumed to be defined elsewhere or injected
GITHUB_API_URL = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {TOKEN}"}


class GitHubDocsListerTool(BaseTool):
    name: str = "github_docs_lister"
    description: str = (
        "Lists all markdown files in the /docs folder and the root README "
        "from a given GitHub repository."
    )

    def _run(self, owner: str, repo: str, branch: str = "main") -> List[str]:
        """
        Args:
            owner (str): GitHub repo owner (e.g., 'openai')
            repo (str): GitHub repository name (e.g., 'gpt-docs')
            branch (str): Branch to target (default 'main')

        Returns:
            List[str]: List of markdown file paths
        """
        params = {"ref": branch}
        paths = []

        # 1. List root contents
        root_url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/contents"
        resp = requests.get(root_url, headers=HEADERS, params=params)
        resp.raise_for_status()
        for item in resp.json():
            name = item["name"].lower()
            if item["type"] == "file" and name.startswith("readme"):
                paths.append(item["path"])
            if item["type"] == "dir" and name == "docs":
                # 2. Recurse into /docs
                docs_url = item["url"]
                docs_resp = requests.get(docs_url, headers=HEADERS, params=params)
                docs_resp.raise_for_status()
                for doc in docs_resp.json():
                    if doc["type"] == "file" and doc["name"].endswith(
                        (".md", ".markdown")
                    ):
                        paths.append(doc["path"])
        return paths


class GitHubDocContentFetcherTool(BaseTool):
    name: str = "github_doc_content_fetcher"
    description: str = (
        "Fetches the raw markdown content of a specified file from a GitHub repository "
        "using its path, owner, repo name, and branch."
    )

    def _run(self, owner: str, repo: str, path: str, branch: str = "main") -> str:
        """
        Args:
            owner (str): GitHub username or organization
            repo (str): Repository name
            path (str): Path to the file (e.g., 'docs/index.md')
            branch (str): Branch name (default 'main')

        Returns:
            str: Raw markdown content of the specified file
        """
        params = {"ref": branch}
        url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/contents/{path}"
        resp = requests.get(url, headers=HEADERS, params=params)
        resp.raise_for_status()
        return resp.text
