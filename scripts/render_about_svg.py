from svg_common import group, rect, png, PROFILE


def entry(c, y, end, content, delay):
    line = (
        group(rect(35, y, 3, end - y, c.blue[2], 1), delay, "grow") if end > y else ""
    )
    return line + group(
        rect(28, y - 9, 17, 17, c.accent, 4) + rect(33, y - 4, 7, 7, c.bg, 1) + content,
        delay,
    )


def render(c):
    mobile = c.w < 600
    body = c.title("git log --about")
    y = 100
    for i, s in enumerate(PROFILE["bio"]):
        size = 18 if mobile else 21
        text, end = c.paragraph(
            62,
            y,
            s,
            36 if mobile else 68,
            size,
            26 if mobile else 30,
            color=c.accent if i == 5 else c.ink,
            bold=i in [0, 5],
        )
        body += entry(c, y - 6, end + 6 if i < 5 else 0, text, i * 0.47)
        y = end + 12
    return c.svg("About Cherish", body, y, 22)


def experience(c):
    mobile = c.w < 600
    body = c.title("git log --experience")
    y = 100
    for i, (org, city, role, *details) in enumerate(PROFILE["experience"]):
        start = y - 6
        block = rect(60, y - 19, 48, 48, "white", 10) + png(
            ["drdo", "tata"][i], 64, y - 15, 40
        )
        heading, y = c.paragraph(
            120, y, org, 24 if mobile else 52, 18 if mobile else 23, 25, bold=True
        )
        block += heading + c.text(120, y, city, 16, c.muted)
        y += 38
        block += c.text(62, y, role, 19 if mobile else 21, c.accent, True)
        for detail in details:
            y += 30
            text, y = c.paragraph(
                62,
                y,
                detail,
                36 if mobile else 74,
                18 if mobile else 20,
                26 if mobile else 28,
            )
            block += text
            y -= 15
        y += 52
        body += entry(c, start, y - 6 if i == 0 else 0, block, i * 1.6)
    return c.svg("Experience at DRDO and Tata Steel", body, y - 20, 36)
