from svg_common import group, rect


def render(c):
    body = c.title("git push origin main")
    n = (c.w - 48) // 16
    for i in range(n):
        body += rect(24 + i * 16, 83, 13, 18, c.surface, 2)
        body += group(
            rect(24 + i * 16, 83, 13, 18, c.blue[1 + int(3 * i / n)], 2),
            i * 2.1 / n,
            "flip",
        )
    body += group(
        c.text(24, 139, "Everything up-to-date", 20, c.accent, True, mono=True), 2.3
    )
    return c.svg("git push origin main", body, 165, 16)
