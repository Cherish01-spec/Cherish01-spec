"""Use the original portrait's exact ASCII rows, without the terminal chrome."""

from html import escape
from xml.etree import ElementTree
from svg_common import ROOT, group, rect


def render(c, rows_log):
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

    mobile = c.w < 600
    if mobile:
        body = '<g transform="translate(66 0) scale(.75)">' + body + "</g>"
    x, y = (22, 325) if mobile else (407, 52)
    body += c.text(x, y, "$ git log", 23, c.accent, True, mono=True)
    for i, r in enumerate(rows_log[:3]):
        top = y + 45 + i * 103
        item = rect(x, top - 12, 12, 12, c.blue[3], 2)
        item += c.text(x + 25, top, r["sha"][:7], 17, c.accent, True, mono=True)
        item += c.text(x + 116, top, r["date"], 16, c.muted, mono=True)
        subject = r["subject"]
        limit = 34 if mobile else 39
        if len(subject) > limit:
            subject = subject[: limit - 1] + "…"
        item += c.text(x + 25, top + 29, subject, 17, c.ink, True)
        item += c.text(x + 25, top + 54, r["repo"].split("/")[-1], 16, c.muted)
        body += group(item, 0.4 + i * 0.5)
    return c.svg("Cherish Kumar Satpathy · Latest public commits", body, y + 339)
