from math import log1p
from svg_common import group, rect


def render(c, data):
    body = c.title("./stats.sh")
    values = [data[k] for k in ("commits", "prs", "issues", "stars", "repositories")]
    peak = max([1] + [v for v in values if v is not None])
    mobile = c.w < 600
    slot = (c.w - 30) // 5
    for i, (name, value) in enumerate(
        zip(["Commits", "PRs", "Issues", "Stars", "Repos"], values)
    ):
        x = 15 + slot * i + slot // 2
        n = max(1, round(10 * log1p(value) / log1p(peak))) if value else 0
        for j in range(10):
            for k in range(3):
                a, b = x - 26 + k * 18, 265 - j * 18
                body += rect(a, b, 15, 15, c.surface)
                if j < n:
                    body += group(
                        rect(a, b, 15, 15, c.blue[1 + j // 3]),
                        i * 0.16 + j * 0.19,
                        "pop",
                    )
        body += group(
            c.text(
                x,
                95,
                "N/A" if value is None else f"{value:,}",
                21 if mobile else 26,
                c.ink,
                True,
                "middle",
            ),
            i * 0.16 + n * 0.19,
        )
        body += c.text(x, 310, name, 16 if mobile else 20, c.accent, True, "middle")
    y = 350
    for line in [
        "Public GitHub search · authored commits on default branches, PRs and issues.",
        "Stars received and repositories owned · public repos including forks.",
        f"Log scale · {data['date']}",
    ]:
        text, y = c.paragraph(
            22, y, line, 46 if mobile else 95, 16 if mobile else 17, 23, color=c.muted
        )
        body += text
    return c.svg("Public GitHub statistics", body, y + 4)


def activity(c, data):
    body = c.title("./activity.sh")
    days = len(data["days"])
    cur, longest, best = (
        data["current_streak"],
        data["longest_streak"],
        data["best_day"],
    )

    def dates(s):
        return f'{s["start"]} – {s["end"]}' if s["length"] else "No active days"

    tiles = [
        ("Contributions", data["total_contributions"], f"{days} calendar days"),
        (
            "Active days",
            data["active_days"],
            f'{data["active_days"]/days:.0%} of period',
        ),
        ("Current streak", cur["length"], dates(cur)),
        ("Longest streak", longest["length"], dates(longest)),
        ("Best day", best["count"], best["date"]),
        ("Avg / active day", data["avg_per_active_day"], "contributions"),
    ]
    cols = 2 if c.w < 600 else 3
    w = (c.w - 36) // cols
    for i, (title, val, detail) in enumerate(tiles):
        x, y = 22 + i % cols * w, 80 + i // cols * 114
        tile = rect(x, y, w - 8, 106, c.surface, 10)
        tile += c.text(x + 12, y + 25, title, 17, c.muted, True)
        tile += c.text(x + 12, y + 63, val, 32, c.accent, True)
        tile += c.text(x + 12, y + 89, detail, 14 if cols == 2 else 17)
        body += group(tile, i * 0.18)
    y += 145
    body += c.text(24, y, "Monthly contributions", 19, c.ink, True)
    monthly = data["monthly"]
    peak = max(m["total"] for m in monthly) or 1
    slot = (c.w - 40) / len(monthly)
    for i, m in enumerate(monthly):
        x = round(20 + (i + 0.5) * slot)
        h = round(90 * m["total"] / peak)
        bar = rect(
            x - 9, y + 142 - h, 18, h, c.accent if m["total"] == peak else c.blue[2]
        )
        body += group(
            bar + c.text(x, y + 134 - h, m["total"], 15, c.ink, True, "middle"),
            1 + i * 0.08,
        )
        label = "JFMAMJJASOND"[int(m["month"][5:]) - 1]
        body += c.text(x, y + 165, label, 16, c.muted, True, "middle")
    return c.svg("Contribution metrics and monthly totals", body, y + 190, 20)
