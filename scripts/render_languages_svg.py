from svg_common import rect, group


def allocate(counts):
    total = sum(counts)
    base = [v * 100 // total for v in counts]
    order = sorted(
        range(len(counts)), key=lambda i: counts[i] * 100 % total, reverse=True
    )
    for i in order[: 100 - sum(base)]:
        base[i] += 1
    return base


def render(c, data, date):
    mobile = c.w < 600
    colors = [
        c.blue[1],
        c.blue[3],
        c.blue[4],
        c.blue[2],
        c.ink,
        "#45709a" if c.light else "#3056a0",
        c.muted,
    ]
    rows = list(data.items())
    if len(rows) > 7:
        rows = rows[:6] + [("Other", sum(v for _, v in rows[6:]))]
    total = sum(data.values())
    body = c.title("./languages.sh")
    cell = 23 if mobile else 24
    left, top = (c.w - cell * 10) // 2 if mobile else 28, 86
    x, y = (26, top + cell * 10 + 30) if mobile else (320, 104)
    pos = 0
    for i, ((name, v), n) in enumerate(zip(rows, allocate([v for _, v in rows]))):
        for _ in range(n):
            body += group(
                rect(
                    left + pos % 10 * cell,
                    top + pos // 10 * cell,
                    cell - 4,
                    cell - 4,
                    colors[i],
                ),
                pos * 0.024,
                "pop",
            )
            pos += 1
        body += rect(x, y - 14, 16, 16, colors[i])
        body += c.text(x + 30, y, name, 19, c.ink, True)
        body += c.text(c.w - 28, y, f"{v/total:.2%}", 18, c.ink, False, "end", True)
        y += 32
    y = max(y, top + cell * 10) + 21
    caption = f"Source bytes in owned public repositories, excluding forks · {date}. Squares rounded to whole percentages."
    text, y = c.paragraph(
        24, y, caption, 44 if mobile else 92, 16 if mobile else 17, 23, color=c.muted
    )
    return c.svg("Language share by GitHub source bytes", body + text, y + 6)
