from svg_common import group


def render(c, name):
    portfolio = name == "portfolio"
    heading, detail = (
        ("Visit My Portfolio", "cherishkumarsatpathy.me")
        if portfolio
        else ("GitHub", "Cherish01-spec")
    )
    body = c.logo("vercel" if portfolio else "github", 19, 25, 34)
    body += c.text(72, 34, heading, 21, c.ink, True)
    body += c.text(72, 60, detail, 17, c.muted)
    body += c.text(c.w - 25, 47, "↗", 25, c.accent, True, "end")
    return c.svg(heading, group(body), 84, 24)
