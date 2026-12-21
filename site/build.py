#!/usr/bin/env python3
"""aisec.viviai.com static builder.

Source of truth: ../checklists/core-100.md (parsed) + this file (copy + layout).
No framework, no CDN, no webfont. Output: dist/.

Gate: a build that fails to parse 100 items, or that loses a domain, exits non-zero.
"""
from __future__ import annotations

import datetime
import html
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT.parent / "checklists" / "core-100.md"
DIST = ROOT / "dist"
BASE = "https://aisec.viviai.com"
VERSION = "0.1.0"
TODAY = datetime.date(2026, 12, 21).isoformat()

UPDATES = [
    ("2026-12-21", "v0.1.0 发布：100 项控制、9 个审计角色、2 套 Playbook、门禁签字单"),
    ("2026-12-21", "在线自评上线：100 项可勾选，结论实时计算，可导出 Markdown 报告"),
    ("2026-12-21", "品类说明发布：为什么是门禁，不是清单"),
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def md_inline(s: str) -> str:
    """Escape, then turn `code spans` into <code>. Escaped first so the source
    text can never inject markup."""
    out = esc(s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", out)


def fix_quotes(doc: str) -> str:
    """Convert paired ASCII quotes in text nodes to typographic quotes.

    HTML attributes are inside tags and are left untouched; inline <script>
    bodies are skipped so JSON-LD stays valid.
    """
    out = []
    pending = True
    in_script = False
    for seg in re.split(r"(<[^>]*>)", doc):
        if seg.startswith("<"):
            low = seg.lower()
            if low.startswith("<script") or low.startswith("<style"):
                in_script = True
            elif low.startswith("</script") or low.startswith("</style"):
                in_script = False
            out.append(seg)
            continue
        if in_script or '"' not in seg:
            out.append(seg)
            continue
        buf = []
        for ch in seg:
            if ch == '"':
                buf.append("\u201c" if pending else "\u201d")
                pending = not pending
            else:
                buf.append(ch)
        out.append("".join(buf))
    return "".join(out)


def parse_items():
    domains: list[dict] = []
    cur = None
    for raw in SRC.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        m = re.match(r"^###\s*域\s*(\d+)\s*[·\.]\s*(.+)$", line)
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


def page(title, desc, slug, body, extra_head="", jsonld=None):
    canonical = f"{BASE}/{slug}"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    nav = [("/", "概览"), ("/gate/", "在线自评"), ("/checklist/", "100 项"), ("/method/", "方法论"), ("/updates/", "更新")]
    cur = "/" + slug
    navhtml = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == cur else ""}>{esc(t)}</a>' for u, t in nav
    )
    recent = "".join(
        f"<li><time>{d}</time><span>{esc(t)}</span></li>" for d, t in UPDATES[:3]
    )
    return fix_quotes(f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="AI Launch Gate">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/static/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/static/style.css">
{extra_head}
{ld}
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
<header class="masthead"><div class="wrap">
  <a class="brand" href="/"><span class="mark">GATE</span><span>AI Launch Gate</span><span class="sub">上线门禁</span></a>
  <nav class="nav">{navhtml}</nav>
</div></header>
<main id="main">{body}</main>
<div class="wrap"><div class="updates">
  <span class="k">最近更新</span>
  <ul>{recent}</ul>
</div></div>
<footer><div class="wrap">
  <div class="cols">
    <div><div class="k">产品</div><ul>
      <li><a href="/gate/">在线自评</a></li><li><a href="/checklist/">100 项控制</a></li>
      <li><a href="/method/">方法论</a></li></ul></div>
    <div><div class="k">资料</div><ul>
      <li><a href="/updates/">更新记录</a></li>
      <li><a href="https://github.com/seo-seo/aisec-launch-gate" rel="noopener">开源仓库</a></li>
      <li><a href="/llms.txt">llms.txt</a></li></ul></div>
    <div><div class="k">声明</div><ul>
      <li>只做防御性评审</li><li>不提供 exploit / PoC</li>
      <li>清单 CC BY 4.0</li></ul></div>
    <div><div class="k">版本</div><ul>
      <li>清单 v{VERSION}</li><li>更新于 {TODAY}</li></ul></div>
  </div>
  <div class="colophon">
    <span>AI Launch Gate · aisec.viviai.com</span>
    <span>100 项 · 9 域 · 6 专项</span>
  </div>
</div></footer>
</body></html>
""")


def build_index(domains, total):
    stats = f"""<div class="wrap"><div class="strip">
  <div><span class="n">{total}</span><span class="k">控制项</span></div>
  <div><span class="n">{len(domains)}</span><span class="k">检查域</span></div>
  <div><span class="n">6</span><span class="k">形态专项</span></div>
  <div><span class="n">10</span><span class="k">审计角色</span></div>
</div></div>"""
    doms = "".join(
        f'<li><strong>域 {d["idx"]} · {esc(d["title"])}</strong>'
        f'<span class="u-meta">{len(d["items"])} 项</span></li>'
        for d in domains
    )
    body = f"""
<div class="hero"><div class="wrap">
  <div class="eyebrow">Pre-launch review · 发布前评审</div>
  <h1>AI 功能上线时只有一份评测分数，<br>没有人签字。</h1>
  <p class="lede">这是一张签字单。100 项可判定控制、9 个审计角色、两道门 —— 让"能不能发"变成一个有人负责、有证据、可复跑的决定。</p>
  <div class="cta-row">
    <a class="btn" href="/gate/">开始自评（不用登录）</a>
    <a class="btn ghost" href="/checklist/">先看 100 项</a>
  </div>
</div></div>
{stats}
<section><div class="wrap">
  <div class="grid-2">
    <div>
      <h2 class="u-flush-top">评测回答"模型好不好"，<br>回答不了"周四能不能发"</h2>
      <p>每个 AI 团队现在都有评测集。但几乎没有一个团队能回答审计员那句话：<strong>这个版本是谁批准上线的，依据哪份清单，证据在哪？</strong></p>
      <p>评测管模型表现，扫描器管已知攻击，网关管单条请求。中间那层"决定"没有人负责 —— 于是功能靠感觉加一块看板上线，缺口在事故复盘时才出现。</p>
    </div>
    <div>
      <h2 class="u-flush-top">门禁要成立，需要三样东西</h2>
      <ol class="steps">
        <li><strong>可判定的控制集</strong>不是"应该考虑提示注入"，而是能回答 是/否 的具体条件。</li>
        <li><strong>有名字的责任人</strong>没有签字的通过，不算通过。</li>
        <li><strong>与版本绑定的时效</strong>换模型、改提示词、加工具，门禁即失效。</li>
      </ol>
    </div>
  </div>
</section>
<section><div class="wrap">
  <h2>一次门禁怎么走</h2>
  <div class="grid-3">
    <div class="card"><h3>1 · 声明形态</h3><p>有工具调用？MCP？RAG？记忆？多租户？答案决定用哪份清单。</p></div>
    <div class="card"><h3>2 · 画数据流</h3><p>输入 → 模型 → 工具 → 落点。每个节点标身份、权限、默认配置、是否人审。</p></div>
    <div class="card"><h3>3 · 逐项判定</h3><p>每项填 符合 / 不符合 / 不适用，附证据。配置了不等于验证过。</p></div>
    <div class="card"><h3>4 · 定级</h3><p>任一 P0 开着即 NO-GO；P0/P1 全关、P2 有主有日期才是 GO。</p></div>
    <div class="card"><h3>5 · 签字留档</h3><p>门禁单跟着版本走，写清谁签的、还开着什么。</p></div>
    <div class="card"><h3>6 · 变了就重跑</h3><p>门禁覆盖一个版本，不覆盖一个产品。</p></div>
  </div>
</section>
<section><div class="wrap">
  <h2>九个域，{total} 项</h2>
  <ul class="u-domains">
    {doms}
  </ul>
  <p class="u-mt-5"><a href="/checklist/">→ 看完整清单</a> · <a href="/gate/">→ 直接开始自评</a></p>
</div></section>
<section><div class="wrap">
  <h2>它不是扫描器，也不是合规证书</h2>
  <div class="grid-2">
    <div>
      <p><strong>不替代</strong> promptfoo、garak、PyRIT 或 SAST。有些控制项直接假设你在跑，然后问你怎么处理结果。</p>
      <p><strong>不声称</strong>符合任何法规。过门禁不等于合规。</p>
    </div>
    <div>
      <p><strong>不做攻击。</strong>只做防御评审，不输出 exploit、PoC、绕过方法。发现用"组件 + 后果"描述，不给复现步骤。</p>
      <p><strong>对照标准</strong>：OWASP LLM Top 10 2025/2026、Agentic ASI、MCP 安全指引、MITRE ATLAS、NIST AI RMF。</p>
    </div>
  </div>
</div></section>
"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "AI Launch Gate",
        "alternateName": "AI 上线门禁",
        "url": BASE + "/",
        "inLanguage": "zh-CN",
        "description": "AI 功能发布前的结构化评审：100 项控制、9 个审计角色、GO/NO-GO 签字单。",
    }
    return page(
        "AI Launch Gate · AI 上线门禁：发布前必过的 100 项评审",
        "AI 功能上线前没人签字？用 100 项可判定控制、9 个审计角色与 GO/NO-GO 门禁单，把“能不能发”变成有人负责的决定。免费在线自评，不用登录。",
        "",
        body,
        jsonld=jsonld,
    )


def build_gate(domains, total):
    blocks = []
    for d in domains:
        rows = []
        for it in d["items"]:
            rows.append(f"""<article class="item" id="c-{it['id'].replace('.', '-')}" data-id="{it['id']}" data-level="{it['level']}">
  <div class="item-head">
    <span class="id">{it['id']}</span>
    <span class="name">{md_inline(it['name'])}</span>
    <span class="lvl lvl-{it['level']}">{it['level']}</span>
  </div>
  <p class="crit">{md_inline(it['crit'])} <span class="map">· {esc(it['map'])}</span></p>
  <div class="seg" role="group" aria-label="{it['id']} 判定">
    <button type="button" data-v="pass" aria-pressed="false">符合</button>
    <button type="button" data-v="fail" aria-pressed="false">不符合</button>
    <button type="button" data-v="na" aria-pressed="false">不适用</button>
  </div>
  <input class="note-input" type="text" placeholder="证据：文件:行 / 测试名 / 日志引用" aria-label="{it['id']} 证据">
</article>""")
        blocks.append(f"""<div class="domain">
  <header><span class="idx">DOMAIN {d['idx']:02d}</span><h2>{esc(d['title'])}</h2></header>
  {''.join(rows)}
</div>""")
    body = f"""<div class="wrap">
<div class="u-head-pad">
  <div class="eyebrow">Self-assessment · 在线自评</div>
  <h1 class="u-h2">100 项门禁自评</h1>
  <p class="lede u-body">全部在本地完成：不用登录、不发请求、不存服务器。结论实时计算，可导出 Markdown 报告贴进你自己的门禁单。</p>
  <div class="gate-bar">
    <span class="verdict pending">未开始</span>
    <span class="count u-count">0 / {total}</span>
    <div class="bar-track"><div class="bar-fill"></div></div>
    <button class="btn ghost" type="button" data-action="export">导出报告</button>
    <button class="btn ghost" type="button" data-action="reset">清空</button>
  </div>
</div>
{''.join(blocks)}
</div>
<script src="/static/gate.js" defer></script>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "AI Launch Gate — 自评工具",
        "applicationCategory": "SecurityApplication",
        "operatingSystem": "Web",
        "url": BASE + "/gate/",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CNY"},
        "description": "100 项控制的上线前自评工具，结论实时计算，报告可导出，数据不离开浏览器。",
    }
    return page(
        "在线自评：AI 上线门禁 100 项 · 免登录",
        "逐项勾选 100 项 AI 上线控制，实时算出 GO/NO-GO，导出 Markdown 门禁报告。全部在浏览器本地完成，不用登录、不上传数据。",
        "gate/",
        body,
        jsonld=jsonld,
    )


def build_checklist(domains):
    secs = []
    for d in domains:
        rows = "".join(
            f'<tr><td class="id"><a href="/gate/#c-{it["id"].replace(".", "-")}">{it["id"]}</a></td>'
            f'<td>{md_inline(it["name"])}</td><td>{md_inline(it["crit"])}</td>'
            f'<td class="lvl lvl-{it["level"]}">{it["level"]}</td><td class="id">{esc(it["map"])}</td></tr>'
            for it in d["items"]
        )
        secs.append(f"""<div class="domain">
  <header><span class="idx">DOMAIN {d['idx']:02d}</span><h2>{esc(d['title'])}</h2></header>
  <table><thead><tr><th>编号</th><th>检查项</th><th>判定标准（符合=）</th><th>级别</th><th>框架</th></tr></thead>
  <tbody>{rows}</tbody></table>
</div>""")
    body = f"""<div class="wrap">
<div class="u-head-pad">
  <div class="eyebrow">Reference · 清单</div>
  <h1 class="u-h2">100 项核心控制</h1>
  <p class="lede u-body">9 个域，每项带默认定级与框架映射。点编号跳到在线自评的对应项；整份清单以 CC BY 4.0 发布，可以抄进你自己的仓库。</p>
  <p><a class="btn" href="/gate/">开始逐项自评</a></p>
</div>
{''.join(secs)}
</div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": "AI 上线门禁 100 项核心控制",
        "inLanguage": "zh-CN",
        "url": BASE + "/checklist/",
        "datePublished": TODAY,
        "dateModified": TODAY,
        "author": {"@type": "Organization", "name": "AI Launch Gate"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
    }
    return page(
        "100 项 AI 上线控制清单（9 域 · 带定级与框架映射）",
        "9 个域 100 项 AI 上线前必查控制：提示注入、智能体与工具权限、记忆/RAG、MCP、供应链、应用与输出、消耗、可观测、评估。每项带 P0–P3 定级与 OWASP/NIST 映射。",
        "checklist/",
        body,
        jsonld=jsonld,
    )


def build_method():
    body = """<div class="wrap"><div class="prose">
<div class="u-prose-pad"><div class="eyebrow">Method · 方法论</div>
<h1 class="u-h2">为什么是门禁，不是清单</h1></div>

<h2>一、缺的不是清单，是决定</h2>
<p>2024 到 2026，AI 团队补齐了两样东西：评测和防护。评测回答「模型在这个任务上好不好」，防护回答「这条输入要不要拦」。</p>
<p>中间还差一层：从「模型表现可以」到「这个功能可以面向客户」，那个决定是谁做的、依据什么、留下了什么。</p>
<blockquote>这不是方法论缺失，是产物缺失。团队可以跑完三千条评测、接上防火墙，然后仍然没有一份文件能回答：谁批准这个版本上线？</blockquote>

<h2>二、两道门，不是一道</h2>
<p>有观点认为「把安全评审当成一道上线门禁，那时候已经太晚」—— 这个批评是对的，只有一道门的时候。</p>
<p>所以这里有两道：</p>
<ul>
  <li><strong>门 A（立项前）</strong>：在 PRD 冻结前跑。问的是「这个形态本身有没有我们设计不掉的风险」。改设计的成本在这里最低。</li>
  <li><strong>门 B（上线前）</strong>：在发布前跑。问的是「这一版有没有证据」。答不上证据的，不是「带着风险上线」，是把那个能力先关掉。</li>
</ul>
<p>两道门共用同一份控制集，差别在时机与宽容度。只做 B 的团队，会在 B 上发现本该在 A 解决的设计问题，然后被迫在工期和风险之间二选一。</p>

<h2>三、为什么"配置了"不算通过</h2>
<p>最常见的假通过有三种：</p>
<ul>
  <li>把「测试里模型拒绝了」当成控制。那不是控制，那是一次采样。</li>
  <li>把「评测分数高」当成安全信号。评测集里没有攻击者。</li>
  <li>把「已经审核过」当成长期有效。批准的是那个配置，不是这个产品。</li>
</ul>
<p>所以每一项都要落到证据：代码位置、可复现测试、运行日志，或者一个具名的人。</p>

<h2>四、与标准的关系</h2>
<p>OWASP LLM Top 10、Agentic ASI、MCP 安全指引、MITRE ATLAS、NIST AI RMF 解决的是「有哪些风险类别」。门禁解决标准留给你的那一部分：<strong>谁查、什么时候查、看什么证据、谁签字</strong>。</p>
<p>要读标准就读标准；要星期四发版，用这个。</p>

<h2>五、它自己会往前走</h2>
<p>清单背后是一条每日漏洞情报流水线：每个公开的 AI / Agent / MCP 事件被抽象成模式（入口、权限、默认配置、信任边界、数据流），对照清单判断是「已有控制覆盖」还是「需要新增一项」。新增项需要第二个独立来源才能进编号表，以免把一次性事件固化成规则。</p>

<p class="u-mt-7"><a class="btn" href="/gate/">开始自评</a> <a class="btn ghost" href="/checklist/">看 100 项</a></p>
</div></div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "为什么是门禁，不是清单",
        "inLanguage": "zh-CN",
        "url": BASE + "/method/",
        "datePublished": TODAY,
        "dateModified": TODAY,
        "author": {"@type": "Organization", "name": "AI Launch Gate"},
    }
    return page(
        "为什么是门禁，不是清单 · AI Launch Gate 方法论",
        "AI 团队缺的不是又一份安全清单，而是一个有人签字、有证据、可复跑的上线决定。解释两道门的时机差别，以及为什么“配置了”不算通过。",
        "method/",
        body,
        jsonld=jsonld,
    )


def build_updates():
    rows = "".join(f"<li><time>{d}</time><span>{esc(t)}</span></li>" for d, t in UPDATES)
    body = f"""<div class="wrap"><div class="prose">
<div class="u-prose-pad"><div class="eyebrow">Changelog · 更新记录</div>
<h1 class="u-h2">更新记录</h1>
<p class="u-ink2">清单与控制项每次改动都留痕。引用时请带上版本号，例如「依据 v{VERSION}」。</p></div>
<h2>v{VERSION} · {TODAY}</h2>
<ul>{rows}</ul>
<h2>怎么读版本号</h2>
<ul>
  <li><strong>主版本</strong>：域的增加或合并，编号重排</li>
  <li><strong>次版本</strong>：在既有域内新增控制项</li>
  <li><strong>修订</strong>：措辞、映射、错字</li>
</ul>
<p>新增控制项永不打乱既有编号 —— 外部文件会引用它们。</p>
</div></div>"""
    return page(
        "更新记录 · AI Launch Gate",
        "AI 上线门禁的版本与变更记录。清单每次改动留痕，引用时带上版本号。",
        "updates/",
        body,
    )


def write(path: str, content: str):
    p = DIST / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def main():
    domains = parse_items()
    total = sum(len(d["items"]) for d in domains)
    if total != 100:
        sys.exit(f"FATAL: parsed {total} items, expected 100")
    if len(domains) != 9:
        sys.exit(f"FATAL: parsed {len(domains)} domains, expected 9")

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    write("index.html", build_index(domains, total))
    write("gate/index.html", build_gate(domains, total))
    write("checklist/index.html", build_checklist(domains))
    write("method/index.html", build_method())
    write("updates/index.html", build_updates())

    shutil.copytree(ROOT / "static", DIST / "static")

    urls = ["/", "/gate/", "/checklist/", "/method/", "/updates/"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))

    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

    write("llms.txt", f"""# AI Launch Gate

> Pre-launch review system for AI features: {total} checkable controls across {len(domains)} domains,
> 9 auditor roles, 2 playbooks, a GO/NO-GO sign-off sheet. Defensive only.

- [Home]({BASE}/): what a launch gate is and why evals are not enough
- [Self-assessment]({BASE}/gate/): run the {total} controls in-browser, export a Markdown report
- [Controls]({BASE}/checklist/): the full list with severity and framework mapping
- [Method]({BASE}/method/): two gates (pre-build, pre-launch) and why "configured" is not "verified"
- [Changelog]({BASE}/updates/): version history

## License
Controls and prose: CC BY 4.0. Code and rules: Apache-2.0.
""")

    write("404.html", page("页面不存在 · AI Launch Gate", "该页面不存在。", "404",
                           '<div class="wrap u-pad-y-lg"><h1>404</h1>'
                           '<p class="lede">这个地址没有内容。</p>'
                           '<p><a class="btn" href="/gate/">去自评</a></p></div>'))

    write("_headers", """/*
  Content-Security-Policy: default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://cloudflareinsights.com; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY

/static/*
  Cache-Control: public, max-age=31536000, immutable
""")

    print(json.dumps({"items": total, "domains": len(domains), "pages": len(urls) + 2}, ensure_ascii=False))


if __name__ == "__main__":
    main()