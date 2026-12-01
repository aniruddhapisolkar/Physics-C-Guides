#!/usr/bin/env python3
"""Mechanical audit for the AP Physics C textbooks.

Checks structure, learner-facing metadata leakage, LaTeX balance, SVG validity
and style conformance, cross-file link resolution, and cross-subject redundancy.

Usage:
    python3 scripts/audit_check.py            # full repository
    python3 scripts/audit_check.py 2.6        # one topic number
Exit code 1 when any error is found; warnings do not fail the run.
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PALETTE = {
    "#30343B", "#A0A5AD", "#537DA6", "#B96565", "#648D79", "#B29459", "#8276A8",
    "#ffffff", "#FFFFFF", "none", "currentColor",
}
STROKE_WIDTHS = {"1", "1.4", "1.5", "2", "0.5"}

BANNED = [
    (r"\b\d{1,2}\.\d{1,2}\.[A-Z]\b", "learning-objective code"),
    (r"\bE?K\s*\d+\.\d+\b", "essential-knowledge code"),
    (r"(?i)\blearning objective\b", "learning objective mention"),
    (r"(?i)\bessential knowledge\b", "essential knowledge mention"),
    (r"(?i)\bscience practice\b", "science practice mention"),
    (r"(?i)\bprerequisite", "prerequisite metadata"),
    (r"(?i)\bdifficulty\b", "difficulty rating"),
    (r"(?i)\breading time\b", "reading-time metadata"),
    (r"(?i)\bmastery\b", "mastery indicator"),
    (r"(?i)\blearning outcome", "learning-outcome metadata"),
    (r"(?i)\bunit at a glance\b", "CED metadata"),
    (r"(?i)\btopic overview\b", "administrative heading"),
    (r"\[\^[a-z0-9-]+\]", "footnote marker"),
    (r"\\operatorname", "unsupported macro \\operatorname; use \\mathrm"),
    (r"\\substack|\\bm\{|\\label\{|\\eqref\{|\\tag\{|\\newcommand|\\require", "macro not supported by GitHub math"),
]

errors = defaultdict(list)
warnings = defaultdict(list)


def err(where, msg):
    errors[where].append(msg)


def warn(where, msg):
    warnings[where].append(msg)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def curriculum():
    return json.loads(read(os.path.join(ROOT, "internal", "curriculum.json")))


def check_markdown(course, num, meta, only):
    rel = f"{course}/{num}.md"
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        err(rel, "missing topic file")
        return None
    if only and num != only:
        return None
    text = read(path)
    body = text

    if body.lstrip().startswith("---"):
        err(rel, "YAML frontmatter present")

    headings = re.findall(r"^(#{1,6})\s+(.*)$", body, re.M)
    h1 = [h for h in headings if len(h[0]) == 1]
    expected = f"{num} {meta['name']}"
    if not h1:
        err(rel, "no level-1 heading")
    elif len(h1) > 1:
        err(rel, f"{len(h1)} level-1 headings; exactly one allowed")
    elif h1[0][1].strip() != expected:
        err(rel, f"heading {h1[0][1]!r} != official {expected!r}")
    for level, title in headings:
        if len(level) > 1:
            warn(rel, f"subheading present: {'#'*len(level)} {title}")

    for pattern, label in BANNED:
        for m in re.finditer(pattern, body):
            line = body[: m.start()].count("\n") + 1
            err(rel, f"{label} at line {line}: {m.group(0)!r}")

    # LaTeX balance
    display = re.findall(r"\$\$(.+?)\$\$", body, re.S)
    stripped = re.sub(r"\$\$(.+?)\$\$", "", body, flags=re.S)
    if stripped.count("$$") % 2:
        err(rel, "unbalanced $$ delimiters")
    inline_ticks = len(re.findall(r"(?<!\$)\$(?!\$)", stripped))
    if inline_ticks % 2:
        err(rel, "unbalanced $ delimiters")
    for env in set(re.findall(r"\\begin\{(\w+\*?)\}", body)):
        if body.count("\\begin{%s}" % env) != body.count("\\end{%s}" % env):
            err(rel, f"unbalanced environment {env}")
    for bad in ("\\begin{equation}", "\\["):
        if bad in body:
            warn(rel, f"{bad} used; use $$...$$ display math")
    if not display and not inline_ticks:
        warn(rel, "no mathematics at all")

    # links and images
    for target in re.findall(r"\]\(([^)\s]+)\)", body):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
            err(rel, f"broken link or image: {target}")
    for src in re.findall(r"<img[^>]+src=\"([^\"]+)\"", body):
        if not src.startswith("http"):
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), src))):
                err(rel, f"broken image: {src}")

    words = len(re.findall(r"\b\w+\b", body))
    if words < 250:
        warn(rel, f"only {words} words; topic likely incomplete")
    return body


def check_svg(path):
    rel = os.path.relpath(path, ROOT)
    raw = read(path)
    try:
        tree = ET.fromstring(raw)
    except ET.ParseError as exc:
        err(rel, f"invalid XML: {exc}")
        return
    tag = lambda e: e.tag.split("}")[-1]
    root = tree
    if tag(root) != "svg":
        err(rel, "root element is not svg")
        return
    if "viewBox" not in root.attrib:
        err(rel, "missing viewBox")
    if "width" not in root.attrib or "height" not in root.attrib:
        warn(rel, "missing width/height")
    kids = {tag(e) for e in root.iter()}
    if "title" not in kids:
        err(rel, "missing <title> accessibility element")
    if "desc" not in kids:
        err(rel, "missing <desc> accessibility element")
    for bad in ("script", "image", "foreignObject", "filter", "linearGradient", "radialGradient", "style"):
        if bad in kids:
            err(rel, f"forbidden element <{bad}>")
    if "text" not in kids:
        warn(rel, "no live <text> elements")

    ids = {e.attrib["id"] for e in root.iter() if "id" in e.attrib}
    used_markers = set()
    for e in root.iter():
        for k, v in e.attrib.items():
            if v.strip().lower().startswith("url(http") or "xlink:href" in k and v.startswith("http"):
                err(rel, "external reference")
            if k in ("href", "{http://www.w3.org/1999/xlink}href") and not v.startswith("#"):
                err(rel, f"non-local href: {v}")
            if k == "fill" or k == "stroke":
                if v.startswith("url(#"):
                    used_markers.add(v[5:-1])
                elif v.lower() not in {c.lower() for c in PALETTE} and not v.startswith("url("):
                    warn(rel, f"color outside palette: {v}")
            if k == "stroke-width" and v not in STROKE_WIDTHS:
                warn(rel, f"stroke-width {v} outside style scale")
    for m in used_markers - ids:
        err(rel, f"marker/paint reference #{m} not defined")
    if "<path" in raw and raw.count("<path") > 3 and raw.count("<text") == 0:
        warn(rel, "geometry only, no labels")


def sentences(text):
    text = re.sub(r"\$[^$]*\$", "", text)
    text = re.sub(r"[#*>_`\-|]", " ", text)
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [re.sub(r"\s+", " ", p).strip().lower() for p in parts if len(p.split()) >= 14]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    cur = curriculum()
    bodies = {}
    for course in ("mechanics", "electromagnetism"):
        for num, meta in sorted(cur[course]["topics"].items(),
                                key=lambda kv: tuple(int(x) for x in kv[0].split("."))):
            body = check_markdown(course, num, meta, only)
            if body:
                bodies[(course, num)] = body

    asset_dirs = [os.path.join(ROOT, "assets", "mechanics"), os.path.join(ROOT, "assets", "electromagnetism")]
    svg_count = 0
    for d in asset_dirs:
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if name.endswith(".svg"):
                svg_count += 1
                check_svg(os.path.join(d, name))

    # cross-subject redundancy
    mech = defaultdict(list)
    for (course, num), body in bodies.items():
        if course != "mechanics":
            continue
        for s in sentences(body):
            mech[s].append(num)
    seen = set()
    for (course, num), body in bodies.items():
        if course != "electromagnetism":
            continue
        for s in sentences(body):
            if s in mech and s not in seen:
                seen.add(s)
                warn(f"electromagnetism/{num}.md",
                     f"near-identical statement also in mechanics/{mech[s][0]}.md: {s[:70]}...")

    total_errors = sum(len(v) for v in errors.values())
    total_warnings = sum(len(v) for v in warnings.values())
    out = []
    out.append(f"topic files: {len(bodies)} / {len(cur['mechanics']['topics']) + len(cur['electromagnetism']['topics'])}")
    out.append(f"svgs: {svg_count}")
    out.append(f"errors: {total_errors}  warnings: {total_warnings}")
    for label, group in (("ERRORS", errors), ("WARNINGS", warnings)):
        if group:
            out.append(f"\n{label}")
            for where in sorted(group):
                out.append(f"  {where}")
                for msg in group[where]:
                    out.append(f"    - {msg}")
    print("\n".join(out))
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
