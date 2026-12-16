"""Highlight consecutive days only from the validated account calendar."""

from svg_common import SPEED, CYCLE


def highlight(c, days, longest, cell):
    if not longest["length"]:
        return "", ""
    selected = [
        i for i, d in enumerate(days) if longest["start"] <= d["date"] <= longest["end"]
    ]
    if len(selected) != longest["length"] or any(
        not days[i]["count"] for i in selected
    ):
        raise ValueError("Invalid longest streak")
    overlay = ""
    for j, i in enumerate(selected):
        delay = SPEED * (2.6 + 5 * j / len(selected))
        overlay += f'<g class="highlight" style="animation-delay:{delay:.3f}s">{cell(i,c.ink)}</g>'
    css = "@keyframes light{0%,100%{opacity:0}1%,55%{opacity:1}60%{opacity:0}}.highlight{animation:light 26s linear infinite both}"
    return overlay, css.replace("26s", f"{26*CYCLE}s")
