#!/usr/bin/env python3
"""aisec.viviai.com static builder — bilingual (zh at /, en at /en/).

Source of truth: ../checklists/core-100.md and core-100.en.md.
The site is a projection of those files. A build that does not parse exactly
100 controls across 9 domains, in every language, exits non-zero.
"""
from __future__ import annotations

import base64
import datetime
import hashlib
import html
import json
import pathlib
import re
import shutil
import sys

from content import CONTENT

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
DIST = ROOT / "dist"
BASE = "https://aisec.viviai.com"
VERSION = "0.1.2"
TODAY = datetime.date(2026, 12, 26).isoformat()
INDEXNOW_KEY = "2c42551a4bf5ed429a6fbc642d846720"

# Critical CSS rides in the document so first paint has the theme, the clip and
# the focus ring before style.css arrives. It is hashed into the CSP, so no
# 'unsafe-inline' is needed anywhere.
CRITICAL_CSS = (
    "/* Hallmark · v2.0.0 · component: page · genre: modern-minimal · theme: custom"
    " (Apple grammar) · states: 8 · contrast: pass · built: aisec-launch-gate"
    " · redesign: full · surface: absolute · posture: restrained"
    " · nav: frosted parchment bar, wordmark left, seven quiet links right"
    " · footer: three link columns under a family line"
    " · hero: stage, head over the gate sheet the product exports */"
    ":root{color-scheme:light dark}"
    "html,body{overflow-x:clip}"
    ":focus-visible{outline:2px solid var(--accent,currentColor);outline-offset:3px}"
    "a:active,button:active{opacity:.7}"
    "button[disabled]{cursor:not-allowed;opacity:.4}"
    "h1,h2,h3,h4{overflow-wrap:break-word;text-wrap:balance}"
)
CRITICAL_HASH = "sha256-" + base64.b64encode(
    hashlib.sha256(CRITICAL_CSS.encode("utf-8")).digest()
).decode("ascii")


LANGS = {
    "zh": {"prefix": "", "tag": "zh-CN", "alt": "zh-Hans", "checklist": "core-100.md", "label": "中文"},
    "en": {"prefix": "en/", "tag": "en", "alt": "en", "checklist": "core-100.en.md", "label": "EN"},
    "de": {"prefix": "de/", "tag": "de", "alt": "de", "checklist": "core-100.de.md", "label": "DE"},
}

# Structural labels that the builder needs per language. Prose lives in content.py.
UI = {
    "zh": {
        "domain": "域",
        "unit": "项",
        "specs": ["{total} 项控制", "{domains} 个域", "6 份形态专项", "10 个审计角色", "v{version}"],
        "sheet": {
            "head": "上线门禁单", "who": "审核人", "verdict": "NO-GO",
            "pass": "符合", "fail": "不符合",
            "cap": "导出的门禁单长这样。这一版两处 P0 还开着，所以结论是 NO-GO，签字栏空着。",
        },
        "sep": "，", "colon": "：", "back": "← 全部文章", "related": "相关",
        "inLanguage": "zh-CN",
        "nf": {"title": "页面不存在 | AI Launch Gate", "lede": "这个地址没有内容。", "cta": "去自评"},
    },
    "en": {
        "domain": "Domain",
        "unit": "",
        "specs": ["{total} controls", "{domains} domains", "6 verticals", "10 auditor roles", "v{version}"],
        "sheet": {
            "head": "Launch gate sheet", "who": "Reviewer", "verdict": "NO-GO",
            "pass": "Pass", "fail": "Fail",
            "cap": ("This is what the exported sheet looks like. Two P0 controls are still "
                    "open on this build, so the verdict is NO-GO and the signature line is blank."),
        },
        "sep": ", ", "colon": ": ", "back": "← All notes", "related": "Related",
        "inLanguage": "en",
        "nf": {"title": "Not found | AI Launch Gate", "lede": "This address has nothing on it.",
               "cta": "Run the assessment"},
    },
    "de": {
        "domain": "Domäne",
        "unit": "",
        "specs": ["{total} Kontrollen", "{domains} Domänen", "6 Formvarianten", "10 Auditrollen", "v{version}"],
        "sheet": {
            "head": "Launch-Gate-Blatt", "who": "Prüfer", "verdict": "NO-GO",
            "pass": "Erfüllt", "fail": "Nicht erfüllt",
            "cap": ("So sieht das exportierte Blatt aus. In diesem Stand sind noch zwei P0 offen, "
                    "das Urteil lautet deshalb NO-GO, die Unterschriftszeile bleibt leer."),
        },
        "sep": ", ", "colon": ": ", "back": "← Alle Notizen", "related": "Verwandt",
        "inLanguage": "de",
        "nf": {"title": "Nicht gefunden | AI Launch Gate", "lede": "Unter dieser Adresse liegt nichts.",
               "cta": "Zur Selbstprüfung"},
    },
}

SECTIONS = ["index", "gate", "checklist", "method", "review", "notes", "updates"]


# ---------------------------------------------------------------- text helpers
def esc(s: str) -> str:
    return html.escape(s, quote=True)


def md_inline(s: str) -> str:
    """Escape, then turn `code spans` into <code>. Escaping first means the
    source text can never inject markup."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(s))


def fix_quotes(doc: str) -> str:
    """Typographic quotes for text nodes only: tags and script bodies skipped."""
    out, pending, in_script = [], True, False
    for seg in re.split(r"(<[^>]*>)", doc):
        if seg.startswith("<"):
            low = seg.lower()
            if low.startswith("<script") or low.startswith("<style"):
                in_script = True
            elif low.startswith("</script") or low.startswith("</style"):
                in_script = False
            out.append(seg)
            continue
        if in_script or ('"' not in seg and "'" not in seg and "&quot;" not in seg):
            out.append(seg)
            continue
        seg = seg.replace('&quot;', '"')
        buf = []
        for ch in seg:
            if ch == '"':
                buf.append("\u201c" if pending else "\u201d")
                pending = not pending
            elif ch == "'":
                buf.append("\u2019")
            else:
                buf.append(ch)
        out.append("".join(buf))
    return "".join(out)


# ------------------------------------------------------------------ checklist
DOMAIN_RE = re.compile(r"^###\s*(?:域|Domain|Domäne)\s*(\d+)\s*[·\.]\s*(.+)$")


def parse_items(path: pathlib.Path):
    domains, cur = [], None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        m = DOMAIN_RE.match(line)
        if m:
            cur = {"idx": int(m.group(1)), "title": m.group(2).strip(), "items": []}
            domains.append(cur)
            continue
        if not line.startswith("|") or not cur:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5 or not re.match(r"^\d+\.\d+$", cells[0]):
            continue
        cur["items"].append(
            {"id": cells[0], "name": cells[1], "crit": cells[2], "level": cells[3], "map": cells[4]}
        )
    return domains


# ----------------------------------------------------------------------- urls
def rel_path(lang: str, key: str) -> str:
    if key.startswith("note:"):
        tail = "notes/" + key.split(":", 1)[1] + "/"
    else:
        tail = "" if key == "index" else key + "/"
    return LANGS[lang]["prefix"] + tail


def abs_url(lang: str, key: str) -> str:
    return f"{BASE}/{rel_path(lang, key)}"


def other(lang: str) -> str:
    return "en" if lang == "zh" else "zh"


# -------------------------------------------------------------------- chrome
def chrome(lang: str, key: str, title: str, desc: str, body: str, jsonld=None) -> str:
    c = CONTENT[lang]
    canonical = abs_url(lang, key)
    alts = "".join(
        f'<link rel="alternate" hreflang="{LANGS[l]["alt"]}" href="{abs_url(l, key)}">\n'
        for l in LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{abs_url("en", key)}">\n'

    navbits = []
    for k, label in c["nav"]:
        aria = ' aria-current="page"' if k == key else ""
        navbits.append(f'<a href="/{rel_path(lang, k)}"{aria}>{label}</a>')
    nav = "".join(navbits)

    peers = [l for l in LANGS if l != lang]
    pills = []
    for l in LANGS:
        label = esc(LANGS[l]["label"])
        if l == lang:
            pills.append(f'<span class="lang" aria-current="true" lang="{LANGS[l]["alt"]}">{label}</span>')
        else:
            pills.append(
                f'<a class="lang" href="/{rel_path(l, key)}" hreflang="{LANGS[l]["alt"]}" '
                f'lang="{LANGS[l]["alt"]}" title="{esc(CONTENT[l]["switch_title"])}">{label}</a>'
            )
    switch = f'<div class="langs">{"".join(pills)}</div>' 

    recent = "".join(f"<li><time>{d}</time><span>{esc(t)}</span></li>" for d, t in c["updates"][:3])

    fcols = []
    for label, items in c["footer"]["cols"]:
        lis = []
        for name, href, external in items:
            if not href:
                lis.append(f"<li><span>{esc(name)}</span></li>")
            elif external:
                lis.append(f'<li><a href="{href}" rel="noopener">{esc(name)}</a></li>')
            else:
                lis.append(f'<li><a href="{href}">{esc(name)}</a></li>')
        fcols.append(f'<div><div class="k">{esc(label)}</div><ul>{"".join(lis)}</ul></div>')
    footer_cols = "".join(fcols)
    colophon_l, colophon_r = c["footer"]["colophon"]

    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"

    return fix_quotes(f"""<!doctype html>
<html lang="{c["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{alts}<link rel="icon" href="/static/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="AI Launch Gate">
<meta property="og:locale" content="{c["html_lang"].replace("-", "_")}">
<meta property="og:locale:alternate" content="{CONTENT[peers[0]]["html_lang"].replace("-", "_")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/static/style.css">
<style>{CRITICAL_CSS}</style>
{ld}
</head>
<body>
<a class="skip" href="#main">{esc(c["skip"])}</a>
<header class="masthead"><div class="wrap">
  <a class="brand" href="/{rel_path(lang, "index")}"><span>AI Launch Gate</span><span class="sub">{esc(c["brand_sub"])}</span></a>
  <nav class="nav">{nav}</nav>
  {switch}
</div></header>
<main id="main">{body}</main>
<div class="wrap"><div class="updates">
  <div class="k">{esc(c["updates_label"])}</div>
  <ul>{recent}</ul>
</div></div>
<footer><div class="wrap">
  <div class="cols">{footer_cols}</div>
  <p class="family">{c["footer"]["family"]}</p>
  <div class="colophon">
    <span>{esc(colophon_l)}</span>
    <span>{esc(colophon_r)}</span>
  </div>
</div></footer>
</body></html>
""")


# --------------------------------------------------------------------- pages
def meta_line(items, lang: str = "zh") -> str:
    """A hairline-separated metadata row. Never a dot-separated string."""
    lis = "".join(f"<li>{esc(str(i).replace('{{VERSION}}', VERSION))}</li>" for i in items)
    return f'<ul class="meta-line">{lis}</ul>'


def specs_line(lang: str, domains, total: int) -> str:
    """One line of real metadata, hairline separated. No dots, no numeral wall."""
    parts = [t.format(total=total, domains=len(domains), version=VERSION) for t in UI[lang]["specs"]]
    lis = "".join(f"<li>{esc(p)}</li>" for p in parts)
    return f'<ul class="specs">{lis}</ul>'


def short_title(title: str) -> str:
    """Drop the framework parenthetical so the grid label stays readable."""
    return re.sub(r"\s*[（(][^（()）]*[)）]\s*$", "", title).strip() or title


def domain_list(lang: str, domains, total: int) -> str:
    unit = UI[lang]["unit"]
    lis = "".join(
        f'<li><a href="/{rel_path(lang, "checklist")}#d-{d["idx"]}">'
        f'<span class="d-name">{esc(short_title(d["title"]))}</span>'
        f'<span class="d-n">{len(d["items"])}{unit}</span></a></li>'
        for d in domains
    )
    return f'<ul class="domains">{lis}</ul>'


def build_sheet(lang: str, domains) -> str:
    """The gate sheet as a real artifact: rows are real control ids and names,
    pulled from the same checklist the rest of the site is built from."""
    by_id = {it["id"]: it for d in domains for it in d["items"]}
    picks = [("1.4", "fail"), ("2.4", "fail"), ("5.3", "pass"), ("9.2", "pass")]
    sh = UI[lang]["sheet"]
    label = {"pass": sh["pass"], "fail": sh["fail"]}
    rows = []
    for cid, state in picks:
        name = by_id[cid]["name"] if cid in by_id else cid
        rows.append(
            f'<li><span class="sid">{cid}</span>'
            f'<span class="sname">{esc(name)}</span>'
            f'<span class="st st-{state}">{label[state]}</span></li>'
        )
    head, meta = sh["head"], f"v{VERSION}"
    who, verdict, cap = sh["who"], sh["verdict"], sh["cap"]
    return f"""<figure class="sheet-wrap">
  <div class="sheet">
    <div class="sheet-head"><span class="t">{head}</span><span class="v">{meta}</span></div>
    <ul class="sheet-rows">{"".join(rows)}</ul>
    <div class="sheet-foot">
      <span class="k">{who}</span><span class="sig"></span><span class="verdict">{verdict}</span>
    </div>
  </div>
  <figcaption class="sheet-cap">{cap}</figcaption>
</figure>"""


def build_index(lang, domains, total):
    c = CONTENT[lang]
    body = c["index"]["body"]
    body = body.replace("{{TOTAL}}", str(total))
    body = body.replace("{{SHEET}}", build_sheet(lang, domains))
    body = body.replace("{{STATS}}", specs_line(lang, domains, total))
    body = body.replace("{{DOMAINS}}", domain_list(lang, domains, total))
    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "AI Launch Gate",
        "alternateName": "AI 上线门禁",
        "url": abs_url(lang, "index"),
        "inLanguage": UI[lang]["inLanguage"],
        "description": c["index"]["desc"],
    }
    return chrome(lang, "index", c["index"]["title"], c["index"]["desc"], body, jsonld)


def build_gate(lang, domains, total):
    c = CONTENT[lang]
    ui = c["gate_ui"]
    blocks = []
    for d in domains:
        rows = []
        for it in d["items"]:
            anchor = it["id"].replace(".", "-")
            rows.append(f"""<article class="item" id="c-{anchor}" data-id="{it["id"]}" data-level="{it["level"]}">
  <div class="item-head">
    <span class="id">{it["id"]}</span>
    <span class="name">{md_inline(it["name"])}</span>
    <span class="lvl lvl-{it["level"]}">{it["level"]}</span>
  </div>
  <p class="crit">{md_inline(it["crit"])} <span class="map">{esc(it["map"])}</span></p>
  <div class="seg" role="group" aria-label="{it["id"]} {ui["group_aria"]}">
    <button type="button" data-v="pass" aria-pressed="false">{ui["pass"]}</button>
    <button type="button" data-v="fail" aria-pressed="false">{ui["fail"]}</button>
    <button type="button" data-v="na" aria-pressed="false">{ui["na"]}</button>
  </div>
  <input class="note-input" type="text" placeholder="{ui["evidence"]}" aria-label="{it["id"]} {ui["evidence"]}">
</article>""")
        blocks.append(f"""<div class="domain" id="d-{d["idx"]}">
  <header><span class="idx">{UI[lang]["domain"]} {d["idx"]:02d}</span><h2>{esc(d["title"])}</h2></header>
  {"".join(rows)}
</div>""")

    body = f"""<div class="wrap">
<div class="u-head-pad">
  {meta_line(c["gate"]["meta"])}
  <h1>{c["gate"]["h1"].replace("{{TOTAL}}", str(total))}</h1>
  <p class="lede">{c["gate"]["lede"]}</p>
</div>
<div class="gate-bar">
  <span class="verdict pending">{ui["start"]}</span>
  <span class="u-count">0 / {total}</span>
  <progress class="bar" max="100" value="0"></progress>
  <button class="btn ghost small" type="button" data-action="export">{ui["export"]}</button>
  <button class="btn ghost small" type="button" data-action="reset">{ui["reset"]}</button>
</div>
{"".join(blocks)}
</div>
<script src="/static/gate.js" defer></script>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "AI Launch Gate assessment",
        "applicationCategory": "SecurityApplication",
        "operatingSystem": "Web",
        "url": abs_url(lang, "gate"),
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "description": c["gate"]["desc"],
    }
    return chrome(lang, "gate", c["gate"]["title"], c["gate"]["desc"], body, jsonld)


def build_checklist(lang, domains):
    c = CONTENT[lang]
    ui = c["gate_ui"]
    secs = []
    for d in domains:
        rows = "".join(
            f'<tr><td class="id"><a href="/{rel_path(lang, "gate")}#c-{it["id"].replace(".", "-")}">{it["id"]}</a></td>'
            f'<td>{md_inline(it["name"])}</td><td>{md_inline(it["crit"])}</td>'
            f'<td class="lvl lvl-{it["level"]}">{it["level"]}</td><td class="id">{esc(it["map"])}</td></tr>'
            for it in d["items"]
        )
        secs.append(f"""<div class="domain" id="d-{d["idx"]}">
  <header><span class="idx">{UI[lang]["domain"]} {d["idx"]:02d}</span><h2>{esc(d["title"])}</h2></header>
  <div class="table-scroll"><table><thead><tr><th>{ui["col_id"]}</th><th>{ui["col_control"]}</th><th>{ui["col_crit"]}</th><th>{ui["col_level"]}</th><th>{ui["col_map"]}</th></tr></thead>
  <tbody>{rows}</tbody></table></div>
</div>""")
    body = f"""<div class="wrap">
<div class="u-head-pad">
  {meta_line(c["checklist"]["meta"])}
  <h1>{c["checklist"]["h1"]}</h1>
  <p class="lede">{c["checklist"]["lede"]}</p>
  <p><a class="btn" href="/{rel_path(lang, "gate")}">{c["checklist"]["cta"]}</a></p>
</div>
{"".join(secs)}
</div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": c["checklist"]["h1"],
        "inLanguage": UI[lang]["inLanguage"],
        "url": abs_url(lang, "checklist"),
        "datePublished": TODAY,
        "dateModified": TODAY,
        "author": {"@type": "Organization", "name": "AI Launch Gate"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
    }
    return chrome(lang, "checklist", c["checklist"]["title"], c["checklist"]["desc"], body, jsonld)


def build_method(lang):
    c = CONTENT[lang]
    body = f"""<div class="wrap"><div class="prose">
<div class="u-prose-pad"><h1>{c["method"]["h1"]}</h1></div>
{c["method"]["body"]}
<p class="u-mt-7"><a class="btn" href="/{rel_path(lang, "gate")}">{"开始自评" if lang == "zh" else "Run the assessment"}</a>
<a class="btn ghost" href="/{rel_path(lang, "checklist")}">{"看 100 项" if lang == "zh" else "See the 100 controls"}</a></p>
</div></div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": c["method"]["h1"],
        "inLanguage": UI[lang]["inLanguage"],
        "url": abs_url(lang, "method"),
        "datePublished": TODAY,
        "dateModified": TODAY,
        "author": {"@type": "Organization", "name": "AI Launch Gate"},
    }
    return chrome(lang, "method", c["method"]["title"], c["method"]["desc"], body, jsonld)


def build_notes_index(lang):
    c = CONTENT[lang]
    cards = []
    for slug, n in c["notes"].items():
        cards.append(f"""<li><a href="/{rel_path(lang, "note:" + slug)}"><strong>{esc(n["h1"])}</strong></a>
<span class="u-meta">{n["date"]}{UI[lang]["sep"]}{n["read"]}</span>
<span class="note-desc">{esc(n["desc"])}</span></li>""")
    body = f"""<div class="wrap">
<div class="u-head-pad">
  <h1>{c["notes_index"]["h1"]}</h1>
  <p class="lede u-body">{c["notes_index"]["lede"]}</p>
</div>
<ul class="note-list note-list-lg">{"".join(cards)}</ul>
</div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": c["notes_index"]["h1"],
        "url": abs_url(lang, "notes"),
        "inLanguage": UI[lang]["inLanguage"],
    }
    return chrome(lang, "notes", c["notes_index"]["title"], c["notes_index"]["desc"], body, jsonld)


def build_note(lang, slug):
    c = CONTENT[lang]
    n = c["notes"][slug]
    back = UI[lang]["back"]
    related = [s for s in c["notes"] if s != slug][:2]
    rel_items = "".join(
        f'<li><a href="/{rel_path(lang, "note:" + s)}">{esc(c["notes"][s]["h1"])}</a></li>' for s in related
    )
    body = f"""<div class="wrap"><div class="prose">
<p class="crumb"><a href="/{rel_path(lang, "notes")}">{back}</a></p>
{meta_line([n["date"], n["read"]])}
<h1>{esc(n["h1"])}</h1>
{n["body"]}
<div class="note-foot">
  <div class="k">{UI[lang]["related"]}</div>
  <ul>{rel_items}</ul>
</div>
</div></div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": n["h1"],
        "description": n["desc"],
        "inLanguage": UI[lang]["inLanguage"],
        "url": abs_url(lang, "note:" + slug),
        "datePublished": n["date"],
        "dateModified": n["date"],
        "author": {"@type": "Organization", "name": "AI Launch Gate"},
        "isPartOf": {"@type": "WebSite", "name": "AI Launch Gate", "url": BASE + "/"},
    }
    return chrome(lang, "note:" + slug, f'{n["title"]} | AI Launch Gate', n["desc"], body, jsonld)


def build_review(lang):
    c = CONTENT[lang]
    r = c["review"]
    body = f'''<div class="wrap"><div class="prose">
<div class="u-prose-pad"><h1>{esc(r["h1"])}</h1></div>
{r["body"]}
</div></div>'''
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": r["h1"],
        "serviceType": "AI pre-launch security review",
        "url": abs_url(lang, "review"),
        "inLanguage": UI[lang]["inLanguage"],
        "provider": {"@type": "Organization", "name": "AI Launch Gate", "url": BASE + "/"},
        "areaServed": "Worldwide",
    }
    return chrome(lang, "review", r["title"], r["desc"], body, jsonld)


def build_updates(lang):
    c = CONTENT[lang]
    u = c["updates_page"]
    rows = "".join(f"<li><time>{d}</time><span>{esc(t)}</span></li>" for d, t in c["updates"])
    how = "".join(
        f"<li><strong>{k}</strong>{UI[lang]['colon']}{v}</li>"
        for k, v in u["how"]
    )
    body = f"""<div class="wrap"><div class="prose">
<div class="u-prose-pad"><h1>{u["h1"]}</h1>
<p class="u-ink2">{u["lede"].replace("{{VERSION}}", VERSION)}</p></div>
<h2>{u["version_h"].replace("{{VERSION}}", VERSION).replace("{{TODAY}}", TODAY)}</h2>
<ul class="plain">{rows}</ul>
<h2>{u["how_h"]}</h2>
<ul>{how}</ul>
<p>{u["note"]}</p>
</div></div>"""
    return chrome(lang, "updates", u["title"], u["desc"], body)


# ------------------------------------------------------------------ infra
def write(path: str, content: str):
    p = DIST / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def main():
    data = {}
    for lang, cfg in LANGS.items():
        domains = parse_items(REPO / "checklists" / cfg["checklist"])
        total = sum(len(d["items"]) for d in domains)
        if total != 100:
            sys.exit(f"FATAL[{lang}]: parsed {total} controls, expected 100")
        if len(domains) != 9:
            sys.exit(f"FATAL[{lang}]: parsed {len(domains)} domains, expected 9")
        data[lang] = (domains, total)

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    for lang in LANGS:
        domains, total = data[lang]
        pre = LANGS[lang]["prefix"]
        write(f"{pre}index.html", build_index(lang, domains, total))
        write(f"{pre}gate/index.html", build_gate(lang, domains, total))
        write(f"{pre}checklist/index.html", build_checklist(lang, domains))
        write(f"{pre}method/index.html", build_method(lang))
        write(f"{pre}review/index.html", build_review(lang))
        write(f"{pre}notes/index.html", build_notes_index(lang))
        for slug in CONTENT[lang]["notes"]:
            write(f"{pre}notes/{slug}/index.html", build_note(lang, slug))
        write(f"{pre}updates/index.html", build_updates(lang))

    shutil.copytree(ROOT / "static", DIST / "static")

    keys = SECTIONS + ["note:" + s for s in CONTENT["zh"]["notes"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key in keys:
        for lang in LANGS:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{LANGS[l]["alt"]}" href="{abs_url(l, key)}"/>'
                for l in LANGS
            )
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("en", key)}"/>'
            sm.append(f"  <url>\n    <loc>{abs_url(lang, key)}</loc>{alts}\n"
                      f"    <lastmod>{TODAY}</lastmod>\n  </url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

    write("llms.txt", f"""# AI Launch Gate

> Pre-launch review for AI products: 100 decidable controls across 9 domains,
> 9 auditor roles, 2 playbooks, a GO/NO-GO sign-off sheet. Defensive only — no
> exploits, no PoCs. English under /en/, Chinese at the root.

## English
- [Overview]({BASE}/en/): why evals do not answer "can we ship"
- [Assessment]({BASE}/en/gate/): score all 100 controls in the browser, export Markdown
- [Controls]({BASE}/en/checklist/): the full list with severity and framework mapping
- [Method]({BASE}/en/method/): two gates (pre-build, pre-launch); configured is not verified
- [Launch review]({BASE}/en/review/): run the gate on a real release with people, not just the sheet
- [Notes]({BASE}/en/notes/): two gates, three false passes, evals versus gate
- [Changelog]({BASE}/en/updates/)

## 中文
- [概览]({BASE}/)\n- [在线自评]({BASE}/gate/)\n- [100 项]({BASE}/checklist/)
- [方法论]({BASE}/method/)\n- [上线评审]({BASE}/review/)\n- [文章]({BASE}/notes/)\n- [更新]({BASE}/updates/)

## Deutsch
- [Überblick]({BASE}/de/): warum Evals die Frage „können wir ausliefern" nicht beantworten
- [Selbstprüfung]({BASE}/de/gate/): alle 100 Kontrollen im Browser bewerten, Markdown exportieren
- [Kontrollen]({BASE}/de/checklist/): die vollständige Liste mit Stufe und Framework-Zuordnung
- [Methode]({BASE}/de/method/): zwei Gates (vor dem Bau, vor dem Launch), konfiguriert ist nicht geprüft
- [Launch-Review]({BASE}/de/review/): das Gate an einem echten Release mit Menschen laufen lassen
- [Notizen]({BASE}/de/notes/): zwei Gates, drei falsche Häkchen, Evals gegen Gate
- [Änderungen]({BASE}/de/updates/)

## Source
Repository: https://github.com/seo-seo/aisec-launch-gate

## License
Controls and prose: CC BY 4.0. Code and rules: Apache-2.0.
""")

    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)

    write("_headers", f"""/*
  Content-Security-Policy: default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self' '{CRITICAL_HASH}'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://cloudflareinsights.com; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY

/static/*
  Cache-Control: public, max-age=31536000, immutable
""")

    for lang in LANGS:
        pre = LANGS[lang]["prefix"]
        nf = UI[lang]["nf"]
        write(f"{pre}404.html", chrome(
            lang, "404", nf["title"], "",
            '<div class="wrap u-pad-y-lg"><h1>404</h1>'
            f'<p class="lede">{esc(nf["lede"])}</p>'
            f'<p><a class="btn" href="/{rel_path(lang, "gate")}">{esc(nf["cta"])}</a></p></div>'))

    print(json.dumps({"langs": list(LANGS), "items": data["zh"][1], "domains": len(data["zh"][0])},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
