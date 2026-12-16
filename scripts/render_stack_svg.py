from svg_common import PROFILE, group, rect

MARKS = "tensorflow tensorflow ✧ {} langchain >_ ◎ Aa ◉ ▧ ⋮ python postgresql mysql mongodb pytorch scikitlearn numpy pandas fastapi ▤ postman git github docker </>".split()


def render(c):
    body = c.title("./stack.sh")
    cols = 2 if c.w < 600 else 4
    width = (c.w - 40) // cols
    for i, (skill, mark) in enumerate(zip(PROFILE["skills"], MARKS, strict=True)):
        x, y = 24 + i % cols * width, 80 + i // cols * 82
        if cols == 4 and i >= 24:
            x += width
        tile = rect(x, y, width - 8, 74, c.surface, 9)
        cx = x + (width - 8) // 2
        if mark.islower():
            tile += c.logo(mark, cx - 13, y + 10, 26)
        else:
            tile += c.text(cx, y + 32, mark, 25, c.accent, True, "middle")
        tile += c.text(cx, y + 60, skill, 17, c.ink, True, "middle")
        body += group(tile, i * 0.108, "flip")
    return c.svg(
        "Technology stack", body, 94 + ((len(MARKS) + cols - 1) // cols) * 82, 21
    )
