#!/usr/bin/env python3
"""T2Wiki static site generator.

Builds a plain-HTML, fully offline wiki (FR + EN) from:
  - content/<lang>/logiciels/*.md   software articles (Wikipedia-style, with infobox)
  - content/<lang>/notions/*.md     concept articles, linked to each other
  - data/courses/*.tdc              T2DECODE course catalogue (TDC DSL v2)

Output: site/ (relative links only, no external resource), ready to be zipped
and signed by the T2C Phantom seeder, or opened directly from disk.

Usage:
  python3 build.py                       # build into site/
  python3 build.py --sync ../T2DECODE    # refresh data/courses from a T2DECODE checkout, then build
  python3 build.py --serve               # build, then serve on http://127.0.0.1:8000
Standard library only.
"""

import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
COURSES_DIR = ROOT / "data" / "courses"
STATIC = ROOT / "static"
OUT = ROOT / "site"

LANGS = ("fr", "en")

# Section folder names in the generated site, per language.
SECTIONS = {
    "fr": {"logiciels": "logiciels", "notions": "notions", "cours": "cours"},
    "en": {"logiciels": "software", "notions": "concepts", "cours": "courses"},
}

T = {
    "fr": {
        "site": "T2Wiki",
        "tagline": "Le wiki pédagogique de l'association TUTODECODE",
        "home": "Accueil", "software": "Logiciels", "courses": "Cours", "concepts": "Notions",
        "search": "Rechercher", "search_ph": "Rechercher dans T2Wiki…",
        "other_lang": "English", "contents": "Sommaire",
        "related_courses": "Cours liés dans T2DECODE", "related_concepts": "Notions liées",
        "chapters": "Chapitres", "questions": "questions d'entraînement",
        "level": "Niveau", "duration": "Durée", "category": "Catégorie", "keywords": "Mots-clés",
        "course_note": "Fiche d'index générée depuis le catalogue de cours de l'application T2DECODE. "
                       "Le cours complet (chapitres, exercices, questionnaires) se suit dans l'application, hors ligne.",
        "course_lang_note": "",
        "lic_wiki": "Textes sous licence CC BY-SA 4.0. Code du générateur sous GNU GPL v3.",
        "lic_course": "Extrait du catalogue T2DECODE, sous licence CC BY-NC-SA 4.0.",
        "publisher": "Édité par l'association TUTODECODE (loi 1901, SIREN 102 763 133, RNA W134011896).",
        "no_js": "La recherche demande JavaScript. Toutes les pages restent accessibles depuis les index.",
        "results": "résultat(s)", "all_courses": "Tous les cours", "all_software": "Tous les logiciels",
        "all_concepts": "Toutes les notions",
        "courses_intro": "Index des {n} cours de l'application T2DECODE, construit automatiquement depuis son catalogue.",
        "software_intro": "Les logiciels publiés par l'association TUTODECODE.",
        "concepts_intro": "Les notions de base, reliées entre elles et aux cours qui les approfondissent.",
        "edit": "Proposer une modification",
    },
    "en": {
        "site": "T2Wiki",
        "tagline": "The learning wiki of the TUTODECODE association",
        "home": "Home", "software": "Software", "courses": "Courses", "concepts": "Concepts",
        "search": "Search", "search_ph": "Search T2Wiki…",
        "other_lang": "Français", "contents": "Contents",
        "related_courses": "Related T2DECODE courses", "related_concepts": "Related concepts",
        "chapters": "Chapters", "questions": "practice questions",
        "level": "Level", "duration": "Duration", "category": "Category", "keywords": "Keywords",
        "course_note": "Index entry generated from the course catalogue of the T2DECODE app. "
                       "The full course (chapters, exercises, quizzes) is taken in the app, offline.",
        "course_lang_note": "This course is written in French.",
        "lic_wiki": "Text under CC BY-SA 4.0. Generator code under GNU GPL v3.",
        "lic_course": "Excerpt from the T2DECODE catalogue, under CC BY-NC-SA 4.0.",
        "publisher": "Published by the TUTODECODE association (French non-profit, SIREN 102 763 133, RNA W134011896).",
        "no_js": "Search needs JavaScript. Every page is still reachable from the indexes.",
        "results": "result(s)", "all_courses": "All courses", "all_software": "All software",
        "all_concepts": "All concepts",
        "courses_intro": "Index of the {n} courses of the T2DECODE app, built automatically from its catalogue.",
        "software_intro": "Software published by the TUTODECODE association.",
        "concepts_intro": "Core concepts, linked to each other and to the courses that go deeper.",
        "edit": "Suggest an edit",
    },
}

LEVELS = {
    "fr": {"beginner": "Débutant", "intermediate": "Intermédiaire", "advanced": "Avancé"},
    "en": {"beginner": "Beginner", "intermediate": "Intermediate", "advanced": "Advanced"},
}
CATEGORIES = {
    "fr": {"network": "Réseau", "security": "Sécurité", "linux": "Linux", "devops": "DevOps",
           "programming": "Programmation", "python": "Python", "javascript": "JavaScript",
           "web": "Web", "sql": "Bases de données"},
    "en": {"network": "Networking", "security": "Security", "linux": "Linux", "devops": "DevOps",
           "programming": "Programming", "python": "Python", "javascript": "JavaScript",
           "web": "Web", "sql": "Databases"},
}

REPO_URL = "https://github.com/TUTODECODE-FR/T2Wiki"

errors = []


# --------------------------------------------------------------------------- parsing

def parse_front_matter(text, src):
    """Parse a minimal front matter block: `key: value` lines, and one nested
    level for keys with no value (e.g. `infobox:` followed by `  Label: value`)."""
    if not text.startswith("---\n"):
        errors.append(f"{src}: missing front matter")
        return {}, text
    end = text.index("\n---\n", 4)
    meta, current = {}, None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and current is not None:
            k, _, v = line.strip().partition(":")
            meta[current].append((k.strip(), v.strip()))
            continue
        k, _, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if v:
            meta[k] = v
            current = None
        else:
            meta[k] = []
            current = k
    return meta, text[end + 5:]


TDC_STR = r'"((?:[^"\\]|\\.)*)"'


def tdc_field(block, key):
    m = re.search(r"^\s+" + key + r":\s*" + TDC_STR, block, re.M)
    return json.loads('"' + m.group(1) + '"') if m else ""


def parse_tdc(path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r'^course\s+"([^"]+)"\s*\{', text, re.M)
    if not m:
        errors.append(f"{path.name}: no course block")
        return None
    starts = [x.start() for x in re.finditer(r"^  module\s+\"", text, re.M)]
    head = text[m.end(): starts[0] if starts else len(text)]
    desc = re.search(r'description:\s*"""\n?(.*?)"""', head, re.S)
    kw = re.search(r"^\s+keywords:\s*(\[.*\])\s*$", head, re.M)
    modules = []
    for i, s in enumerate(starts):
        block = text[s: starts[i + 1] if i + 1 < len(starts) else len(text)]
        mid = re.match(r'  module\s+"([^"]+)"', block).group(1)
        modules.append({"id": mid, "title": tdc_field(block, "title"), "duration": tdc_field(block, "duration")})
    return {
        "id": m.group(1),
        "title": tdc_field(head, "title"),
        "description": desc.group(1).strip() if desc else "",
        "category": tdc_field(head, "category"),
        "level": tdc_field(head, "level"),
        "duration": tdc_field(head, "duration"),
        "keywords": json.loads(kw.group(1)) if kw else [],
        "modules": modules,
        "questions": len(re.findall(r"^\s+question\s", text, re.M)),
    }


# --------------------------------------------------------------------------- markdown

class Ctx:
    """Rendering context: current language, relative root, link resolver."""

    def __init__(self, lang, root, pages, src):
        self.lang, self.root, self.pages, self.src = lang, root, pages, src


def resolve_wiki(target, ctx):
    """[[id]] -> notion, [[logiciel:id]], [[cours:id]] -> (href, default label)."""
    kind, _, slug = target.rpartition(":")
    kind = kind or "notions"
    kind = {"logiciel": "logiciels", "cours": "cours", "notion": "notions"}.get(kind, kind)
    page = ctx.pages.get((ctx.lang, kind, slug))
    if not page:
        errors.append(f"{ctx.src}: broken wiki link [[{target}]]")
        return "#", slug
    return ctx.root + page["url"], page["title"]


def inline(s, ctx):
    s = html.escape(s, quote=False)
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", keep_code, s)

    def wiki(m):
        href, label = resolve_wiki(m.group(1).strip(), ctx)
        return f'<a href="{href}">{m.group(2) or label}</a>'

    s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", wiki, s)

    def link(m):
        url = m.group(2)
        ext = url.startswith(("http://", "https://"))
        attrs = ' class="ext" rel="noopener"' if ext else ""
        return f'<a href="{html.escape(url)}"{attrs}>{m.group(1)}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)


def slugify(s):
    s = re.sub(r"[^\w\s-]", "", s.lower(), flags=re.U)
    return re.sub(r"[\s_]+", "-", s).strip("-")


def markdown(text, ctx):
    """Small Markdown subset: headings, paragraphs, lists, tables, quotes, code."""
    out, toc = [], []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            lang = line[3:].strip()
            body = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            cls = f' class="lang-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(body))}</code></pre>")
            continue
        h = re.match(r"(#{2,4})\s+(.*)", line)
        if h:
            level, title = len(h.group(1)), h.group(2).strip()
            anchor = slugify(title)
            if level == 2:
                toc.append((anchor, title))
            out.append(f'<h{level} id="{anchor}">{inline(title, ctx)}</h{level}>')
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, *body = rows
            th = "".join(f"<th>{inline(c, ctx)}</th>" for c in head)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c, ctx)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="table"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        if line.startswith("> "):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(quote), ctx)}</p></blockquote>")
            continue
        lm = re.match(r"(\s*)([-*]|\d+\.)\s+", line)
        if lm:
            tag = "ol" if lm.group(2)[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                    i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, ctx)}</li>" for x in items) + f"</{tag}>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{2,4}\s|```|\||> |\s*([-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para), ctx)}</p>")
    return "\n".join(out), toc


# --------------------------------------------------------------------------- templates

def page_html(lang, root, title, body, *, alt_url=None, lic="wiki", desc="", edit_path=None):
    t = T[lang]
    s = SECTIONS[lang]
    other = "en" if lang == "fr" else "fr"
    alt = f'{root}{alt_url}' if alt_url else f"{root}{other}/index.html"
    edit = (f' · <a class="ext" rel="noopener" href="{REPO_URL}/blob/main/{edit_path}">{t["edit"]}</a>'
            if edit_path else "")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — T2Wiki</title>
<meta name="description" content="{html.escape(desc or t['tagline'])}">
<link rel="stylesheet" href="{root}static/style.css">
<link rel="icon" href="{root}static/logos/tutodecode.png">
<link rel="alternate" hreflang="{other}" href="{alt}">
</head>
<body>
<a class="skip" href="#main">{'Aller au contenu' if lang == 'fr' else 'Skip to content'}</a>
<header class="top">
  <a class="brand" href="{root}{lang}/index.html"><img src="{root}static/logos/tutodecode.png" alt="" width="36" height="36"><span>T2Wiki</span></a>
  <nav aria-label="{'Navigation principale' if lang == 'fr' else 'Main navigation'}">
    <a href="{root}{lang}/{s['logiciels']}/index.html">{t['software']}</a>
    <a href="{root}{lang}/{s['cours']}/index.html">{t['courses']}</a>
    <a href="{root}{lang}/{s['notions']}/index.html">{t['concepts']}</a>
  </nav>
  <form class="search" action="{root}{lang}/search.html" method="get" role="search">
    <input type="search" name="q" placeholder="{t['search_ph']}" aria-label="{t['search']}">
  </form>
  <a class="lang" href="{alt}" hreflang="{other}" lang="{other}">{t['other_lang']}</a>
</header>
<main id="main">
{body}
</main>
<footer>
  <p>{t['lic_course'] if lic == 'course' else t['lic_wiki']}{edit}</p>
  <p>{t['publisher']}</p>
</footer>
</body>
</html>
"""


def infobox_html(meta, ctx):
    if not meta.get("infobox"):
        return ""
    logo = meta.get("logo")
    img = (f'<img src="{ctx.root}static/logos/{html.escape(logo)}" alt="{html.escape(meta["title"])}" width="140" height="140">'
           if logo else "")
    rows = "".join(f"<tr><th>{inline(k, ctx)}</th><td>{inline(v, ctx)}</td></tr>" for k, v in meta["infobox"])
    return f'<aside class="infobox"><p class="ib-title">{html.escape(meta["title"])}</p>{img}<table>{rows}</table></aside>'


def toc_html(toc, lang):
    if len(toc) < 3:
        return ""
    items = "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in toc)
    return f'<nav class="toc" aria-label="{T[lang]["contents"]}"><p>{T[lang]["contents"]}</p><ol>{items}</ol></nav>'


def card_list(items, root):
    lis = "".join(
        f'<li><a href="{root}{p["url"]}">{html.escape(p["title"])}</a>'
        f'{"<span class=meta>" + html.escape(p["meta"]) + "</span>" if p.get("meta") else ""}'
        f'<p>{html.escape(p["summary"])}</p></li>' for p in items)
    return f'<ul class="cards">{lis}</ul>'


# --------------------------------------------------------------------------- build

def norm(s):
    return s.lower().strip()


def build():
    errors.clear()
    # Empty the output folder instead of deleting it: macOS may refuse to remove
    # a folder created by another app (iCloud-synced Documents, provenance attribute).
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        for entry in OUT.iterdir():
            if entry.is_dir() and not entry.is_symlink():
                shutil.rmtree(entry)
            else:
                entry.unlink()
    except PermissionError as exc:
        sys.exit(f"Cannot clean {OUT}: {exc}\nDelete it in Finder, or build elsewhere with --out DIR.")
    shutil.copytree(STATIC, OUT / "static")

    courses = sorted(filter(None, (parse_tdc(p) for p in COURSES_DIR.glob("*.tdc"))), key=lambda c: c["title"].lower())

    # 1. Register every page so wiki links can be resolved before rendering.
    pages = {}
    articles = {}
    for lang in LANGS:
        for kind in ("logiciels", "notions"):
            for path in sorted((CONTENT / lang / kind).glob("*.md")):
                meta, body = parse_front_matter(path.read_text(encoding="utf-8"), path.relative_to(ROOT))
                slug = path.stem
                url = f"{lang}/{SECTIONS[lang][kind]}/{slug}.html"
                kws = {norm(k) for k in meta.get("keywords", "").split(",") if k.strip()}
                entry = {"title": meta.get("title", slug), "summary": meta.get("summary", ""), "url": url,
                         "kind": kind, "slug": slug, "keywords": kws, "meta": meta.get("status", ""),
                         "order": int(meta.get("order", 99))}
                pages[(lang, kind, slug)] = entry
                articles[(lang, kind, slug)] = (meta, body, path)
        for c in courses:
            url = f"{lang}/{SECTIONS[lang]['cours']}/{c['id']}.html"
            pages[(lang, "cours", c["id"])] = {
                "title": c["title"], "summary": c["description"].split("\n")[0], "url": url, "kind": "cours",
                "slug": c["id"], "keywords": {norm(k) for k in c["keywords"]},
                "meta": f'{LEVELS[lang].get(c["level"], c["level"])} · {c["duration"]}'}

    def alt_url(lang, kind, slug):
        other = "en" if lang == "fr" else "fr"
        p = pages.get((other, kind, slug))
        return p["url"] if p else None

    def related(lang, kind, kws, exclude):
        return [p for (l, k, s), p in pages.items()
                if l == lang and k == kind and s != exclude and p["keywords"] & kws]

    def write(rel, content):
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")

    for lang in LANGS:
        t, s = T[lang], SECTIONS[lang]

        # 2. Articles (software + concepts).
        for (l, kind, slug), (meta, body, path) in articles.items():
            if l != lang:
                continue
            root = "../../"
            ctx = Ctx(lang, root, pages, path.relative_to(ROOT))
            content, toc = markdown(body, ctx)
            kws = pages[(lang, kind, slug)]["keywords"]
            extra = ""
            rel_concepts = related(lang, "notions", kws, slug)
            rel_courses = related(lang, "cours", kws, None)
            if rel_concepts:
                extra += f'<h2 id="liees">{t["related_concepts"]}</h2>' + card_list(rel_concepts, root)
            if rel_courses:
                extra += f'<h2 id="cours-lies">{t["related_courses"]}</h2>' + card_list(rel_courses, root)
            lead = f'<p class="lead">{inline(meta.get("summary", ""), ctx)}</p>' if meta.get("summary") else ""
            html_body = (f'<article class="wiki"><h1>{html.escape(meta.get("title", slug))}</h1>'
                         f'{infobox_html(meta, ctx)}{lead}{toc_html(toc, lang)}{content}{extra}</article>')
            write(pages[(lang, kind, slug)]["url"],
                  page_html(lang, root, meta.get("title", slug), html_body, alt_url=alt_url(lang, kind, slug),
                            desc=meta.get("summary", ""), edit_path=str(path.relative_to(ROOT))))

        # 3. Course index pages.
        for c in courses:
            root = "../../"
            ctx = Ctx(lang, root, pages, f"data/courses/{c['id']}.tdc")
            kws = {norm(k) for k in c["keywords"]}
            level = LEVELS[lang].get(c["level"], c["level"])
            cat = CATEGORIES[lang].get(c["category"], c["category"])
            desc = "".join(f"<p>{html.escape(p).replace(chr(10), '<br>')}</p>"
                           for p in c["description"].split("\n\n") if p.strip())
            mods = "".join(f'<li>{html.escape(m["title"])}'
                           f'{" <span class=meta>" + html.escape(m["duration"]) + "</span>" if m["duration"] else ""}</li>'
                           for m in c["modules"])
            box = (f'<aside class="infobox"><p class="ib-title">{html.escape(c["title"])}</p><table>'
                   f'<tr><th>{t["category"]}</th><td>{html.escape(cat)}</td></tr>'
                   f'<tr><th>{t["level"]}</th><td>{html.escape(level)}</td></tr>'
                   f'<tr><th>{t["duration"]}</th><td>{html.escape(c["duration"])}</td></tr>'
                   f'<tr><th>{t["chapters"]}</th><td>{len(c["modules"])}</td></tr>'
                   f'<tr><th>Quiz</th><td>{c["questions"]} {t["questions"]}</td></tr>'
                   f'<tr><th>{"Application" if lang == "fr" else "App"}</th><td>{inline("[[logiciel:t2decode]]", ctx)}</td></tr>'
                   f'</table></aside>')
            rel_concepts = related(lang, "notions", kws, None)
            rel_courses = related(lang, "cours", kws, c["id"])
            lang_note = f'<p class="note">{t["course_lang_note"]}</p>' if t["course_lang_note"] else ""
            body = (f'<article class="wiki"><h1>{html.escape(c["title"])}</h1>{box}'
                    f'<p class="note">{t["course_note"]}</p>{lang_note}<div lang="fr">{desc}</div>'
                    f'<h2 id="chapitres">{t["chapters"]}</h2><ol class="chapters" lang="fr">{mods}</ol>'
                    f'<h2 id="mots-cles">{t["keywords"]}</h2><p class="tags" lang="fr">'
                    + "".join(f"<span>{html.escape(k)}</span>" for k in c["keywords"]) + "</p>"
                    + (f'<h2 id="liees">{t["related_concepts"]}</h2>' + card_list(rel_concepts, root) if rel_concepts else "")
                    + (f'<h2 id="proches">{t["related_courses"]}</h2>' + card_list(rel_courses, root) if rel_courses else "")
                    + "</article>")
            write(pages[(lang, "cours", c["id"])]["url"],
                  page_html(lang, root, c["title"], body, alt_url=alt_url(lang, "cours", c["id"]), lic="course",
                            desc=c["description"].split("\n")[0][:200]))

        # 4. Section indexes.
        root = "../../"
        soft = sorted((p for (l, k, _), p in pages.items() if l == lang and k == "logiciels"), key=lambda p: (p["order"], p["title"]))
        notions = sorted((p for (l, k, _), p in pages.items() if l == lang and k == "notions"), key=lambda p: p["title"].lower())
        write(f"{lang}/{s['logiciels']}/index.html", page_html(
            lang, root, t["software"], f'<h1>{t["software"]}</h1><p class="lead">{t["software_intro"]}</p>' + card_list(soft, root),
            alt_url=f"{'en' if lang == 'fr' else 'fr'}/{SECTIONS['en' if lang == 'fr' else 'fr']['logiciels']}/index.html"))
        write(f"{lang}/{s['notions']}/index.html", page_html(
            lang, root, t["concepts"], f'<h1>{t["concepts"]}</h1><p class="lead">{t["concepts_intro"]}</p>' + card_list(notions, root),
            alt_url=f"{'en' if lang == 'fr' else 'fr'}/{SECTIONS['en' if lang == 'fr' else 'fr']['notions']}/index.html"))
        by_cat = {}
        for c in courses:
            by_cat.setdefault(CATEGORIES[lang].get(c["category"], c["category"]), []).append(pages[(lang, "cours", c["id"])])
        cat_html = "".join(f'<h2 id="{slugify(k)}">{html.escape(k)} <span class="meta">({len(v)})</span></h2>' + card_list(v, root)
                           for k, v in sorted(by_cat.items()))
        lang_note = f'<p class="note">{t["course_lang_note"]}</p>' if t["course_lang_note"] else ""
        write(f"{lang}/{s['cours']}/index.html", page_html(
            lang, root, t["courses"],
            f'<h1>{t["courses"]}</h1><p class="lead">{t["courses_intro"].format(n=len(courses))}</p>{lang_note}{cat_html}',
            alt_url=f"{'en' if lang == 'fr' else 'fr'}/{SECTIONS['en' if lang == 'fr' else 'fr']['cours']}/index.html",
            lic="course"))

        # 5. Home + search.
        root = "../"
        home_md = CONTENT / lang / "accueil.md"
        meta, body = parse_front_matter(home_md.read_text(encoding="utf-8"), home_md.relative_to(ROOT))
        intro, _ = markdown(body, Ctx(lang, root, pages, home_md.relative_to(ROOT)))
        home = (f'<section class="hero"><img src="{root}static/logos/tutodecode.png" alt="" width="96" height="96">'
                f'<div><h1>T2Wiki</h1><p class="lead">{t["tagline"]}</p></div></section>{intro}'
                f'<h2>{t["software"]}</h2>{card_list(soft, root)}'
                f'<p><a href="{s["cours"]}/index.html">{t["all_courses"]} ({len(courses)})</a> · '
                f'<a href="{s["notions"]}/index.html">{t["all_concepts"]} ({len(notions)})</a></p>')
        write(f"{lang}/index.html", page_html(lang, root, t["home"], home, alt_url=f"{'en' if lang == 'fr' else 'fr'}/index.html",
                                              edit_path=str(home_md.relative_to(ROOT))))
        index = [{"t": p["title"], "u": "../" + p["url"], "s": p["summary"] if len(p["summary"]) <= 180 else p["summary"][:180].rsplit(" ", 1)[0] + "…", "k": " ".join(sorted(p["keywords"])),
                  "c": {"logiciels": t["software"], "notions": t["concepts"], "cours": t["courses"]}[p["kind"]]}
                 for (l, _, _), p in pages.items() if l == lang]
        write(f"{lang}/search-index.js", "window.T2WIKI_INDEX = " + json.dumps(index, ensure_ascii=False) + ";\n")
        write(f"{lang}/search.html", page_html(
            lang, root, t["search"],
            f'<h1>{t["search"]}</h1><noscript><p class="note">{t["no_js"]}</p></noscript>'
            f'<p id="count" class="meta" data-label="{t["results"]}"></p><ul id="results" class="cards"></ul>'
            f'<script src="search-index.js"></script><script src="../static/search.js"></script>',
            alt_url=f"{'en' if lang == 'fr' else 'fr'}/search.html"))

    # 6. Root: language choice (French by default).
    write("index.html", """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>T2Wiki — TUTODECODE</title>
<meta http-equiv="refresh" content="0; url=fr/index.html">
<link rel="stylesheet" href="static/style.css"></head>
<body><main id="main"><h1>T2Wiki</h1>
<p><a href="fr/index.html" lang="fr">Français</a> · <a href="en/index.html" lang="en">English</a></p></main></body></html>
""")

    if errors:
        print("Build failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    n = sum(1 for _ in OUT.rglob("*.html"))
    print(f"T2Wiki: {n} pages, {len(courses)} courses -> {OUT}/")


def sync(t2decode):
    src = Path(t2decode).expanduser() / "assets" / "courses" / "fr"
    files = sorted(src.glob("*.tdc"))
    if not files:
        sys.exit(f"No .tdc course found in {src}")
    for old in COURSES_DIR.glob("*.tdc"):
        old.unlink()
    for f in files:
        shutil.copy2(f, COURSES_DIR / f.name)
    print(f"Synced {len(files)} courses from {src}")


def serve(port):
    import functools
    import http.server
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Serving on http://127.0.0.1:{port}/")
        httpd.serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sync", metavar="T2DECODE_DIR", help="refresh data/courses from a T2DECODE checkout")
    ap.add_argument("--serve", action="store_true", help="serve site/ on 127.0.0.1 after building")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--out", metavar="DIR", help="output folder (default: site/)")
    args = ap.parse_args()
    if args.out:
        OUT = Path(args.out).expanduser().resolve()
    if args.sync:
        sync(args.sync)
    build()
    if args.serve:
        serve(args.port)
