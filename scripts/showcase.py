"""Static GitHub profile cards. Build with python scripts/build_profile.py."""

from html import escape
from svg_common import PROFILE, Card, png
from render_stack_svg import TOOLS
from math import sin, cos, exp, pi

BASE = "https://github.com/Cherish01-spec"
SITE = "https://cherishkumarsatpathy.me/"
LINKEDIN = "https://www.linkedin.com/in/cherish-kumar-satpathy-057287307/"
CIPHER = "Cipher_Ai"
YOLO = "YOLO-Object-Detection"
PROJECTS = (CIPHER, YOLO)
INK, MUTED, WHITE = "#171920", "#b3bfc2", "#f5f8fa"
EDGE = "#303a3c"
DIR = "assets/showcase/"


def rect(x, y, w, h, r, color, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" stroke="{stroke}"/>'


def label(x, y, s, size, color=WHITE, bold=False, center=False, spacing=0):
    return f'<text x="{x}" y="{y}" font-size="{size}" letter-spacing="{spacing}" font-weight="{700 if bold else 400}" text-anchor="{"middle" if center else "start"}" fill="{color}">{escape(s)}</text>'


def gradient(name, a, b):
    return f'<linearGradient id="{name}" x2="1" y2=".7"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def svg(w, h, title, body, defs="", r=16):
    namespace = (
        ' xmlns:xlink="http://www.w3.org/1999/xlink"' if "xlink:" in body else ""
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg"{namespace} viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">
<title>{escape(title)}</title>
<defs>{defs}<clipPath id="bounds">{rect(0,0,w,h,r,"white")}</clipPath></defs>
<g clip-path="url(#bounds)">{body}</g>
{rect(.5,.5,w-1,h-1,r,"none",EDGE)}
</svg>
"""


icons = {
    "repo": "M6 19V5Q6 3 8 3H19V21H8A2 2 0 0 1 8 17H19M10 7H15M10 10H13",
    "site": "M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12M3 12H21M12 3Q4 12 12 21Q20 12 12 3",
    "out": "M5 19L19 5M6 5H19V18",
    "linkedin": "M5 10V20M5 5V5.5M10 20V10M10 14C11 8 19 8 19 14V20",
    "layers": "M2 7L12 2L22 7L12 12ZM2 12L12 17L22 12M2 17L12 22L22 17",
    "camera": "M3 6H15V18H3ZM15 10L21 7V17L15 14",
    "bars": "M5 19V12M12 19V4M19 19V9",
    "chat": "M4 4H20V17H10L4 21ZM8 9H16M8 12H13",
    "bag": "M4 8H20L21 21H3ZM9 10V6A3 3 0 0 1 15 6V10",
    "code": "M7 7L2 12L7 17M17 7L22 12L17 17M14 4L10 20",
}


def icon(name, x, y, c=WHITE, size=24):
    return f'<path transform="translate({x} {y}) scale({size/24:.3f})" d="{icons[name]}" fill="none" stroke="{c}" stroke-width="{3 if name=="linkedin" else 2}" stroke-linecap="round" stroke-linejoin="round"/>'


def hero(m):
    w, h = (420, 228) if m else (840, 296)
    defs = gradient("bg", "#191f27", "#10191b")
    body = rect(0, 0, w, h, 0, "url(#bg)")
    # A folded ribbon of dots with two bright ridges.
    for j in range(h // 10 + 1):
        y = j * 10
        for i in range(34):
            a = i / 33
            x = w - 323 + i * 10 + (j % 2) * 5
            if m:
                x = w - 158 + i * 5
            if x > w + 3:
                continue
            phase = y / h * 2 * pi - 3.3 * a
            v = (0.11 + 0.89 * (0.5 + 0.5 * cos(phase * 1.85)) ** 4) * a**1.65
            if m and y > 122:
                v *= 0.32
            if v < 0.018:
                continue
            radius = (0.38 + 3.65 * v**0.55) * (0.64 if m else 1)
            body += f'<circle cx="{x}" cy="{y}" r="{radius:.1f}" fill="#e3f4f0" opacity="{v**.55:.2f}"/>'
    if m:
        body += label(22, 56, "Cherish Kumar", 35, WHITE, True, False, -1.4) + label(
            22, 94, "Satpathy", 35, WHITE, True, False, -1.4
        )
    else:
        body += label(36, 124, "Cherish Kumar Satpathy", 49, WHITE, True, False, -2.1)
    x = 22 if m else 38
    body += label(
        x,
        132 if m else 166,
        "Python Developer  /  AI & Machine Learning",
        16 if m else 21,
        "#d1dfdf",
        True,
    )
    lines = [
        "I build AI chat apps and tools that detect",
        "and count objects in images and video.",
    ]
    for i, line in enumerate(lines):
        body += label(x, (169 if m else 205) + i * 24, line, 17 if m else 20, MUTED)
    return svg(w, h, "Cherish Kumar Satpathy", body, defs)


def row(w, title, desc, kind="repo", accent="#a6cbff", tech=""):
    small = w < 600
    h = 94 if small else 88
    x = 68 if small else 82
    y = h // 2
    body = (
        rect(0, 0, w, h, 0, "url(#row)")
        + rect(x - 54, y - 19, 38, 38, 10, accent)
        + icon(kind, x - 47, y - 12, INK)
    )
    body += (
        label(x, y - 4, title, 20 if small else 22, WHITE, True)
        + label(x, y + 21, desc, 16 if small else 18, MUTED)
        + icon("out", w - 42, y - 11, MUTED, 20)
    )
    if tech and not small:
        body += rect(w - 174, y - 5, 10, 10, 5, accent) + label(
            w - 154, y + 6, tech, 16
        )
    return svg(w, h, title, body, gradient("row", "#1c232b", "#141b20"), 12)


def footer(y, title, desc, w):
    return (
        rect(0, y, w, 119, 0, "#181f26")
        + rect(22, y + 22, 32, 32, 8, "#aedaff")
        + icon("repo", 26, y + 26, INK)
        + label(67, y + 46, title, 23, WHITE, True)
        + icon("out", w - 47, y + 27, MUTED)
        + label(23, y + 85, desc, 19, MUTED)
    )


def purple(w):
    b = rect(0, 0, w, 320, 0, "url(#violet)")
    b += label(30, 67, "Cipher AI", 46, WHITE, True, False, -1.5) + label(
        31, 107, "Ask about PDFs, photos and web results.", 22, "#e0d8ff"
    )
    bars = []
    count = (w - 40) // 4 + 1
    for i in range(count):
        t = i / (count - 1)
        amp = sum(
            a * exp(-(((t - p) / d) ** 2))
            for p, d, a in [
                (0.08, 0.05, 26),
                (0.23, 0.04, 54),
                (0.32, 0.055, 33),
                (0.51, 0.07, 46),
                (0.68, 0.03, 31),
                (0.82, 0.055, 62),
                (0.96, 0.025, 42),
            ]
        )
        dy = 4 + amp * (0.43 + 0.57 * abs(sin(i * 2.13) * cos(i * 0.47)))
        bars.append(f"M{20+4*i} {240-dy:.1f}v{2*dy:.1f}")
    b += f'<path d="{"".join(bars)}" stroke="url(#sound)" stroke-width="2.6" stroke-linecap="round"/>'
    b += footer(320, "Cipher AI", "Search the web without leaving your chat.", w)
    return svg(
        w,
        439,
        "Cipher AI",
        b,
        gradient("violet", "#6842f1", "#3821be")
        + gradient("sound", "#d3baff", "#ffe19a"),
    )


def yellow(w):
    b = rect(0, 0, w, 320, 0, "url(#sun)")
    for i, (name, title, desc, c) in enumerate(
        [
            (
                "layers",
                "80 COCO labels",
                "From bicycles to traffic lights",
                "#aa7000",
            ),
            ("camera", "3 input modes", "Image, video or live webcam", "#6245d4"),
            ("bars", "Object counts", "Totals and a breakdown by class", "#058558"),
        ]
    ):
        if w == 840:
            x = 24 + 268 * i
            b += rect(x, 36, 256, 256, 15, "#e7a838") + rect(
                x, 32, 256, 256, 15, "#fffefa"
            )
            b += rect(x + 94, 62, 68, 68, 20, c + "19") + icon(name, x + 107, 75, c, 42)
            b += label(x + 128, 175, title, 25, INK, True, True)
            lines = [
                ("From bicycles", "to traffic lights"),
                ("Image, video", "or live webcam"),
                ("Totals and a", "breakdown by class"),
            ][i]
            for j, line in enumerate(lines):
                b += label(x + 128, 215 + 25 * j, line, 20, "#555761", False, True)
            continue
        y = 31 + i * 89
        b += (
            rect(51, y + 4, 398, 76, 11, "#e7a838")
            + rect(51, y, 398, 76, 11, "#fffefa")
            + icon(name, 70, y + 23, c, 30)
            + label(118, y + 32, title, 23, INK, True)
            + label(118, y + 57, desc, 18, "#555761")
        )
    return svg(
        w,
        439,
        "Object detection in numbers",
        b
        + footer(
            320, "YOLO Object Detection", "Count objects in each frame with OpenCV.", w
        ),
        gradient("sun", "#ffda59", "#f6b633"),
    )


def shortcut(name, kind, width):
    return svg(
        width,
        64,
        name,
        rect(0, 0, width, 64, 0, "#171e24")
        + icon(kind, 20, 20, "#aedaff", 24)
        + label(60, 39, name, 20, WHITE, True)
        + icon("out", width - 44, 21, MUTED, 22),
        r=12,
    )


STACK = {
    **TOOLS,
    "OpenCV": "opencv",
    "Streamlit": "streamlit",
    "Plotly": "plotly",
    "SQLAlchemy": "sqlalchemy",
    "Node.js": "nodejs",
    "Vercel": "vercel",
    "HTML5": "html5",
    "CSS3": "css3",
    "JavaScript": "javascript",
    "React": "react",
    "Tailwind CSS": "tailwindcss",
    "Vite": "vitejs",
}

TOPICS = [
    (
        "brain",
        "Machine Learning",
        "Deep Learning",
        "Computer Vision",
        "Image Classification",
    ),
    ("sparkles", "Generative AI", "LLMs", "Prompt Engineering", "AI Agents"),
    ("speech-balloon", "NLP", "RAG", "Embeddings"),
    ("card-file-box", "Vector Databases", "REST APIs", "LLM APIs"),
]


def stack_card(w):
    cols = w // 140
    rows = (len(STACK) + cols - 1) // cols
    h = rows * 116 + 16
    body = rect(0, 0, w, h, 0, "#11191f")
    marks = Card("light")
    for i, (name, slug) in enumerate(STACK.items()):
        x = 70 + i % cols * 140
        y = 12 + i // cols * 116
        body += rect(x - 64, y, 128, 108, 12, "#1c252e", "#303b44")
        body += rect(x - 29, y + 10, 58, 58, 15, "#f5f8fb") + marks.logo(
            slug, x - 22, y + 17, 44
        )
        body += label(x, y + 92, name, 17, WHITE, True, True)
    return svg(w, h, "Technology stack", body)


def topics_card(w):
    # Keep conceptual skills separate from product trademarks.
    body = rect(0, 0, w, 4 * 70, 0, "#151d25")
    for i, (slug, *skills) in enumerate(TOPICS):
        y = 70 * i
        if i:
            body += rect(18, y, w - 36, 1, 0, EDGE)
        body += Card("light").logo(slug, 18, y + 16, 38)
        if w == 420:
            for j, group in enumerate((skills[:2], skills[2:])):
                body += label(
                    70,
                    y + 29 + j * 23,
                    "  /  ".join(group),
                    16,
                    WHITE if not j else MUTED,
                )
        else:
            x = 72
            padding = (
                w
                - x
                - 16
                - 8 * (len(skills) - 1)
                - sum(len(skill) * 8 for skill in skills)
            ) / len(skills)
            for skill in skills:
                width = len(skill) * 8 + padding
                body += rect(x, y + 14, width, 42, 11, "#212c36", "#33414d")
                body += label(x + width / 2, y + 41, skill, 17, WHITE, False, True)
                x += width + 8
    return svg(w, 280, "AI, data and APIs", body)


def internships(w):
    small = w == 420
    step = 196 if small else 150
    body = rect(0, 0, w, step * 2, 0, "url(#bg)")
    summaries = [
        (
            "Built an MRI classification pipeline and",
            "explored segmentation with YOLOv8.",
        ),
        ("Built a chatbot and dashboard to query", "CSV data in plain language."),
    ]
    for i, (company, location, role, _) in enumerate(PROFILE["experience"]):
        y = i * step
        if i:
            body += rect(20, y, w - 40, 1, 0, "#35404b")
        size = 60 if small else 90
        x = 16 if small else 26
        top = y + (22 if small else 30)
        body += rect(x, top, size, size, 16, "#ffffff") + png(
            ("drdo", "tata")[i], x + 5, top + 5, size - 10
        )
        tx = x + size + 16
        body += label(tx, y + 40, company, 18 if small else 23, WHITE, True)
        body += label(tx, y + 68, role, 17 if small else 19, "#91d8c3", True)
        body += label(
            tx if small else w - 26,
            y + 94 if small else y + 40,
            location,
            16 if small else 17,
            MUTED,
        ).replace(
            'text-anchor="start"',
            'text-anchor="start"' if small else 'text-anchor="end"',
        )
        if small:
            for j, line in enumerate(summaries[i]):
                body += label(18, y + 133 + j * 25, line, 18, WHITE)
        else:
            body += label(tx, y + 107, " ".join(summaries[i]), 18, MUTED)
    return svg(w, step * 2, "Internships", body, gradient("bg", "#1c2730", "#11191f"))


def showcase():
    files = {}
    parts = ["<!-- Generated by scripts/showcase.py via scripts/build_profile.py -->"]

    def add(name, alt, art, url=None, mobile=None):
        path = DIR + name + ".svg"
        files[path] = art
        img = f'<img src="./{path}" alt="{escape(alt)}">'
        if mobile:
            narrow = DIR + "mobile/" + name + ".svg"
            files[narrow] = mobile
            img = f'<picture><source media="(max-width: 767px)" srcset="./{narrow}">{img}</picture>'
        if url:
            img = f'<a href="{url}">{img}</a>'
        parts.append(f'<p align="center">{img}</p>')

    add(
        "hero",
        "Cherish Kumar Satpathy | Python Developer | AI & Machine Learning. I build AI chat apps and tools that detect and count objects in images and video.",
        hero(False),
        mobile=hero(True),
    )

    add(
        "website",
        "Personal portfolio at cherishkumarsatpathy.me",
        row(
            840,
            "cherishkumarsatpathy.me",
            "Portfolio and project write-ups",
            "site",
            "#eff5ef",
        ),
        SITE,
        row(
            420,
            "cherishkumarsatpathy.me",
            "Portfolio and project write-ups",
            "site",
            "#eff5ef",
        ),
    )
    parts.append("**INTERNSHIPS**")
    add(
        "internships",
        " | ".join(", ".join(job[:3]) for job in PROFILE["experience"]),
        internships(840),
        mobile=internships(420),
    )
    parts.append("**TECH STACK**")
    add("stack", ", ".join(STACK), stack_card(840), mobile=stack_card(420))
    add(
        "skills",
        ", ".join(skill for _, *group in TOPICS for skill in group),
        topics_card(840),
        mobile=topics_card(420),
    )
    parts.append("**PROJECTS**")
    add(
        "cipher",
        "Cipher AI - Ask about PDFs and photos or search the web in a chat.",
        purple(840),
        BASE + "/" + CIPHER,
        purple(500),
    )
    add(
        "counter",
        "YOLO Object Detection — Count objects by class across 80 COCO labels in images, video and webcam feeds.",
        yellow(840),
        BASE + "/" + YOLO,
        yellow(500),
    )
    add(
        "explore",
        "Explore All Repositories",
        shortcut("Explore All Repositories", "repo", 840),
        BASE + "?tab=repositories",
        shortcut("Explore All Repositories", "repo", 420),
    )
    add(
        "linkedin",
        "LinkedIn",
        shortcut("LinkedIn", "linkedin", 840),
        LINKEDIN,
        shortcut("LinkedIn", "linkedin", 420),
    )
    files["README.md"] = "\n\n".join(parts) + "\n"
    return files
