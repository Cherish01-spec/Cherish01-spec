import re
from datetime import date
from xml.etree import ElementTree as ET
from fetch_contributions import build_data
from svg_common import PROFILE


def validate(files, data):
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
    referenced = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', files["README.md"]))
    referenced = {p.split("#")[0] for p in referenced}
    if referenced != {n for n in files if n.startswith("assets/showcase/")}:
        raise ValueError("Missing or unused SVG")
    for name, svg in files.items():
        if not name.endswith(".svg"):
            continue
        root = ET.fromstring(svg)
        if (
            not root.get("viewBox")
            or (name not in referenced and "prefers-reduced-motion" not in svg)
            or "<script" in svg
            or 'href="http' in svg
        ):
            raise ValueError(name)
    listed = PROFILE["primary"] + [
        skill for group in PROFILE["skill_groups"].values() for skill in group
    ]
    if sorted(listed) != sorted(PROFILE["skills"]) or len(set(listed)) != len(listed):
        raise ValueError("Missing or duplicated skill")
