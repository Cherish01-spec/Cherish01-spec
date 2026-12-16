from datetime import date
from svg_common import group, rect
from generate_streak_svg import highlight


def render(c, data):
    days = data["days"]
    first = date.fromisoformat(days[0]["date"])
    mobile = c.w < 600
    lead = (first.weekday() + 1) % 7
    weeks = (lead + len(days) + 6) // 7
    cols = (weeks + 1) // 2 if mobile else weeks
    step = (c.w - 80) // cols
    body = c.title("./contributions.sh")
    body += c.text(
        24, 94, f'{data["range"]["start"]} – {data["range"]["end"]}', 18, c.muted
    )

    def point(i):
        week, row = divmod(i + lead, 7)
        return 57 + week % cols * step, 137 + row * step + week // cols * (
            step * 7 + 45
        )

    def cell(i, color):
        x, y = point(i)
        return rect(x, y, step - 2, step - 2, color, 2)

    for section in range(2 if mobile else 1):
        for j, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
            body += c.text(
                15, 147 + step * j + section * (step * 7 + 45), label, 14, c.muted
            )
    for i, d in enumerate(days):
        x, y = point(i)
        dt = date.fromisoformat(d["date"])
        if dt.day == 1:
            body += c.text(
                min(x, c.w - 34),
                y - (i + lead) % 7 * step - 10,
                dt.strftime("%b"),
                14,
                c.muted,
            )
        square = cell(i, c.blue[d["level"]])
        body += group(
            f'<title>{d["date"]} · {d["count"]}</title>' + square, i * 0.005, "pop"
        )
    longest = data["longest_streak"]
    overlay, css = highlight(c, days, longest, cell)
    body += overlay
    y = 137 + 7 * step + (7 * step + 45 if mobile else 0) + 28
    body += c.text(24, y, "Less", 16, c.muted) + c.text(166, y, "More", 16, c.muted)
    for i, color in enumerate(c.blue):
        body += rect(68 + i * 19, y - 13, 15, 15, color)
    if mobile:
        y += 34
    x = 24 if mobile else 441
    body += rect(x, y - 14, 15, 15, c.ink) + c.text(
        x + 24, y, f'Longest streak · {longest["length"]} days', 18, c.ink, True
    )
    return c.svg("Contribution calendar and longest streak", body, y + 26, 26, css)
