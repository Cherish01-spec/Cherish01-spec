"""Public GitHub commit history. Keep only fields displayed by the profile."""

import re
from datetime import datetime, timezone
from html import escape
from fetch_profile_data import USER, api


def fetch_log():
    rows = []
    seen = set()
    page = 1
    while True:
        result = api(
            f"search/commits?q=author:{USER}+is:public&sort=author-date&order=desc&per_page=100&page={page}"
        )
        if page == 1:
            total = result["total_count"]
        if (
            result["incomplete_results"]
            or result["total_count"] != total
            or not result["items"]
        ):
            raise ValueError("Incomplete commit history")
        for item in result["items"]:
            repo = item["repository"]
            key = (repo["full_name"], item["sha"])
            if (
                repo["private"]
                or key in seen
                or not re.fullmatch(r"[\w.-]+/[\w.-]+", key[0])
                or not re.fullmatch("[a-f0-9]{40}", key[1])
            ):
                raise ValueError("Unexpected commit result")
            seen.add(key)
            commit = item["commit"]
            stamp = datetime.fromisoformat(
                commit["author"]["date"].replace("Z", "+00:00")
            )
            rows.append(
                dict(
                    date=stamp.astimezone(timezone.utc).date().isoformat(),
                    repo=key[0],
                    sha=key[1],
                    subject=commit["message"].partition("\n")[0].strip()
                    or "(no subject)",
                )
            )
        if len(rows) == total:
            return rows
        if page >= 10 or len(rows) > total:
            raise ValueError(
                "Commit search limit exceeded, preserving last complete snapshot"
            )
        page += 1


def history(rows):
    sections = ['<h3 align="center">Public commit history</h3>']
    for year in sorted({r["date"][:4] for r in rows}, reverse=True):
        lines = [f"<details><summary><strong>{year}</strong></summary>", "<ul>"]
        for r in rows:
            if r["date"][:4] != year:
                continue
            url = f'https://github.com/{r["repo"]}/commit/{r["sha"]}'
            lines.append(
                f'<li><code>{r["date"]}</code> <a href="{url}"><code>{r["sha"][:7]}</code></a> '
                f'{escape(r["subject"])} · <small>{escape(r["repo"])}</small></li>'
            )
        sections.append("\n".join(lines + ["</ul>", "</details>"]))
    return "\n\n".join(sections)
