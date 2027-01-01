#!/usr/bin/env python3
"""Render README.md from data/questions.json for Data Science & Analytics questions.

README.md keeps <!-- TABLE_START --> / <!-- TABLE_END --> around the question
table. Only Data questions whose date_added falls within the 7 calendar days
ending on generated_at (inclusive) are displayed. Older questions stay in
data/questions.json.

Usage:  python3 scripts/render_readme.py
"""
import json
import os
import sys
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = os.path.join(ROOT, "data", "questions.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- TABLE_START -->", "<!-- TABLE_END -->"

ROLE = "data"
CTA_TEXT = "Real-Time AI Interview Assistant by Linkjob.ai"
CTA_URL = "https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data"
WINDOW_DAYS = 7
MONTHS = {
    m: i
    for i, m in enumerate(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        1,
    )
}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def parse_generated_at(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        sys.exit(f"questions.json generated_at must be YYYY-MM-DD, got {value!r}")


def parse_date_added(date_added, generated_at):
    try:
        mon, day = date_added.split()
        month = MONTHS[mon]
        day = int(day)
    except Exception:
        sys.exit(f"unparseable date_added: {date_added!r}")
    year = generated_at.year
    candidate = datetime(year, month, day).date()
    # date_added has no year; if it lands after generated_at, it belongs to the previous year.
    if candidate > generated_at:
        candidate = datetime(year - 1, month, day).date()
    return candidate


def format_date_added_with_year(date_added, generated_at):
    added = parse_date_added(date_added, generated_at)
    return f"{date_added}, {added.year}"


def format_generated_at(generated_at):
    return f"{generated_at.strftime('%b')} {generated_at.day}, {generated_at.year}"


def in_display_window(question, generated_at):
    added = parse_date_added(question["date_added"], generated_at)
    window_start = generated_at - timedelta(days=WINDOW_DAYS - 1)
    return window_start <= added <= generated_at


def with_utm(url):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=github&utm_medium=blog_link&utm_campaign={ROLE}"


def cta():
    return f"[{CTA_TEXT}]({CTA_URL})"


def render_row(q):
    guide = f"[📖 Guide]({with_utm(q['related_guide'])})" if q.get("related_guide") else "—"
    return "| " + " | ".join([
        f"**{esc(q['company'])}**",
        esc(q["track"]),
        esc(q["round"]),
        esc(q["question"]),
        guide,
        cta(),
        esc(q["date_added"]),
    ]) + " |"


def question_table(rows):
    lines = [
        "| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for q in rows:
        lines.append(render_row(q))
    return lines


def data_questions(data):
    return [q for q in data["questions"] if q.get("role") == ROLE]


def displayed_questions(data, generated_at):
    rows = [q for q in data_questions(data) if in_display_window(q, generated_at)]
    return sorted(
        rows,
        key=lambda q: parse_date_added(q["date_added"], generated_at),
        reverse=True,
    )


def build_block(data):
    generated_at = parse_generated_at(data.get("generated_at"))
    stored = data_questions(data)
    rows = displayed_questions(data, generated_at)
    latest = (
        format_date_added_with_year(rows[0]["date_added"], generated_at)
        if rows
        else format_generated_at(generated_at)
    )
    out = [
        f"<p align=\"center\"><sub>Last updated: <b>{latest}</b> · "
        f"{len(rows)} questions shown from the last {WINDOW_DAYS} days</sub></p>",
        "",
    ]
    out.extend(question_table(rows))
    out.append("")
    return "\n".join(out), stored, rows, generated_at


def validate(data, readme, stored, rows, generated_at):
    errors = []
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.find(START) > readme.find(END):
        errors.append("README.md must contain exactly one ordered TABLE_START / TABLE_END pair")
    block = ""
    if readme.count(START) == 1 and readme.count(END) == 1:
        block = readme.split(START, 1)[1].split(END, 1)[0]
    table_rows = [ln for ln in block.splitlines() if ln.startswith("| **")]
    if len(table_rows) != len(rows):
        errors.append(f"displayed row count {len(table_rows)} != {len(rows)}")
    if block.count(CTA_TEXT) != len(rows):
        errors.append("CTA text count does not match displayed questions")
    if block.count(CTA_URL) != len(rows):
        errors.append("table CTA URL count does not match displayed questions")
    displayed_ids = {q["id"] for q in rows}
    for q in stored:
        should_show = in_display_window(q, generated_at)
        present = render_row(q) in block
        if should_show and not present:
            errors.append(f"{q['id']} is inside the 7-day window but missing from the table")
        if not should_show and present:
            errors.append(f"{q['id']} is outside the 7-day window but still displayed")
        if should_show and q.get("related_guide"):
            if with_utm(q["related_guide"]) not in block:
                errors.append(f"guide link missing for {q['id']}")
        if q["id"] in displayed_ids and q.get("role") != ROLE:
            errors.append(f"non-data question rendered: {q['id']}")
    if "github.com/hilinkjob/" in readme:
        errors.append("README must not link to other hilinkjob GitHub repositories")
    expected_latest = (
        format_date_added_with_year(rows[0]["date_added"], generated_at)
        if rows
        else format_generated_at(generated_at)
    )
    if f"Last updated: <b>{expected_latest}</b>" not in readme:
        errors.append(f"Last updated must use year-rollover date {expected_latest!r}")
    for q in rows:
        rolled = parse_date_added(q["date_added"], generated_at)
        wrong_year = f"{q['date_added']}, {generated_at.year}"
        if rolled.year != generated_at.year and wrong_year in readme:
            errors.append(
                f"{q['id']} date_added {q['date_added']!r} must not be shown as {wrong_year}"
            )
    for err in errors:
        print("INVALID:", err)
    print(
        f"validated README.md: stored {len(stored)} Data questions, "
        f"displayed {len(rows)}, issues: {len(errors)}"
    )
    return not errors


def main():
    data = json.load(open(QUESTIONS, encoding="utf-8"))
    unknown = sorted({q.get("role") for q in data["questions"]} - {ROLE})
    if unknown:
        sys.exit(f"questions.json has roles other than data: {unknown}")
    readme = open(README, encoding="utf-8").read()
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit("README.md must contain exactly one TABLE_START and one TABLE_END marker")
    block, stored, rows, generated_at = build_block(data)
    pre, rest = readme.split(START, 1)
    _, post = rest.split(END, 1)
    readme = pre + START + "\n" + block + END + post
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(readme)
    dates = []
    for q in rows:
        if q["date_added"] not in dates:
            dates.append(q["date_added"])
    print(f"README.md updated: {len(rows)} of {len(stored)} Data questions rendered")
    print(f"generated_at: {generated_at.isoformat()}")
    print(f"displayed dates: {', '.join(dates) if dates else '(none)'}")
    if not validate(data, readme, stored, rows, generated_at):
        sys.exit(1)


if __name__ == "__main__":
    main()
