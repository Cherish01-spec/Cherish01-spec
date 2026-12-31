"""Run offline by default. --refresh validates all sources before replacing files."""

import argparse
import json
import tempfile
from pathlib import Path
from showcase import PROJECTS, showcase
from svg_common import ROOT, Card, read
import render_header_svg as header
import render_stack_svg as stack
import render_heatmap_svg as calendar
from validate_profile import validate
from public_log import fetch_log

ROOT_ART = {"contrib-heatmap"}


def path(name, theme, mobile=False):
    prefix = f"assets/{theme}/"
    if mobile:
        prefix += "mobile/"
    elif name in ROOT_ART and theme == "dark":
        prefix = ""
    return prefix + name + ".svg"


def year_days(data):
    year = data["range"]["end"][:4]
    days = [d for d in data["days"] if d["date"].startswith(year + "-")]
    if not days or days[0]["date"] != year + "-01-01":
        raise ValueError("Missing start of contribution year")
    return days


def year_label(days):
    total = sum(d["count"] for d in days)
    return (
        f'{total:,} contributions in {days[0]["date"][:4]} through {days[-1]["date"]}'
    )


def year_calendar(c, days):
    """Sunday-first GitHub grid. Leave future dates and last year's cells blank."""
    from datetime import date
    from svg_common import group, rect

    first = date.fromisoformat(days[0]["date"])
    offset = (first.weekday() + 1) % 7
    weeks = (offset + (date(first.year, 12, 31) - first).days) // 7 + 1
    step = c.w / weeks
    colors = (
        ["#eff2f5", "#aceebb", "#4ac26b", "#2da44e", "#116329"]
        if c.light
        else ["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"]
    )
    body = c.text(1, 22, year_label(days), 19, c.ink, True)
    for i, day in enumerate(days):
        col, row = divmod(i + offset, 7)
        x = round(col * step, 2)
        if day["date"].endswith("-01"):
            month = date.fromisoformat(day["date"]).strftime("%b")
            body += c.text(x, 48, month, 15, c.muted)
        size = round(step - 2.5, 2)
        square = rect(x, round(56 + row * step, 2), size, size, colors[day["level"]], 2)
        body += group(
            f'<title>{day["date"]} ? {day["count"]}</title>' + square, i * 0.004, "pop"
        )
    return c.svg(year_label(days), body, round(56 + 7 * step), 26)


def build(refresh=False):
    if refresh:
        from fetch_contributions import fetch_days, build_data
        from fetch_profile_data import api, USER

        data = build_data(fetch_days())
        if data["range"]["end"] < read("data/contributions.json")["range"]["end"]:
            raise ValueError("Refusing stale calendar")
        for project in PROJECTS:
            repo = api(f"repos/{USER}/{project}")
            if repo["private"] or repo["full_name"] != USER + "/" + project:
                raise ValueError("Project unavailable")
        log = fetch_log()
    else:
        data = read("data/contributions.json")
        log = read("data/public-log.json")
    if not log:
        raise ValueError("Empty commit history")
    files = showcase()
    if refresh:
        for name, value in [("contributions", data), ("public-log", log)]:
            files[f"data/{name}.json"] = (
                json.dumps(value, indent=2, ensure_ascii=False) + "\n"
            )
    for theme in ("dark", "light"):
        files[path("year-calendar", theme)] = year_calendar(Card(theme), year_days(data))
        for mobile in (False, True):
            c = Card(theme, 420 if mobile else 840)
            files[path("stack", theme, mobile)] = stack.render(c)
            files[path("header", theme, mobile)] = header.render(c, log)
            files[path("contrib-heatmap", theme, mobile)] = calendar.render(c, data)
    validate(files, data)
    return files


def save(files):
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        for name, content in files.items():
            p = Path(temp) / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(content.encode("utf8"))
        for name in files:
            target = ROOT / name
            target.parent.mkdir(parents=True, exist_ok=True)
            (Path(temp) / name).replace(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    save(build(args.refresh))
