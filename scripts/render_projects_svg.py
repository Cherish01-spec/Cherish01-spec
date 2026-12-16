from svg_common import group, rect


def render(c, project, index):
    _, title, desc, tech = project
    body = c.text(22, 34, f"0{index}  /  PROJECT", 15, c.accent, True, mono=True)
    body += c.text(c.w - 24, 36, "↗", 26, c.accent, True, "end")
    # Each repository gets its own small pixel glyph.
    rows = [
        [62, 65, 127, 65, 127, 65, 62],
        [28, 54, 107, 107, 107, 54, 28],
        [99, 65, 28, 28, 28, 65, 99],
        [28, 34, 65, 127, 65, 34, 28],
    ][index - 1]
    for y, row in enumerate(rows):
        for x in range(7):
            body += group(
                rect(
                    22 + x * 6,
                    54 + y * 6,
                    5,
                    5,
                    c.accent if row & (1 << x) else c.blue[0],
                    1,
                ),
                0.08 * (x + y),
                "pop",
            )
    body += group(c.text(22, 128, title, 24, c.ink, True), 0.4)
    lines, _ = c.paragraph(22, 159, desc, 41, 18, 23, color=c.muted)
    body += group(lines, 0.7)
    body += group(c.text(22, 246, tech, 16, c.accent, True, mono=True), 1)
    return c.svg(title, body, 269)
