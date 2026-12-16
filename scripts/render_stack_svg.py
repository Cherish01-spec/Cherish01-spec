from svg_common import PROFILE, group

# Conceptual topics use pictograms. Frameworks and products use brand artwork.
MARKS = """
tensorflow tensorflow sparkles brain langchain keyboard robot speech-balloon
eye framed-picture abacus python postgresql mysql mongodb pytorch scikitlearn
numpy pandas fastapi card-file-box postman git github docker electric-plug
""".split()


def render(c):
    body = c.title("./stack.sh")
    cols = 2 if c.w < 600 else 4
    width = (c.w - 40) // cols
    for i, (skill, mark) in enumerate(zip(PROFILE["skills"], MARKS, strict=True)):
        x, y = 24 + i % cols * width, 80 + i // cols * 86
        if cols == 4 and i >= 24:
            x += width
        cx = x + (width - 8) // 2
        tile = c.logo(mark, cx - 19, y + 4, 38)
        tile += c.text(cx, y + 66, skill, 17, c.ink, True, "middle")
        body += group(tile, i * 0.108, "flip")
    return c.svg(
        "Technology stack", body, 94 + ((len(MARKS) + cols - 1) // cols) * 86, 21
    )
