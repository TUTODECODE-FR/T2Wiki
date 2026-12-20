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
    m = re.search(r"^\s+" + key + r":\s*" + TDC_STR, block, re.MULTILINE)
    return json.loads('"' + m.group(1) + '"') if m else ""


def parse_tdc(path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r'^course\s+"([^"]+)"\s*\{', text, re.MULTILINE)
    if not m:
        errors.append(f"{path.name}: no course block")
        return None
    starts = [x.start() for x in re.finditer(r"^  module\s+\"", text, re.MULTILINE)]
    head = text[m.end(): starts[0] if starts else len(text)]
    desc = re.search(r'description:\s*"""\n?(.*?)"""', head, re.DOTALL)
    kw = re.search(r"^\s+keywords:\s*(\[.*\])\s*$", head, re.MULTILINE)
    modules = []
    for i, s in enumerate(starts):
        block = text[s: starts[i + 1] if i + 1 < len(starts) else len(text)]
        mm = re.match(r'  module\s+"([^"]+)"', block)
        if not mm:  # module sans nom entre guillemets : signalé au lieu de planter
            errors.append(f"{path.name}: module {i + 1} sans nom")
            continue
        mid = mm.group(1)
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
        "questions": len(re.findall(r"^\s+question\s", text, re.MULTILINE)),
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
        scheme = re.match(r"([a-zA-Z][a-zA-Z0-9+.-]*):", url)
        if url.startswith("//") or (scheme and scheme.group(1).lower() not in ("http", "https", "mailto")):
            return m.group(1)
        ext = url.startswith(("http://", "https://"))
        attrs = ' class="ext" rel="noopener"' if ext else ""
        return f'<a href="{html.escape(url)}"{attrs}>{m.group(1)}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)


def slugify(s):
    s = re.sub(r"[^\w\s-]", "", s.lower(), flags=re.UNICODE)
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

import datetime

UI = {
    "fr": {
        "tag_short": "L'encyclopédie libre de TUTODECODE",
        "from": "Un article de T2Wiki, l'encyclopédie libre de TUTODECODE.",
        "read": "Lire", "edit_tab": "Modifier", "history": "Historique",
        "navigation": "Navigation", "portals": "Portails", "ecosystem": "Écosystème",
        "random": "Article au hasard", "about": "À propos de T2Wiki", "top": "Début",
        "categories": "Catégories", "see_also": "Voir aussi",
        "welcome": "Bienvenue sur T2Wiki",
        "welcome_sub": "l'encyclopédie libre de l'association TUTODECODE, lisible sans Internet.",
        "articles": "articles", "langs": "langues",
        "featured": "Logiciel à la une", "read_more": "Lire l'article",
        "dyk": "Le saviez-vous ?", "portals_title": "Portails des cours",
        "ecosystem_title": "Les logiciels de l'association", "concepts_title": "Notions essentielles",
        "cat_software": "Logiciels de TUTODECODE", "cat_concepts": "Notions", "cat_courses": "Cours de T2DECODE",
        "status": "Statut", "course": "Cours", "quiz": "Quiz", "built": "Page générée le {d}.",
        "menu": "Menu", "hat_course": "Cet article décrit un cours de l'application {app}. Pour la liste complète, voir l'{idx}.",
        "idx": "index des cours", "home_crumb": "Accueil", "open_app": "Suivre ce cours dans",
    },
    "en": {
        "tag_short": "The free encyclopedia of TUTODECODE",
        "from": "From T2Wiki, the free encyclopedia of TUTODECODE.",
        "read": "Read", "edit_tab": "Edit", "history": "History",
        "navigation": "Navigation", "portals": "Portals", "ecosystem": "Ecosystem",
        "random": "Random article", "about": "About T2Wiki", "top": "Top",
        "categories": "Categories", "see_also": "See also",
        "welcome": "Welcome to T2Wiki",
        "welcome_sub": "the free encyclopedia of the TUTODECODE association, readable without Internet.",
        "articles": "articles", "langs": "languages",
        "featured": "Featured software", "read_more": "Read the article",
        "dyk": "Did you know?", "portals_title": "Course portals",
        "ecosystem_title": "The association's software", "concepts_title": "Core concepts",
        "cat_software": "TUTODECODE software", "cat_concepts": "Concepts", "cat_courses": "T2DECODE courses",
        "status": "Status", "course": "Course", "quiz": "Quiz", "built": "Page generated on {d}.",
        "menu": "Menu", "hat_course": "This article describes a course of the {app} app. For the full list, see the {idx}.",
        "idx": "course index", "home_crumb": "Home", "open_app": "Take this course in",
    },
}
for _l in LANGS:
    T[_l].update(UI[_l])

# Small line icons (24x24, stroke = currentColor).
ICONS = {
    "network": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "security": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "linux": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>',
    "devops": '<path d="M4 12a4 4 0 0 1 7-2.6l2 2.6 2 2.6A4 4 0 1 0 15 9l-2 3-2 3a4 4 0 1 1-7-3z"/>',
    "programming": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "python": '<path d="M9 4h5a3 3 0 0 1 3 3v4H8a3 3 0 0 0-3 3v1a3 3 0 0 0 3 3h1M15 20h-5a3 3 0 0 1-3-3v-4h9a3 3 0 0 0 3-3V9a3 3 0 0 0-3-3h-1"/>',
    "javascript": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M11 9v6a2 2 0 0 1-4 0M17 9.5a2 2 0 0 0-3 .5c0 2 3 1.5 3 3.5a2 2 0 0 1-3.5 1"/>',
    "web": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M6 6.5h.01M9 6.5h.01"/>',
    "sql": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    "logiciels": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    "cours": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7"/>',
    "notions": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "home": '<path d="M3 11l9-7 9 7M5 9.5V20h14V9.5"/>',
    "random": '<path d="M3 7h3l9 10h6M3 17h3l3-3.5M14 9.5L15 7h6M18 4l3 3-3 3M18 14l3 3-3 3"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18"/>',
}


def icon(name, size=20):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICONS.get(name, ICONS["cours"])}</svg>')


STATUS_CLASS = {"Disponible": "ok", "Available": "ok", "Pré-version": "pre", "Pre-release": "pre"}


def badge(text):
    if not text:
        return ""
    return f'<span class="badge {STATUS_CLASS.get(text, "wip")}">{html.escape(text)}</span>'


def page_html(lang, root, title, body, *, alt_url=None, lic="wiki", desc="", edit_path=None,
              crumbs=None, toc=None, tabs=False, cats=None, portals=None, wide=False):
    t, s = T[lang], SECTIONS[lang]
    other = "en" if lang == "fr" else "fr"
    alt = f"{root}{alt_url}" if alt_url else f"{root}{other}/index.html"
    L = f"{root}{lang}/"
    edit_url = f"{REPO_URL}/edit/main/{edit_path}" if edit_path else None
    hist_url = f"{REPO_URL}/commits/main/{edit_path}" if edit_path else None

    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{L}index.html">{t["home_crumb"]}</a>'] + [
            f'<a href="{u}">{html.escape(n)}</a>' if u else f'<span aria-current="page">{html.escape(n)}</span>'
            for n, u in crumbs]
        crumb_html = f'<nav class="crumbs" aria-label="Fil d\'Ariane">{" <span>›</span> ".join(parts)}</nav>'

    tabs_html = ""
    if tabs:
        tabs_html = (f'<div class="tabs"><span class="tab on">{t["read"]}</span>'
                     + (f'<a class="tab" rel="noopener" href="{edit_url}">{t["edit_tab"]}</a>'
                        f'<a class="tab" rel="noopener" href="{hist_url}">{t["history"]}</a>' if edit_url else "")
                     + f'<a class="tab lang-tab" href="{alt}" hreflang="{other}" lang="{other}">{icon("globe", 16)} {t["other_lang"]}</a></div>')

    side_toc = ""
    if toc:
        items = "".join(f'<li><a href="#{a}">{html.escape(x)}</a></li>' for a, x in toc)
        side_toc = (f'<nav class="toc-side" aria-label="{t["contents"]}"><p class="toc-h">{t["contents"]}</p>'
                    f'<ol><li><a href="#top">{t["top"]}</a></li>{items}</ol></nav>')

    cats_html = ""
    if cats:
        cats_html = (f'<div class="catlinks"><b>{t["categories"]} :</b> '
                     + " | ".join(f'<a href="{u}">{html.escape(n)}</a>' for n, u in cats) + "</div>")

    portal_links = "".join(
        f'<li><a href="{L}{s["cours"]}/index.html#{slugify(name)}">{icon(key, 16)} {html.escape(name)}</a></li>'
        for key, name in (portals or []))

    lic_txt = t["lic_course"] if lic == "course" else t["lic_wiki"]
    built = t["built"].format(d=datetime.date.today().isoformat())
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — T2Wiki</title>
<meta name="description" content="{html.escape(desc or t['tagline'])}">
<link rel="stylesheet" href="{root}static/style.css">
<link rel="icon" href="{root}static/logos/tutodecode.png">
<link rel="alternate" hreflang="{other}" href="{alt}">
</head>
<body id="top">
<a class="skip" href="#main">{'Aller au contenu' if lang == 'fr' else 'Skip to content'}</a>
<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-hidden="true">
<header class="top">
  <label for="nav-toggle" class="burger" title="{t['menu']}"><span></span><span></span><span></span></label>
  <a class="brand" href="{L}index.html"><img src="{root}static/logos/tutodecode.png" alt="" width="44" height="44">
    <span class="wordmark"><b>T2Wiki</b><small>{t['tag_short']}</small></span></a>
  <form class="search" action="{L}search.html" method="get" role="search">
    {icon("search", 18)}<input type="search" name="q" placeholder="{t['search_ph']}" aria-label="{t['search']}">
  </form>
  <a class="lang" href="{alt}" hreflang="{other}" lang="{other}">{icon("globe", 16)} {t['other_lang']}</a>
</header>
<div class="layout{' wide' if wide or not toc else ''}">
<aside class="side">
  <p class="side-h">{t['navigation']}</p>
  <ul>
    <li><a href="{L}index.html">{icon("home", 16)} {t['home']}</a></li>
    <li><a href="{L}{s['logiciels']}/index.html">{icon("logiciels", 16)} {t['software']}</a></li>
    <li><a href="{L}{s['cours']}/index.html">{icon("cours", 16)} {t['courses']}</a></li>
    <li><a href="{L}{s['notions']}/index.html">{icon("notions", 16)} {t['concepts']}</a></li>
    <li><a href="{L}search.html" data-random>{icon("random", 16)} {t['random']}</a></li>
  </ul>
  <p class="side-h">{t['portals']}</p>
  <ul>{portal_links}</ul>
  <p class="side-h">{t['ecosystem']}</p>
  <ul>
    <li><a href="{L}{s['logiciels']}/t2wiki.html">{t['about']}</a></li>
    <li><a class="ext" rel="noopener" href="https://tutodecode.org">tutodecode.org</a></li>
    <li><a class="ext" rel="noopener" href="{REPO_URL}">{'Code source' if lang == 'fr' else 'Source code'}</a></li>
  </ul>
</aside>
<main id="main">
{crumb_html}
{tabs_html}
{body}
{cats_html}
</main>
{side_toc}
</div>
<footer>
  <p>{built} {lic_txt}{' · <a rel="noopener" href="' + edit_url + '">' + t['edit'] + '</a>' if edit_url else ''}</p>
  <p>{t['publisher']} · <a href="{L}{s['logiciels']}/t2wiki.html">{t['about']}</a></p>
</footer>
<script src="{L}search-index.js" defer></script>
<script src="{root}static/site.js" defer></script>
</body>
</html>
"""


def infobox_html(meta, ctx):
    if not meta.get("infobox"):
        return ""
    logo = meta.get("logo")
    img = (f'<div class="ib-img"><img src="{ctx.root}static/logos/{html.escape(logo)}" alt="{html.escape(meta["title"])}" width="150" height="150"></div>'
           if logo else "")
    rows = "".join(f"<tr><th>{inline(k, ctx)}</th><td>{inline(v, ctx)}</td></tr>" for k, v in meta["infobox"])
    status = meta.get("status")
    st = f'<tr><th>{T[ctx.lang]["status"]}</th><td>{badge(status)}</td></tr>' if status else ""
    return (f'<aside class="infobox"><p class="ib-title">{html.escape(meta["title"])}</p>{img}'
            f'<table>{rows}{st}</table></aside>')


def toc_html(toc, lang):
    """Inline table of contents, shown only on narrow screens (CSS)."""
    if len(toc) < 3:
        return ""
    items = "".join(f'<li><a href="#{a}">{html.escape(x)}</a></li>' for a, x in toc)
    return f'<nav class="toc" aria-label="{T[lang]["contents"]}"><p>{T[lang]["contents"]}</p><ol>{items}</ol></nav>'


def card_list(items, root):
    lis = "".join(
        f'<li><a href="{root}{p["url"]}">{html.escape(p["title"])}</a>'
        f'{"<span class=meta>" + html.escape(p["meta"]) + "</span>" if p.get("meta") else ""}'
        f'<p>{html.escape(p["summary"])}</p></li>' for p in items)
    return f'<ul class="cards">{lis}</ul>'


def see_also(items, root):
    lis = "".join(f'<li><a href="{root}{p["url"]}">{html.escape(p["title"])}</a>'
                  f'{" — <span class=meta>" + html.escape(p["meta"]) + "</span>" if p.get("meta") and p["kind"] == "cours" else ""}</li>'
                  for p in items)
    return f'<ul class="see-also">{lis}</ul>'


def software_tiles(items, root):
    lis = "".join(
        f'<li><a href="{root}{p["url"]}"><img src="{root}static/logos/{html.escape(p["logo"])}" alt="" width="72" height="72">'
        f'<b>{html.escape(p["title"])}</b></a>{badge(p["meta"])}<p>{html.escape(p["summary"])}</p></li>'
        for p in items)
    return f'<ul class="tiles">{lis}</ul>'


def course_table(items, lang, root):
    t = T[lang]
    rows = "".join(
        f'<tr><td><a href="{root}{p["url"]}">{html.escape(p["title"])}</a></td>'
        f'<td><span class="lvl lvl-{p["level"]}">{html.escape(LEVELS[lang].get(p["level"], p["level"]))}</span></td>'
        f'<td>{html.escape(p["duration"])}</td><td>{p["chapters"]}</td><td>{p["questions"]}</td></tr>'
        for p in items)
    return (f'<div class="table"><table class="wikitable"><thead><tr><th>{t["course"]}</th><th>{t["level"]}</th>'
            f'<th>{t["duration"]}</th><th>{t["chapters"]}</th><th>{t["quiz"]}</th></tr></thead><tbody>{rows}</tbody></table></div>')


def desc_block(par):
    """Course description paragraph; lines starting with a bullet become a list."""
    lines = [x for x in par.split("\n") if x.strip()]
    head = [x for x in lines if not x.lstrip().startswith("•")]
    items = [x.lstrip()[1:].strip() for x in lines if x.lstrip().startswith("•")]
    out = "".join(f"<p>{html.escape(x)}</p>" for x in head)
    if items:
        out += "<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in items) + "</ul>"
    return out


def box(title, inner, ic=None, cls=""):
    return (f'<section class="box {cls}"><h2 class="box-h">{icon(ic, 18) if ic else ""}{html.escape(title)}</h2>'
            f'<div class="box-b">{inner}</div></section>')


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
                pages[(lang, kind, slug)] = {
                    "title": meta.get("title", slug), "summary": meta.get("summary", ""), "url": url,
                    "kind": kind, "slug": slug, "keywords": kws, "meta": meta.get("status", ""),
                    "order": int(meta.get("order", 99)), "logo": meta.get("logo", "tutodecode.png")}
                articles[(lang, kind, slug)] = (meta, body, path)
        for c in courses:
            url = f"{lang}/{SECTIONS[lang]['cours']}/{c['id']}.html"
            pages[(lang, "cours", c["id"])] = {
                "title": c["title"], "summary": c["description"].split("\n")[0], "url": url, "kind": "cours",
                "slug": c["id"], "keywords": {norm(k) for k in c["keywords"]},
                "meta": f'{LEVELS[lang].get(c["level"], c["level"])} · {c["duration"]}',
                "level": c["level"], "duration": c["duration"], "chapters": len(c["modules"]),
                "questions": c["questions"], "category": c["category"]}

    def other(lang):
        return "en" if lang == "fr" else "fr"

    def alt_url(lang, kind, slug):
        p = pages.get((other(lang), kind, slug))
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
        cat_counts = {}
        for c in courses:
            cat_counts[c["category"]] = cat_counts.get(c["category"], 0) + 1
        portals = sorted(((k, CATEGORIES[lang].get(k, k)) for k in cat_counts), key=lambda x: x[1])
        idx = {k: f"../../{lang}/{s[k]}/index.html" for k in ("logiciels", "notions", "cours")}
        common = {"portals": portals}

        # 2. Articles (software + concepts).
        for (l, kind, slug), (meta, body, path) in articles.items():
            if l != lang:
                continue
            root = "../../"
            ctx = Ctx(lang, root, pages, path.relative_to(ROOT))
            content, toc = markdown(body, ctx)
            kws = pages[(lang, kind, slug)]["keywords"]
            rel_concepts = related(lang, "notions", kws, slug)
            rel_courses = related(lang, "cours", kws, None)
            extra = ""
            if rel_concepts:
                extra += f'<h2 id="voir-aussi">{t["see_also"]}</h2>' + see_also(rel_concepts, root)
                toc = toc + [("voir-aussi", t["see_also"])]
            if rel_courses:
                extra += f'<h2 id="cours-lies">{t["related_courses"]}</h2>' + card_list(rel_courses, root)
                toc = toc + [("cours-lies", t["related_courses"])]
            lead = f'<p class="lead">{inline(meta.get("summary", ""), ctx)}</p>' if meta.get("summary") else ""
            section = t["software"] if kind == "logiciels" else t["concepts"]
            title = meta.get("title", slug)
            html_body = (f'<article class="wiki"><h1 class="page-title">{html.escape(title)}</h1>'
                         f'<p class="from">{t["from"]}</p>'
                         f'{infobox_html(meta, ctx)}{lead}{toc_html(toc, lang)}{content}{extra}</article>')
            cats = [(t["cat_software"] if kind == "logiciels" else t["cat_concepts"], idx[kind])]
            if meta.get("status"):
                cats.append((meta["status"], idx[kind]))
            write(pages[(lang, kind, slug)]["url"],
                  page_html(lang, root, title, html_body, alt_url=alt_url(lang, kind, slug),
                            desc=meta.get("summary", ""), edit_path=str(path.relative_to(ROOT)),
                            crumbs=[(section, idx[kind]), (title, None)], toc=toc, tabs=True, cats=cats, **common))

        # 3. Course index pages.
        for c in courses:
            root = "../../"
            ctx = Ctx(lang, root, pages, f"data/courses/{c['id']}.tdc")
            kws = {norm(k) for k in c["keywords"]}
            level = LEVELS[lang].get(c["level"], c["level"])
            cat = CATEGORIES[lang].get(c["category"], c["category"])
            desc = "".join(desc_block(p) for p in c["description"].split("\n\n") if p.strip())
            mods = "".join(f'<li><span>{html.escape(m["title"])}</span>'
                           f'{"<span class=meta>" + html.escape(m["duration"]) + "</span>" if m["duration"] else ""}</li>'
                           for m in c["modules"])
            app = inline("[[logiciel:t2decode]]", ctx)
            ib = (f'<aside class="infobox"><p class="ib-title">{html.escape(c["title"])}</p>'
                  f'<div class="ib-icon">{icon(c["category"], 64)}</div><table>'
                  f'<tr><th>{t["category"]}</th><td><a href="{idx["cours"]}#{slugify(cat)}">{html.escape(cat)}</a></td></tr>'
                  f'<tr><th>{t["level"]}</th><td><span class="lvl lvl-{c["level"]}">{html.escape(level)}</span></td></tr>'
                  f'<tr><th>{t["duration"]}</th><td>{html.escape(c["duration"])}</td></tr>'
                  f'<tr><th>{t["chapters"]}</th><td>{len(c["modules"])}</td></tr>'
                  f'<tr><th>{t["quiz"]}</th><td>{c["questions"]} {t["questions"]}</td></tr>'
                  f'<tr><th>{"Application" if lang == "fr" else "App"}</th><td>{app}</td></tr>'
                  f'</table></aside>')
            rel_concepts = related(lang, "notions", kws, None)
            rel_courses = related(lang, "cours", kws, c["id"])
            lang_note = f' {t["course_lang_note"]}' if t["course_lang_note"] else ""
            hat = t["hat_course"].format(app=app, idx=f'<a href="{idx["cours"]}">{t["idx"]}</a>')
            toc = [("presentation", "Présentation" if lang == "fr" else "Overview"), ("chapitres", t["chapters"]),
                   ("mots-cles", t["keywords"])]
            body = (f'<article class="wiki"><h1 class="page-title">{html.escape(c["title"])}</h1>'
                    f'<p class="from">{t["from"]}</p><div class="hatnote">{hat}{lang_note}</div>{ib}'
                    f'<h2 id="presentation">{toc[0][1]}</h2><div lang="fr">{desc}</div>'
                    f'<p class="note">{t["course_note"]}</p>'
                    f'<h2 id="chapitres">{t["chapters"]}</h2><ol class="chapters" lang="fr">{mods}</ol>'
                    f'<h2 id="mots-cles">{t["keywords"]}</h2><p class="tags" lang="fr">'
                    + "".join(f"<span>{html.escape(k)}</span>" for k in c["keywords"]) + "</p>")
            if rel_concepts:
                body += f'<h2 id="voir-aussi">{t["see_also"]}</h2>' + see_also(rel_concepts, root)
                toc.append(("voir-aussi", t["see_also"]))
            if rel_courses:
                body += f'<h2 id="proches">{t["related_courses"]}</h2>' + see_also(rel_courses, root)
                toc.append(("proches", t["related_courses"]))
            body += "</article>"
            cats = [(t["cat_courses"], idx["cours"]), (cat, f'{idx["cours"]}#{slugify(cat)}'), (level, idx["cours"])]
            write(pages[(lang, "cours", c["id"])]["url"],
                  page_html(lang, root, c["title"], body, alt_url=alt_url(lang, "cours", c["id"]), lic="course",
                            desc=c["description"].split("\n")[0][:200], crumbs=[(t["courses"], idx["cours"]), (cat, f'{idx["cours"]}#{slugify(cat)}'), (c["title"], None)],
                            toc=toc, tabs=True, cats=cats, **common))

        # 4. Section indexes.
        root = "../../"
        soft = sorted((p for (l, k, _), p in pages.items() if l == lang and k == "logiciels"), key=lambda p: (p["order"], p["title"]))
        notions = sorted((p for (l, k, _), p in pages.items() if l == lang and k == "notions"), key=lambda p: p["title"].lower())
        write(f"{lang}/{s['logiciels']}/index.html", page_html(
            lang, root, t["software"],
            f'<h1 class="page-title">{icon("logiciels", 28)} {t["software"]}</h1><p class="lead">{t["software_intro"]}</p>'
            + software_tiles(soft, root),
            alt_url=f"{other(lang)}/{SECTIONS[other(lang)]['logiciels']}/index.html", crumbs=[(t["software"], None)], **common))

        letters = {}
        for p in notions:
            letters.setdefault(p["title"][0].upper(), []).append(p)
        alpha = "".join(f'<section class="letter"><h2>{k}</h2>{see_also(v, root)}</section>' for k, v in sorted(letters.items()))
        write(f"{lang}/{s['notions']}/index.html", page_html(
            lang, root, t["concepts"],
            f'<h1 class="page-title">{icon("notions", 28)} {t["concepts"]}</h1><p class="lead">{t["concepts_intro"]}</p>'
            + card_list(notions, root) + f'<div class="alpha">{alpha}</div>',
            alt_url=f"{other(lang)}/{SECTIONS[other(lang)]['notions']}/index.html", crumbs=[(t["concepts"], None)], **common))

        by_cat = {}
        for c in courses:
            by_cat.setdefault(c["category"], []).append(pages[(lang, "cours", c["id"])])
        cat_nav = "".join(f'<a href="#{slugify(name)}">{icon(key, 18)} {html.escape(name)} <span class="meta">{len(by_cat[key])}</span></a>'
                          for key, name in portals)
        cat_html = "".join(
            f'<h2 id="{slugify(name)}">{icon(key, 22)} {html.escape(name)} <span class="meta">({len(by_cat[key])})</span></h2>'
            + course_table(by_cat[key], lang, root) for key, name in portals)
        lang_note = f'<p class="note">{t["course_lang_note"]}</p>' if t["course_lang_note"] else ""
        write(f"{lang}/{s['cours']}/index.html", page_html(
            lang, root, t["courses"],
            f'<h1 class="page-title">{icon("cours", 28)} {t["courses"]}</h1><p class="lead">{t["courses_intro"].format(n=len(courses))}</p>'
            f'{lang_note}<nav class="portal-grid">{cat_nav}</nav>{cat_html}',
            alt_url=f"{other(lang)}/{SECTIONS[other(lang)]['cours']}/index.html", lic="course",
            crumbs=[(t["courses"], None)], **common))

        # 5. Home (portal page) + search.
        root = "../"
        home_md = CONTENT / lang / "accueil.md"
        meta, body = parse_front_matter(home_md.read_text(encoding="utf-8"), home_md.relative_to(ROOT))
        hctx = Ctx(lang, root, pages, home_md.relative_to(ROOT))
        dyk, _ = markdown(body, hctx)
        featured = soft[datetime.date.today().toordinal() % len(soft)]
        n_articles = len(soft) + len(notions) + len(courses)
        feat = (f'<div class="featured"><img src="{root}static/logos/{html.escape(featured["logo"])}" alt="" width="110" height="110">'
                f'<div><h3><a href="{root}{featured["url"]}">{html.escape(featured["title"])}</a> {badge(featured["meta"])}</h3>'
                f'<p>{html.escape(featured["summary"])}</p><p><a href="{root}{featured["url"]}">{t["read_more"]} →</a></p></div></div>')
        portal_grid = "".join(
            f'<a href="{s["cours"]}/index.html#{slugify(name)}">{icon(key, 26)}<b>{html.escape(name)}</b>'
            f'<span class="meta">{cat_counts[key]} {t["courses"].lower()}</span></a>' for key, name in portals)
        chips = "".join(f'<a href="{root}{p["url"]}">{html.escape(p["title"])}</a>' for p in notions)
        home = (f'<section class="welcome"><img src="{root}static/logos/tutodecode.png" alt="" width="88" height="88">'
                f'<div><h1>{t["welcome"]}</h1><p>{inline(meta.get("intro", ""), hctx) if meta.get("intro") else t["welcome_sub"]}</p>'
                f'<p class="stats"><b>{n_articles}</b> {t["articles"]} · <b>{len(courses)}</b> {t["courses"].lower()} · <b>2</b> {t["langs"]}</p></div></section>'
                f'<div class="home-grid">'
                + box(t["featured"], feat, "logiciels", "feat")
                + box(t["dyk"], dyk, "notions", "dyk")
                + "</div>"
                + box(t["portals_title"], f'<nav class="portal-grid big">{portal_grid}</nav>', "cours")
                + box(t["ecosystem_title"], software_tiles(soft, root), "logiciels")
                + box(t["concepts_title"], f'<p class="chips">{chips}</p>', "notions"))
        write(f"{lang}/index.html", page_html(lang, root, t["home"], home, alt_url=f"{other(lang)}/index.html",
                                              edit_path=str(home_md.relative_to(ROOT)), wide=True, **common))
        index = [{"t": p["title"], "u": "../" + p["url"],
                  "s": p["summary"] if len(p["summary"]) <= 180 else p["summary"][:180].rsplit(" ", 1)[0] + "…",
                  "k": " ".join(sorted(p["keywords"])),
                  "c": {"logiciels": t["software"], "notions": t["concepts"], "cours": t["courses"]}[p["kind"]]}
                 for (l, _, _), p in pages.items() if l == lang]
        write(f"{lang}/search-index.js", "window.T2WIKI_INDEX = " + json.dumps(index, ensure_ascii=False) + ";\n")
        write(f"{lang}/search.html", page_html(
            lang, root, t["search"],
            f'<h1 class="page-title">{icon("search", 28)} {t["search"]}</h1><noscript><p class="note">{t["no_js"]}</p></noscript>'
            f'<p id="count" class="meta" data-label="{t["results"]}"></p><ul id="results" class="cards"></ul>'
            f'<script src="../static/search.js" defer></script>',
            alt_url=f"{other(lang)}/search.html", **common))

    # 6. Root: language choice (French by default).
    write("index.html", """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'self'">
<title>T2Wiki — TUTODECODE</title>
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
