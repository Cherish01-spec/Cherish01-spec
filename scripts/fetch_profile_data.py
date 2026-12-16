"""Read only public GitHub data. Fail the refresh on incomplete results."""

from collections import Counter
from datetime import datetime, timezone
import json
import os
from urllib.request import Request, urlopen

USER = "Cherish01-spec"


def api(path):
    headers = {
        "User-Agent": "ProfileAudit/1.0",
        "Accept": "application/vnd.github+json",
    }
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(
        Request("https://api.github.com/" + path, headers=headers), timeout=30
    ) as r:
        return json.load(r)


def search(endpoint, extra=""):
    result = api(f"search/{endpoint}?q=author:{USER}+is:public{extra}&per_page=1")
    if result["incomplete_results"]:
        raise ValueError("Incomplete search results")
    return result["total_count"]


def fetch():
    repos = {}
    page = 1
    while True:
        batch = api(f"users/{USER}/repos?per_page=100&page={page}")
        for r in batch:
            if r["private"] or r["owner"]["login"] != USER:
                raise ValueError("Unexpected repository")
            repos[r["name"]] = r
        if len(batch) < 100:
            break
        page += 1
    if not repos or len(repos) != api(f"users/{USER}")["public_repos"]:
        raise ValueError("Incomplete public repository list")
    languages = Counter()
    for name, repo in repos.items():
        if not repo["fork"]:
            languages.update(api(f"repos/{USER}/{name}/languages"))
    if not languages or any(type(v) != int or v <= 0 for v in languages.values()):
        raise ValueError("Invalid language bytes")
    stats = dict(
        date=datetime.now(timezone.utc).date().isoformat(),
        commits=search("commits"),
        prs=search("issues", "+is:pr"),
        issues=search("issues", "+is:issue"),
        stars=sum(r["stargazers_count"] for r in repos.values()),
        repositories=len(repos),
    )
    return stats, dict(languages.most_common()), set(repos)


if __name__ == "__main__":
    print(fetch())
