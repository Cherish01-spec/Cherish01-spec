"""Show product marks only for skills with a matching brand."""
from svg_common import group

TOOLS = {
    "Python": "python",
    "PyTorch": "pytorch",
    "Scikit-Learn": "scikitlearn",
    "NumPy": "numpy",
    "Pandas": "pandas",
    "FastAPI": "fastapi",
    "PostgreSQL": "postgresql",
    "MySQL": "mysql",
    "MongoDB": "mongodb",
    "Git": "git",
    "GitHub": "github",
    "Docker": "docker",
}


def render(c):
    cols = 3 if c.w < 600 else 6
    body = ""
    for i, (name, slug) in enumerate(TOOLS.items()):
        cx = (2 * (i % cols) + 1) * c.w // (2 * cols)
        y = 10 + (i // cols) * 104
        body += group(c.logo(slug, cx - 26, y, 52), i * 0.12, "flip")
        body += c.text(cx, y + 78, name, 18, c.ink, True, "middle")
    height = ((len(TOOLS) + cols - 1) // cols) * 104
    return c.svg("Tools and frameworks", body, height)
