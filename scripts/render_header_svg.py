"""Use the original portrait's exact ASCII rows, without the terminal chrome."""

from html import escape
from xml.etree import ElementTree
from svg_common import ROOT, group, rect

DIGITS = [
    [14, 17, 17, 17, 17, 17, 14],
    [4, 12, 4, 4, 4, 4, 14],
    [14, 17, 1, 2, 4, 8, 31],
    [30, 1, 1, 14, 1, 1, 30],
    [2, 6, 10, 18, 31, 2, 2],
    [31, 16, 16, 30, 1, 1, 30],
    [14, 16, 16, 30, 17, 17, 14],
    [31, 1, 2, 4, 8, 8, 8],
    [14, 17, 17, 14, 17, 17, 14],
    [14, 17, 17, 15, 1, 1, 14],
]


def render(c, commits):
    portrait = ElementTree.parse(ROOT / "cherish-ascii.svg")
    rows = portrait.findall(".//{*}g/{*}text")
    if len(rows) != 96:
        raise ValueError("Unexpected ASCII portrait")
    body = ""
    for i, row in enumerate(rows):
        line = (
            f'<text xml:space="preserve" x="0" y="{8+i*4}" fill="{c.ink}" '
            'font-family="Consolas,monospace" font-size="3.8" textLength="384" '
            f'lengthAdjust="spacingAndGlyphs">{escape(row.text)}</text>'
        )
        body += group(line, i * 0.017, "fade")
    if commits is None:
        body += c.text(621, 208, "N/A", 72, c.accent, True, "middle")
    else:
        digits = str(commits)
        cols = len(digits) * 6 - 1
        step = min(21, 393 // cols)
        for i, digit in enumerate(digits):
            for y, bits in enumerate(DIGITS[int(digit)]):
                for x in range(5):
                    if bits & (16 >> x):
                        col = i * 6 + x
                        square = rect(
                            621 + (col - cols / 2) * step,
                            164 + (y - 3.5) * step,
                            step - 3,
                            step - 3,
                            c.blue[4 - y // 3],
                            3,
                        )
                        body += group(
                            square, 0.12 + col * 1.25 / cols + y * 0.04, "pop"
                        )
    body += c.text(621, 297, "Public commits", 32, c.ink, True, "middle", True)
    return c.svg(
        f"Cherish Kumar Satpathy · {commits if commits is not None else 'Unavailable'} public commits",
        body,
        392,
    )
