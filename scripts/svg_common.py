"""Shared static-first SVG components. All motion is opt-in via a media query."""

import base64
import json
from html import escape
from pathlib import Path
from textwrap import wrap

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf8"))


ICONS = read("assets/icons/skills.json")
PROFILE = read("data/profile.json")


def rect(x, y, w, h, fill, r=3, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


SPEED = 0.42
CYCLE = 0.68


def group(content, delay=0, effect="rise"):
    return (
        f'<g class="{effect}" style="animation-delay:{delay*SPEED:.3f}s">{content}</g>'
    )


def png(name, x, y, size):
    data = base64.b64encode((ROOT / f"assets/icons/{name}.png").read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" xlink:href="data:image/png;base64,{data}"/>'


def employer_icon(company, x, y, size):
    marks = {"DRDO - Integrated Test Range (ITR)": "drdo", "Tata Steel Ltd.": "tata"}
    if company in marks:
        return png(marks[company], x, y, size)
    return (
        f'<g transform="translate({x} {y}) scale({size / 32})" fill="none" '
        'stroke="#28629a" stroke-width="2" stroke-linejoin="round">'
        '<path d="M3 29H29M6 29V4H20V29M20 12H26V29M11 29V23H15V29"/>'
        '<path d="M10 9H12M14 9H16M10 13H12M14 13H16M10 17H12M14 17H16"/></g>'
    )


class Card:
    def __init__(self, theme, width=840):
        self.w = width
        self.light = theme == "light"
        if self.light:
            self.bg, self.surface, self.ink, self.muted, self.accent = (
                "#f5f9ff",
                "#eaf2ff",
                "#071f42",
                "#39577d",
                "#1d4ed8",
            )
            self.blue = ["#d7e5fa", "#93c5fd", "#498cf5", "#1d4ed8", "#112f81"]
        else:
            self.bg, self.surface, self.ink, self.muted, self.accent = (
                "#071327",
                "#0e2342",
                "#eaf2ff",
                "#a3bde4",
                "#60a5fa",
            )
            self.blue = ["#183459", "#1d4ed8", "#3b82f6", "#60a5fa", "#b1dcff"]

    def text(
        self, x, y, value, size=20, color=None, bold=False, anchor="start", mono=False
    ):
        font = "Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
        return (
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color or self.ink}" '
            f'font-weight="{700 if bold else 400}" text-anchor="{anchor}" '
            f'font-family="{font}">{escape(str(value))}</text>'
        )

    def paragraph(self, x, y, s, limit, size=20, step=27, **kw):
        lines = wrap(s, limit)
        return "".join(
            self.text(x, y + i * step, line, size, **kw) for i, line in enumerate(lines)
        ), y + step * len(lines)

    def logo(self, slug, x, y, size):
        if slug not in ("github", "vercel", "langchain"):
            data = base64.b64encode(ICONS[slug].encode()).decode()
            halo = (
                ' style="filter:drop-shadow(0 0 1px #fff)"'
                if not self.light and slug in ("pandas", "mysql")
                else ""
            )
            return f'<image x="{x}" y="{y}" width="{size}" height="{size}"{halo} xlink:href="data:image/svg+xml;base64,{data}"/>'
        color = ("#1c3c3c" if slug == "langchain" else "#000") if self.light else "#fff"
        return f'<g transform="translate({x} {y}) scale({size/24:.4f})"><path fill="{color}" d="{ICONS[slug]}"/></g>'

    def title(self, label):
        return (
            self.text(24, 40, "$", 20, self.accent, True, mono=True)
            + self.text(48, 40, label, 19, self.ink, True, mono=True)
            + "".join(
                rect(self.w - 95 + i * 15, 27, 10, 10, c, 2)
                for i, c in enumerate(self.blue)
            )
            + rect(24, 60, self.w - 48, 1, self.blue[0], 0)
        )

    def svg(self, title, body, height, duration=18, css=""):
        duration *= CYCLE
        motion = ""
        for name, transform in [
            ("rise", "translateY(9px)"),
            ("flip", "scaleX(0.02)"),
            ("grow", "scaleY(0)"),
            ("pop", "scale(.15)"),
            ("fade", "none"),
        ]:
            motion += (
                f"@keyframes {name}{{0%,100%{{opacity:0;transform:{transform}}}"
                "2%,86%{opacity:1;transform:none}89%{opacity:0;transform:scale(.94)}}"
                f".{name}{{transform-box:fill-box;transform-origin:"
                f'{"top" if name=="grow" else "center"};animation:{name} {duration}s ease-in-out infinite both}}'
            )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{height}" viewBox="0 0 {self.w} {height}" role="img" id="still">'
            f"<title>{escape(title)}</title><style>@media (prefers-reduced-motion:no-preference){{{motion}{css}}}svg:target *{{animation:none!important}}</style>"
            + body
            + "</svg>\n"
        )
