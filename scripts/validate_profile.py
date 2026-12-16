import re
from datetime import date
from xml.etree import ElementTree as ET
from fetch_contributions import build_data
from svg_common import PROFILE


def validate(files, data, metrics, langs):
    if data["username"] != "Cherish01-spec" or not 365 <= len(data["days"]) <= 371:
        raise ValueError("Unexpected contribution snapshot")
    days = data["days"]
    for i, d in enumerate(days):
        if (
            type(d["count"]) != int
            or d["count"] < 0
            or d["level"] not in range(5)
            or bool(d["count"]) != bool(d["level"])
        ):
            raise ValueError("Invalid day")
        if (
            i
            and (
                date.fromisoformat(d["date"]) - date.fromisoformat(days[i - 1]["date"])
            ).days
            != 1
        ):
            raise ValueError("Calendar gap")
    expected = build_data(days)
    if any(data[k] != v for k, v in expected.items() if k != "generated_at"):
        raise ValueError("Bad calendar metrics")
    if not langs or any(type(v) != int or v <= 0 for v in langs.values()):
        raise ValueError("Bad language data")
    for k in ("commits", "prs", "issues", "stars", "repositories"):
        if metrics[k] is not None and (type(metrics[k]) != int or metrics[k] < 0):
            raise ValueError(k)
    referenced = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', files["README.md"]))
    referenced = {p.split("#")[0] for p in referenced}
    if referenced != {n for n in files if n.endswith(".svg")}:
        raise ValueError("Missing or unused SVG")
    for name in referenced:
        svg = files[name]
        ET.fromstring(svg)
        if (
            "prefers-reduced-motion" not in svg
            or "<script" in svg
            or 'href="http' in svg
        ):
            raise ValueError(name)
    if len(PROFILE["skills"]) != 26 or len(PROFILE["projects"]) != 4:
        raise ValueError("Content was lost")
