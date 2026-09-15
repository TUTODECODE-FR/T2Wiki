#!/usr/bin/env bash
#
# sync-courses.sh — Import T2DECODE courses as T2WIKI fiches.
#
# 1. Clones (or updates) the public T2DECODE repo, shallow, into .tmp-t2decode/
# 2. Reads courses from assets/courses/courses_fr.json (fallback: assets/courses.json)
# 3. Converts each course into content/fiches/<id>.md (YAML front matter + Markdown)
#    and regenerates content/fiches/index.json (used by the fiches list view)
#
# Usage:  npm run sync:courses
#         T2DECODE_REPO=git@gitlab.com:tutodecode-org/T2DECODE.git bash scripts/sync-courses.sh

set -euo pipefail

REPO_URL="${T2DECODE_REPO:-https://gitlab.com/tutodecode-org/T2DECODE.git}"
WORKDIR=".tmp-t2decode"
DEST_DIR="content/fiches"

cd "$(dirname "$0")/.."

echo "==> Fetching T2DECODE (shallow) from ${REPO_URL}"
if [ -d "${WORKDIR}/.git" ]; then
  git -C "${WORKDIR}" fetch --depth 1 origin main
  git -C "${WORKDIR}" reset --hard origin/main
else
  rm -rf "${WORKDIR}"
  git clone --depth 1 "${REPO_URL}" "${WORKDIR}"
fi

# Pick the French courses source (preferred), fallback to the legacy merged file
if [ -f "${WORKDIR}/assets/courses/courses_fr.json" ]; then
  COURSES_JSON="${WORKDIR}/assets/courses/courses_fr.json"
elif [ -f "${WORKDIR}/assets/courses.json" ]; then
  COURSES_JSON="${WORKDIR}/assets/courses.json"
else
  echo "ERROR: no courses JSON found in T2DECODE assets." >&2
  exit 1
fi

echo "==> Source: ${COURSES_JSON}"
mkdir -p "${DEST_DIR}"

COURSES_JSON="${COURSES_JSON}" DEST_DIR="${DEST_DIR}" python3 - <<'PYEOF'
import json
import os
import re
import sys

src = os.environ["COURSES_JSON"]
dest = os.environ["DEST_DIR"]

with open(src, encoding="utf-8") as f:
    courses = json.load(f)

if not isinstance(courses, list):
    print("ERROR: courses JSON is not a list", file=sys.stderr)
    sys.exit(1)

def yq(value):
    """Quote a scalar as a YAML double-quoted string (JSON-compatible)."""
    return json.dumps(str(value), ensure_ascii=False)

def slug(text):
    text = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(text)).strip("-").lower()
    return text or "untitled"

index = []
for course in courses:
    cid = slug(course.get("id", course.get("title", "untitled")))
    fm = [
        "---",
        f"id: {yq(cid)}",
        f"title: {yq(course.get('title', cid))}",
        f"description: {yq(course.get('description', ''))}",
        f"category: {yq(course.get('category', 'divers'))}",
        f"level: {yq(course.get('level', ''))}",
        f"duration: {yq(course.get('duration', ''))}",
        "keywords:",
    ]
    for kw in course.get("keywords", []) or []:
        fm.append(f"  - {yq(kw)}")
    fm.append("source: \"T2DECODE\"")
    fm.append("---")
    fm.append("")

    body = list(fm)
    sections = course.get("content", []) or []
    for section in sections:
        title = section.get("title", "")
        if title:
            body.append(f"\n## {title}\n")
        content = section.get("content", "")
        if content:
            body.append(content.rstrip() + "\n")

    out_path = os.path.join(dest, f"{cid}.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(body).rstrip() + "\n")

    index.append({
        "id": cid,
        "title": course.get("title", cid),
        "description": course.get("description", ""),
        "category": course.get("category", "divers"),
        "level": course.get("level", ""),
        "duration": course.get("duration", ""),
        "keywords": course.get("keywords", []) or [],
    })
    print(f"  + {out_path}")

index_path = os.path.join(dest, "index.json")
with open(index_path, "w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"==> {len(index)} fiches written, index at {index_path}")
PYEOF

echo "==> Done. Review changes, then commit and open a Merge Request."
