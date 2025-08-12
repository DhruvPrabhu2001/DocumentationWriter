import os
import requests

GITHUB_API_URL = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github.html+json",
}


def list_docs(owner: str, repo: str, branch: str = "main") -> list[str]:
    """
    List markdown files under /docs and the root README in a GitHub repo.
    Returns a list of file paths.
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
                if doc["type"] == "file" and doc["name"].endswith((".md", ".markdown")):
                    paths.append(doc["path"])
    return paths


def fetch_doc_content(owner: str, repo: str, path: str, branch: str = "main") -> str:
    """
    Fetch raw markdown content for the given file path via GitHub API.
    """
    headers = {"Accept": "application/vnd.github.raw"}
    params = {"ref": branch}
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/contents/{path}"
    resp = requests.get(url, headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.text
