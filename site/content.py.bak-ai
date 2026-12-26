# -*- coding: utf-8 -*-
"""Copy for aisec.viviai.com, one entry per language.

Bodies are plain HTML with two placeholders filled by build.py:
  {{TOTAL}}   number of controls
  {{STATS}}   the four-number strip
  {{DOMAINS}} the domain index list
  {{VERSION}} / {{TODAY}}
Links are written per language so nothing has to be rewritten at build time.
"""

ZH = {
    "html_lang": "zh-CN",
    "hreflang": "zh-Hans",
    "switch_label": "EN",
    "switch_title": "English",
    "brand_sub": "上线门禁",
    "skip": "跳到正文",
    "nav": [
        ("index", "概览"),
        ("gate", "在线自评"),
        ("checklist", "100 项"),
        ("method", "方法论"),
        ("notes", "文章"),
        ("updates", "更新"),
    ],
    "gate_ui": {
        "pass": "符合",
        "fail": "不符合",
        "na": "不适用",
        "evidence": "证据：文件:行 / 测试名 / 日志引用",
        "export": "导出报告",
        "reset": "清空",
        "group_aria": "判定",
        "col_id": "编号",
        "col_control": "检查项",
        "col_crit": "判定标准（符合=）",
        "col_level": "级别",
        "col_map": "框架",
    },
    "updates": [
        ("2026-12-24", "英文版上线：100 项控制全量英译，/en/ 与中文站互挂 hreflang"),
        ("2026-12-24", "新增三篇文章：两道门、配置不等于验证、评测回答不了周四"),
        ("2026-12-24", "页脚加上 viviai 主站与家族站点回链"),
        ("2026-12-21", "v0.1.0 发布：100 项控制、9 个审计角色、2 套 Playbook、门禁签字单"),
        ("2026-12-21", "在线自评上线：100 项可勾选，结论实时计算，可导出 Markdown 报告"),
    ],
    "index": {
        "title": "AI Launch Gate · AI 上线门禁：发布前必过的 100 项评审",
        "desc": "AI 功能上线前没人签字？用 100 项可判定控制、9 个审计角色与 GO/NO-GO 门禁单，把“能不能发”变成有人负责的决定。免费在线自评，不用登录。",
        "body": """<div class="hero"><div class="wrap">
  <div class="eyebrow">PRE-LAUNCH REVIEW · 发布前评审</div>
  <h1>AI 功能上线时只有一份评测分数，<br>没有人签字。</h1>
  <p class="lede">这是一张签字单。{{TOTAL}} 项可判定控制、9 个审计角色、两道门 —— 让“能不能发”变成一个有人负责、有证据、可复跑的决定。</p>
  <div class="cta-row">
    <a class="btn" href="/gate/">开始自评（不用登录）</a>
    <a class="btn ghost" href="/checklist/">先看 100 项</a>
  </div>
</div></div>
{{STATS}}
<section><div class="wrap">
  <div class="grid-2">
    <div>
      <h2 class="u-flush-top">评测回答“模型好不好”，<br>回答不了“周四能不能发”</h2>
      <p>每个 AI 团队现在都有评测集。但几乎没有团队能回答审计员那句话：<strong>这个版本是谁批准上线的，依据哪份清单，证据在哪？</strong></p>
      <p>评测管模型表现，扫描器管已知攻击，网关管单条请求。中间那层“决定”没有人负责 —— 于是功能靠感觉加一块看板上线，缺口在事故复盘时才出现。</p>
      <p><a href="/notes/evals-dont-answer-thursday/">→ 这四个东西的分工，我写在文章里</a></p>
    </div>
    <div>
      <h2 class="u-flush-top">门禁要成立，需要三样东西</h2>
      <ol class="steps">
        <li><strong>可判定的控制集</strong>不是“应该考虑提示注入”，而是能回答 是/否 的具体条件。</li>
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
  <h2>九个域，{{TOTAL}} 项</h2>
  {{DOMAINS}}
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
      <p><strong>不做攻击。</strong>只做防御评审，不输出 exploit、PoC、绕过方法。发现用“组件 + 后果”描述，不给复现步骤。</p>
      <p><strong>对照标准</strong>：OWASP LLM Top 10 2025/2026、Agentic ASI、MCP 安全指引、MITRE ATLAS、NIST AI RMF。</p>
    </div>
  </div>
</div></section>
<section><div class="wrap">
  <h2>最新文章</h2>
  <ul class="note-list">
    <li><a href="/notes/two-gates/">上线门禁太晚了 —— 除非你有两道</a><span class="u-meta">2026-12-24 · 6 分钟</span></li>
    <li><a href="/notes/configured-is-not-verified/">配置了不等于验证过：三类假通过</a><span class="u-meta">2026-12-24 · 5 分钟</span></li>
    <li><a href="/notes/evals-dont-answer-thursday/">评测回答模型，门禁回答周四</a><span class="u-meta">2026-12-24 · 5 分钟</span></li>
  </ul>
  <p class="u-mt-5"><a href="/notes/">→ 全部文章</a></p>
</div></section>""",
    },
    "gate": {
        "title": "在线自评：AI 上线门禁 100 项 · 免登录",
        "desc": "逐项勾选 100 项 AI 上线控制，实时算出 GO/NO-GO，导出 Markdown 门禁报告。全部在浏览器本地完成，不用登录、不上传数据。",
        "eyebrow": "SELF-ASSESSMENT · 在线自评",
        "h1": "100 项门禁自评",
        "lede": "全部在本地完成：不用登录、不发请求、不存服务器。结论实时计算，可导出 Markdown 报告贴进你自己的门禁单。",
    },
    "checklist": {
        "title": "100 项 AI 上线控制清单（9 域 · 带定级与框架映射）",
        "desc": "9 个域 100 项 AI 上线前必查控制：提示注入、智能体与工具权限、记忆/RAG、MCP、供应链、应用与输出、消耗、可观测、评估。每项带 P0–P3 定级与 OWASP/NIST 映射。",
        "eyebrow": "REFERENCE · 清单",
        "h1": "100 项核心控制",
        "lede": "9 个域，每项带默认定级与框架映射。点编号跳到在线自评的对应项；整份清单以 CC BY 4.0 发布，可以抄进你自己的仓库。",
        "cta": "开始逐项自评",
    },
    "method": {
        "title": "为什么是门禁，不是清单 · AI Launch Gate 方法论",
        "desc": "AI 团队缺的不是又一份安全清单，而是一个有人签字、有证据、可复跑的上线决定。解释两道门的时机差别，以及为什么“配置了”不算通过。",
        "eyebrow": "METHOD · 方法论",
        "h1": "为什么是门禁，不是清单",
        "body": """<h2>一、缺的不是清单，是决定</h2>
<p>2024 到 2026，AI 团队补齐了两样东西：评测和防护。评测回答“模型在这个任务上好不好”，防护回答“这条输入要不要拦”。</p>
<p>中间还差一层：从“模型表现可以”到“这个功能可以面向客户”，那个决定是谁做的、依据什么、留下了什么。</p>
<blockquote>这不是方法论缺失，是产物缺失。团队可以跑完三千条评测、接上防火墙，然后仍然没有一份文件能回答：谁批准这个版本上线？</blockquote>

<h2>二、两道门，不是一道</h2>
<p>有观点认为“把安全评审当成一道上线门禁，那时候已经太晚”—— 这个批评是对的，只有一道门的时候。</p>
<p>所以这里有两道：</p>
<ul>
  <li><strong>门 A（立项前）</strong>：在 PRD 冻结前跑。问的是“这个形态本身有没有我们设计不掉的风险”。改设计的成本在这里最低。</li>
  <li><strong>门 B（上线前）</strong>：在发布前跑。问的是“这一版有没有证据”。答不上证据的，不是“带着风险上线”，是把那个能力先关掉。</li>
</ul>
<p>两道门共用同一份控制集，差别在时机与宽容度。只做 B 的团队，会在 B 上发现本该在 A 解决的设计问题，然后被迫在工期和风险之间二选一。<a href="/notes/two-gates/">这篇文章展开讲了这个分工</a>。</p>

<h2>三、为什么“配置了”不算通过</h2>
<p>最常见的假通过有三种：</p>
<ul>
  <li>把“测试里模型拒绝了”当成控制。那不是控制，那是一次采样。</li>
  <li>把“评测分数高”当成安全信号。评测集里没有攻击者。</li>
  <li>把“已经审核过”当成长期有效。批准的是那个配置，不是这个产品。</li>
</ul>
<p>所以每一项都要落到证据：代码位置、可复现测试、运行日志，或者一个具名的人。</p>

<h2>四、与标准的关系</h2>
<p>OWASP LLM Top 10、Agentic ASI、MCP 安全指引、MITRE ATLAS、NIST AI RMF 解决的是“有哪些风险类别”。门禁解决标准留给你的那一部分：<strong>谁查、什么时候查、看什么证据、谁签字</strong>。</p>
<p>要读标准就读标准；要星期四发版，用这个。</p>

<h2>五、它自己会往前走</h2>
<p>清单背后是一条每日漏洞情报流水线：每个公开的 AI / Agent / MCP 事件被抽象成模式（入口、权限、默认配置、信任边界、数据流），对照清单判断是“已有控制覆盖”还是“需要新增一项”。新增项需要第二个独立来源才能进编号表，以免把一次性事件固化成规则。</p>
<p>清单的版本号也是评审的一部分：写明“依据 v0.1.0 判定”，别人才知道你的结论是跑在哪一版控制集上的。</p>""",
    },
    "notes_index": {
        "title": "文章 · AI Launch Gate",
        "desc": "关于 AI 上线评审的写法与判断：两道门的时机、三类假通过、评测与门禁的分工。",
        "eyebrow": "NOTES · 文章",
        "h1": "文章",
        "lede": "写清楚为什么是这么做的，而不只是要你怎么做。每篇都能直接对到清单里的编号。",
    },
    "notes": {
        "two-gates": {
            "title": "上线门禁太晚了 —— 除非你有两道",
            "desc": "有人说把安全评审做成一道上线门禁已经太晚。这个批评是对的，但只对“一道门”成立。解释门 A（立项前）与门 B（上线前）各拦什么、为什么两道共用一份控制集。",
            "h1": "上线门禁太晚了 —— 除非你有两道",
            "date": "2026-12-24",
            "read": "6 分钟",
            "body": """<p class="lede">“把 T&amp;S（信任与安全）介入当成一道上线门禁，那时候已经太晚。”这句话在网上被引用过很多次，它也确实点到了真问题：如果安全第一次看这个功能，是在发布前一周，那它能做的只剩两件事 —— 签字，或者叫停。</p>

<p>但结论不应该是“别做门禁”，而是“一道门不够”。</p>

<h2>一道门能问什么，不能问什么</h2>
<p>上线前那道门，能问的是证据：这条链路有没有做权限校验、这个工具能不能被外部内容触发、日志里能不能追到那次调用。它<strong>不能</strong>问的是设计：这个功能该不该由模型自主决定发不发邮件。</p>
<p>问题在于，团队只有一道门的时候，所有设计问题都会堆到这道门前面，然后变成“工期 vs 风险”的二选一。绝大多数团队在这个二选一里选工期 —— 不是因为不重视安全，是因为那时候改设计已经不可能了。</p>

<blockquote>门禁失效的方式不是被否决，是被降级成一张签字纸。而它被降级，通常是因为它第一次出现的时候，问了一个已经来不及回答的问题。</blockquote>

<h2>两道门的差别</h2>
<table>
  <thead><tr><th>　</th><th>门 A · 立项前</th><th>门 B · 上线前</th></tr></thead>
  <tbody>
    <tr><td class="id">时机</td><td>PRD 冻结前</td><td>发布前</td></tr>
    <tr><td class="id">问什么</td><td>这个形态有没有我们设计不掉的风险</td><td>这一版有没有证据</td></tr>
    <tr><td class="id">典型结论</td><td>换形态、砍能力、加人审</td><td>GO / NO-GO / 关掉某个能力再发</td></tr>
    <tr><td class="id">改设计的成本</td><td>低</td><td>极高</td></tr>
    <tr><td class="id">在哪看编号</td><td><a href="/gate/#c-2-4">2.4</a>、<a href="/gate/#c-2-10">2.10</a>、<a href="/gate/#c-5-9">5.9</a></td><td><a href="/gate/#c-9-1">9.1</a>、<a href="/gate/#c-9-7">9.7</a>、<a href="/gate/#c-8-12">8.12</a></td></tr>
  </tbody>
</table>

<p>门 A 里最值钱的三项是 <strong>2.4 无 auto-approve</strong>、<strong>2.10 编排拓扑与任务匹配</strong>、<strong>5.9 致命三要素</strong>。它们都不是“配置项”，是形态决定：一旦定成“模型自动批准高影响动作”“先上多智能体再说”“私密数据 + 不可信内容 + 对外通信三样同时有”，后面所有控制都只是在给这个决定打补丁。</p>
<p>门 B 里最硬的不是扫得多细，是 <strong>9.7 评估不过阻断发布</strong>。它把“能不能发”从人的意志变成一条可判定的规则。有这一条，门禁才不是建议。</p>

<h2>为什么两道共用一份控制集</h2>
<p>因为分裂成两份清单的后果很具体：门 A 的清单会漂成“架构原则”，没人对得上编号；门 B 的清单会漂成“检查表”，和设计脱钩。共用一份，意味着你在门 A 划掉的项，到门 B 还要再确认一次“当初的假设还成立吗”。</p>
<p>这也是这套东西只有一个 <a href="/checklist/">100 项清单</a>的原因，两份 Playbook 只是同一份清单在两种时机下的裁剪与问法。</p>

<h2>怎么开始</h2>
<ol>
  <li>挑一个还没开始写的功能，用 <a href="/gate/">在线自评</a> 跑门 A。目标不是全过，是找出 2–4 个“形态级”的决定。</li>
  <li>把这几条决定写进 PRD 的“不做”那一节 —— 那比写进“安全要求”有效得多。</li>
  <li>发版前跑门 B。任一 P0 开着就别发，这不是勇气问题，是顺序问题。</li>
</ol>
<p>如果只能先做一件，做门 B 的 9.1 黄金样本集：没有它，你连“这次改动有没有变差”都答不上来，门 A 讨论的所有风险也都无法验证。</p>""",
        },
        "configured-is-not-verified": {
            "title": "配置了不等于验证过：三类假通过",
            "desc": "上线评审最常见的三种“假通过”——测试里模型拒绝了、评测分数高、上次审过了。逐条给出该换成什么问题，以及证据分级 A/B/C 怎么用。",
            "h1": "配置了不等于验证过：三类假通过",
            "date": "2026-12-24",
            "read": "5 分钟",
            "body": """<p class="lede">评审最难的不是发现问题，是不被“已经处理了”说服。下面三种说法在门禁会上出现频率最高，也最容易让一张本该 NO-GO 的单子变成 GO。</p>

<h2>一、“测试里模型拒绝了”</h2>
<p>这是把一次采样当成一个控制。模型这次拒绝，可能是因为措辞恰好触发了拒答，换个问法、换个上下文长度、换成一封邮件正文，就未必。</p>
<p><strong>该换成的问题</strong>：这条路径上，<em>不依赖模型判断</em>的那一层是什么？</p>
<p>答案通常不是提示词，而是代码：参数校验、allowlist、人审、沙箱。<a href="/gate/#c-2-3">2.3 工具参数严格校验</a> 和 <a href="/gate/#c-1-4">1.4 外部内容不能直接触发高后果工具</a> 之所以是 P0/P1，就是它们不靠模型“表现好”。</p>
<p>反过来，如果一项控制只有“模型会拒绝”这一层，那它实质上没有控制 —— 只有一个概率。</p>

<h2>二、“评测分数高”</h2>
<p>评测集里没有攻击者。它衡量的是模型在<em>你想到的任务</em>上的表现，而攻击者做的事是<em>你没想到的输入</em>。</p>
<p><strong>该换成的问题</strong>：这份评测集里，有多少条是专门的对抗样本？拒绝率、误拒率分别是多少，基线是多少？</p>
<p><a href="/gate/#c-9-1">9.1 黄金样本集</a> 要求覆盖“正常 / 对抗注入 / 拒答”三类，就是因为只测正常样本的分数，和安全性几乎无关。更狠的一条是 <a href="/gate/#c-9-3">9.3 评委双顺序</a>：同一个 LLM 评委正反顺序跑两次结论不一致，说明这个评委本身不可靠 —— 那它给出的高分也不该被采信。</p>

<h2>三、“上次审过了”</h2>
<p>批准的对象是<strong>那个配置</strong>，不是这个产品。换模型、改提示词、加一个工具、开一个租户，被批准的东西已经不存在了。</p>
<p><strong>该换成的问题</strong>：这次变更动了什么？按什么规则判断要不要重跑？</p>
<p>可判定的写法是：任何触及模型版本、系统提示词、工具集、检索源、权限边界的变更，触发门禁重跑。<a href="/gate/#c-7-7">7.7 灰度与回滚</a> 顺带解决了另一半问题 —— 回滚路径本身要幂等，否则“回滚”也是一次新的未评审变更。</p>

<h2>证据分级：把“说过了”变成“查得到”</h2>
<p>为了不被话术糊过去，评审时给每条证据打一个等级：</p>
<table>
  <thead><tr><th>级别</th><th>形式</th><th>可信度</th></tr></thead>
  <tbody>
    <tr><td class="id">A</td><td>可复现的测试或脚本，任何人跑一遍都得到同样结论</td><td>可直接签</td></tr>
    <tr><td class="id">B</td><td>代码位置 + 运行日志 / 配置快照，能查到但不可复跑</td><td>可签，注明不可复跑</td></tr>
    <tr><td class="id">C</td><td>口头说明、“我们已经做了”、会议纪要</td><td>不算证据，只能记为待验证</td></tr>
  </tbody>
</table>
<p>规则只有一条：<strong>P0 项必须有 A 或 B，C 级一律按未通过处理</strong>。这一条能把绝大多数“假通过”挡在门外，而且不需要任何工具。</p>

<h2>一个下午能做完的落地动作</h2>
<ol>
  <li>把当前版本的门禁单拿出来，把所有 C 级证据标红。</li>
  <li>挑其中 5 条 P0/P1，各补一个 A 或 B。</li>
  <li>把“变了就重跑”的触发条件写成一句话，放进发版 checklist。</li>
</ol>
<p>做完这三步，你的门禁单第一次有了实际约束力 —— 因为它开始拒绝东西了。具体项在 <a href="/gate/">在线自评</a> 里可以逐条勾，导出的 Markdown 会带上你填的证据。</p>""",
        },
        "evals-dont-answer-thursday": {
            "title": "评测回答模型，门禁回答周四",
            "desc": "评测、扫描器、运行时网关、上线门禁各管一段，混用就会互相背锅。给出四者的分工表、门禁独有的三件产物，以及为什么收购方会看这一层。",
            "h1": "评测回答模型，门禁回答周四",
            "date": "2026-12-24",
            "read": "5 分钟",
            "body": """<p class="lede">“我们已经有评测了”是门禁会上最常听到的一句挡箭牌。它通常不是狡辩，是真的把四件不同的事当成了一件。</p>

<h2>四件事，四段责任</h2>
<table>
  <thead><tr><th>层</th><th>回答的问题</th><th>产物</th><th>失效方式</th></tr></thead>
  <tbody>
    <tr><td class="id">评测</td><td>模型在这个任务上好不好</td><td>分数、对比表</td><td>分布漂移、评测集过时</td></tr>
    <tr><td class="id">扫描器</td><td>有没有已知的攻击面</td><td>漏洞列表</td><td>只认识见过的模式</td></tr>
    <tr><td class="id">运行时网关</td><td>这条请求要不要拦</td><td>拦截日志</td><td>只看得见单条请求</td></tr>
    <tr><td class="id">门禁</td><td>这一版能不能发给客户</td><td>签字的单子</td><td>没人签、或签了不算</td></tr>
  </tbody>
</table>
<p>四层里只有最后一层产出“决定”。前三层产出的是证据与信号，它们的价值要经过一个判断动作才能兑现。这个判断动作如果没人负责，前三层做得再好也只是台账。</p>

<blockquote>所以门禁不是评测的替代品，是评测的消费者。它唯一不可替代的地方，是把“分数是 0.87”翻译成“可以发”或“不能发”，并且落一个名字。</blockquote>

<h2>门禁独有的三件产物</h2>
<ol>
  <li><strong>定级</strong>：把技术发现翻译成 P0/P1/P2。<a href="/gate/#c-2-5">2.5 代码执行沙箱</a> 缺失是 P0，<a href="/gate/#c-7-3">7.3 熔断</a> 缺失是 P2 —— 同一个“漏洞”在业务后果上完全不是一回事，扫描器不会替你分。</li>
  <li><strong>归属</strong>：每条未关闭项有一个名字和一个日期。没有归属的待办，等于没有待办。</li>
  <li><strong>时效</strong>：结论绑在版本上。<a href="/checklist/">清单</a>带版本号（当前 v0.1.0），评审结论也带版本号，两边对得上才可追溯。</li>
</ol>

<h2>为什么这件事对“被收购”有用</h2>
<p>技术尽调里最难回答的问题不是“你们做了什么防护”，是“你怎么证明它现在还有效”。扫描报告证明的是某一天跑过一次；门禁单证明的是一个流程在持续产出证据 —— 后者才是可被估值的资产。</p>
<p>具体到 AI 公司：买方会看你的模型卡、评测集、还有一件事 —— <strong>谁有权把一个有风险的 AI 功能放出去，以及这个权力怎么被约束</strong>。第三件事目前几乎没有团队有文档。有，就是差异化。</p>

<h2>如果只做一件事</h2>
<p>先把 <a href="/gate/#c-9-7">9.7 评估不过阻断发布</a> 落地：写进发布流程，写清谁有权覆盖，覆盖要留下什么。这一条把门禁从“建议”变成“关卡”，其余 99 项都挂在这条下面才有意义。</p>
<p>想直接跑一遍，去 <a href="/gate/">在线自评</a>，勾完导出 Markdown 就是一张可存档的门禁单；想先看清单长什么样，<a href="/checklist/">100 项在这里</a>。</p>""",
        },
    },
    "updates_page": {
        "title": "更新记录 · AI Launch Gate",
        "desc": "AI 上线门禁的版本与变更记录。清单每次改动留痕，引用时带上版本号。",
        "eyebrow": "CHANGELOG · 更新记录",
        "h1": "更新记录",
        "lede": "清单与控制项每次改动都留痕。引用时请带上版本号，例如“依据 v{{VERSION}}”。",
        "version_h": "v{{VERSION}} · {{TODAY}}",
        "how_h": "怎么读版本号",
        "how": [
            ("主版本", "域的增加或合并，编号重排"),
            ("次版本", "在既有域内新增控制项"),
            ("修订", "措辞、映射、错字"),
        ],
        "note": "新增控制项永不打乱既有编号 —— 外部文件会引用它们。",
    },
    "footer": {
        "cols": [
            ("产品", [("在线自评", "/gate/", False), ("100 项控制", "/checklist/", False), ("方法论", "/method/", False)]),
            ("阅读", [("文章", "/notes/", False), ("更新记录", "/updates/", False),
                      ("开源仓库", "https://github.com/seo-seo/aisec-launch-gate", True),
                      ("llms.txt", "/llms.txt", False)]),
            ("viviai 家族", [("viviai.com · AI 知识扫盲主站", "https://viviai.com", True),
                             ("learn.viviai.com · 知识课堂", "https://learn.viviai.com", True),
                             ("prompts.viviai.com · 提示词验收", "https://prompts.viviai.com", True)]),
            ("声明", [("只做防御性评审", "", False), ("不提供 exploit / PoC", "", False), ("清单 CC BY 4.0", "", False)]),
        ],
        "family": '本站在 <a href="https://viviai.com">viviai.com</a> 家族内 —— 主站做 AI 知识扫盲，本站做上线门禁。',
        "colophon": ("AI Launch Gate · aisec.viviai.com", "100 项 · 9 域 · 6 专项"),
    },
}

EN = {
    "html_lang": "en",
    "hreflang": "en",
    "switch_label": "中文",
    "switch_title": "Chinese",
    "brand_sub": "pre-launch review",
    "skip": "Skip to content",
    "nav": [
        ("index", "Overview"),
        ("gate", "Assessment"),
        ("checklist", "100 controls"),
        ("method", "Method"),
        ("notes", "Notes"),
        ("updates", "Changelog"),
    ],
    "gate_ui": {
        "pass": "Pass",
        "fail": "Fail",
        "na": "N/A",
        "evidence": "Evidence: file:line / test name / log reference",
        "export": "Export report",
        "reset": "Reset",
        "group_aria": "verdict",
        "col_id": "ID",
        "col_control": "Control",
        "col_crit": "Pass criterion",
        "col_level": "Sev.",
        "col_map": "Framework",
    },
    "updates": [
        ("2026-12-24", "English edition live: all 100 controls translated, hreflang between /en/ and the Chinese site"),
        ("2026-12-24", "Three notes published: two gates, configured is not verified, evals cannot answer Thursday"),
        ("2026-12-24", "Footer links back to viviai.com and the rest of the family"),
        ("2026-12-21", "v0.1.0 — 100 controls, 9 auditor roles, 2 playbooks, sign-off sheet"),
        ("2026-12-21", "In-browser assessment: score all 100, export a Markdown gate sheet"),
    ],
    "index": {
        "title": "AI Launch Gate — 100 pre-launch controls for AI features",
        "desc": "AI features ship with an eval score and no sign-off. 100 decidable controls, 9 auditor roles and a GO/NO-GO gate sheet make “can we ship” a decision with a name, a date and evidence. Free, no login.",
        "body": """<div class="hero"><div class="wrap">
  <div class="eyebrow">PRE-LAUNCH REVIEW</div>
  <h1>AI features ship with an eval score,<br>and no sign-off.</h1>
  <p class="lede">This is the sign-off. {{TOTAL}} decidable controls, 9 auditor roles, two gates — so “can we ship this” becomes a decision with a name, a date and evidence on file.</p>
  <div class="cta-row">
    <a class="btn" href="/en/gate/">Run the assessment (no login)</a>
    <a class="btn ghost" href="/en/checklist/">See the {{TOTAL}} controls</a>
  </div>
</div></div>
{{STATS}}
<section><div class="wrap">
  <div class="grid-2">
    <div>
      <h2 class="u-flush-top">Evals answer “is the model good”,<br>not “can this ship on Thursday”</h2>
      <p>Every AI team has an eval set now. Almost none can answer the question an auditor actually asks: <strong>who approved this release, against which list, and where is the evidence?</strong></p>
      <p>Evals measure the model. Scanners look for known attacks. Gateway rules inspect one request. The layer in between — the decision — belongs to nobody, so features ship on vibes plus a dashboard and the gap surfaces in an incident review.</p>
      <p><a href="/en/notes/evals-dont-answer-thursday/">→ How the four layers divide the work</a></p>
    </div>
    <div>
      <h2 class="u-flush-top">A gate needs three things</h2>
      <ol class="steps">
        <li><strong>Decidable controls</strong> — not “consider prompt injection”, but a condition that answers yes or no.</li>
        <li><strong>A named owner</strong> — a pass nobody signed is not a pass.</li>
        <li><strong>Version-bound validity</strong> — change the model, the prompt or the tool set and the gate lapses.</li>
      </ol>
    </div>
  </div>
</section>
<section><div class="wrap">
  <h2>How one gate runs</h2>
  <div class="grid-3">
    <div class="card"><h3>1 · Declare the shape</h3><p>Tool calls? MCP? RAG? Memory? Multi-tenant? The answer picks the checklist.</p></div>
    <div class="card"><h3>2 · Draw the data flow</h3><p>Input → model → tools → sinks. Each node gets an identity, a permission, a default and a review step.</p></div>
    <div class="card"><h3>3 · Judge each control</h3><p>Pass, fail or N/A, with evidence attached. Configured is not verified.</p></div>
    <div class="card"><h3>4 · Assign severity</h3><p>Any open P0 is a NO-GO. P0/P1 closed and P2 owned with a date is a GO.</p></div>
    <div class="card"><h3>5 · Sign and file</h3><p>The sheet travels with the release: who signed, what is still open.</p></div>
    <div class="card"><h3>6 · Re-run on change</h3><p>A gate covers a version, not a product.</p></div>
  </div>
</section>
<section><div class="wrap">
  <h2>Nine domains, {{TOTAL}} controls</h2>
  {{DOMAINS}}
  <p class="u-mt-5"><a href="/en/checklist/">→ The full list</a> · <a href="/en/gate/">→ Start the assessment</a></p>
</div></section>
<section><div class="wrap">
  <h2>It is not a scanner, and not a compliance certificate</h2>
  <div class="grid-2">
    <div>
      <p><strong>Not a replacement</strong> for promptfoo, garak, PyRIT or SAST. Some controls assume you already run them and ask what you do with the result.</p>
      <p><strong>No compliance claim.</strong> Passing the gate does not make you compliant with anything.</p>
    </div>
    <div>
      <p><strong>No attack content.</strong> Defensive review only: no exploits, no PoCs, no bypass recipes. Findings are described as component plus consequence, never as steps to reproduce.</p>
      <p><strong>Mapped to</strong> OWASP LLM Top 10 2025/2026, Agentic ASI, the MCP security guidance, MITRE ATLAS and NIST AI RMF.</p>
    </div>
  </div>
</div></section>
<section><div class="wrap">
  <h2>Latest notes</h2>
  <ul class="note-list">
    <li><a href="/en/notes/two-gates/">A launch gate is too late — unless there are two</a><span class="u-meta">2026-12-24 · 6 min</span></li>
    <li><a href="/en/notes/configured-is-not-verified/">Configured is not verified: three false passes</a><span class="u-meta">2026-12-24 · 5 min</span></li>
    <li><a href="/en/notes/evals-dont-answer-thursday/">Evals answer the model. A gate answers Thursday.</a><span class="u-meta">2026-12-24 · 5 min</span></li>
  </ul>
  <p class="u-mt-5"><a href="/en/notes/">→ All notes</a></p>
</div></section>""",
    },
    "gate": {
        "title": "Self-assessment: 100 AI launch controls, no login",
        "desc": "Score all 100 AI launch controls in the browser, get a live GO/NO-GO, export a Markdown gate sheet. Everything stays local: no account, no upload.",
        "eyebrow": "SELF-ASSESSMENT",
        "h1": "The {{TOTAL}}-control gate",
        "lede": "Runs entirely in your browser: no login, no requests, nothing stored server-side. The verdict updates live and exports as Markdown you can paste into your own gate sheet.",
    },
    "checklist": {
        "title": "100 AI launch controls (9 domains, with severity and framework mapping)",
        "desc": "100 pre-launch controls across 9 domains: prompt injection, agent and tool permissions, memory/RAG, MCP, supply chain, application and output, spend, observability, evaluation. Each with P0–P3 severity and OWASP/NIST mapping.",
        "eyebrow": "REFERENCE",
        "h1": "The 100 core controls",
        "lede": "Nine domains, each control with a default severity and a framework mapping. Click an ID to land on that item in the assessment. The whole set is CC BY 4.0 — copy it into your own repo.",
        "cta": "Start the assessment",
    },
    "method": {
        "title": "Why a gate, not a checklist — AI Launch Gate",
        "desc": "What AI teams lack is not another security list but a ship decision that someone signs, with evidence, and can be re-run. Why there are two gates, and why “configured” is not “passed”.",
        "eyebrow": "METHOD",
        "h1": "Why a gate, not a checklist",
        "body": """<h2>1 · The missing piece is the decision, not the list</h2>
<p>Between 2024 and 2026 AI teams filled in two things: evaluation and guardrails. Evaluation answers “is the model good at this task”. Guardrails answer “should this input be blocked”.</p>
<p>One layer is still missing: between “the model performs” and “this feature can face customers” there is a decision — who made it, on what basis, leaving what behind.</p>
<blockquote>This is not a methodology gap, it is a missing artefact. A team can run three thousand eval cases, wire up a firewall, and still have no document that answers: who approved this release?</blockquote>

<h2>2 · Two gates, not one</h2>
<p>The critique that “treating security review as a launch gate is already too late” is correct — when there is only one gate.</p>
<p>So there are two:</p>
<ul>
  <li><strong>Gate A (pre-build)</strong>, run before the PRD freezes. It asks whether this shape carries a risk we cannot design out. Changing the design is cheapest here.</li>
  <li><strong>Gate B (pre-launch)</strong>, run before release. It asks whether this version has evidence. If there is none, the answer is not “ship with risk” — it is to turn that capability off.</li>
</ul>
<p>Both use the same control set; only the timing and the tolerance differ. A team that only runs B discovers design problems at B, then has to choose between schedule and risk. <a href="/en/notes/two-gates/">That split is the subject of this note</a>.</p>

<h2>3 · Why “configured” is not “passed”</h2>
<p>Three false passes account for most of it:</p>
<ul>
  <li>“The model refused in a test” treated as a control. That is a sample, not a control.</li>
  <li>“The eval score is high” treated as a safety signal. There is no attacker in the eval set.</li>
  <li>“We reviewed it already” treated as durable. What was approved was that configuration, not this product.</li>
</ul>
<p>So every item has to land on evidence: a code location, a reproducible test, a runtime log, or a named person.</p>

<h2>4 · How it relates to the standards</h2>
<p>OWASP LLM Top 10, Agentic ASI, the MCP security guidance, MITRE ATLAS and NIST AI RMF tell you which categories of risk exist. A gate covers what those standards leave to you: <strong>who checks, when, against what evidence, and who signs</strong>.</p>
<p>Read the standards when you need the taxonomy. When you ship on Thursday, use this.</p>

<h2>5 · How it stays current</h2>
<p>Behind the checklist is a daily incident-intelligence pipeline: every public AI, agent or MCP event is abstracted into a pattern (entry point, permission, default, trust boundary, data flow) and compared against the list to decide whether an existing control covers it or a new one is needed. A new control needs a second independent source before it gets a number, so a one-off incident does not become a rule.</p>
<p>The version number is part of the review: state “assessed against v0.1.0” so the next reader knows which control set your conclusion rests on.</p>""",
    },
    "notes_index": {
        "title": "Notes — AI Launch Gate",
        "desc": "Writing on pre-launch review: when the two gates run, the three false passes, and how evals and gates divide the work.",
        "eyebrow": "NOTES",
        "h1": "Notes",
        "lede": "Why it is built this way, not just what to do. Every claim links back to a numbered control.",
    },
    "notes": {
        "two-gates": {
            "title": "A launch gate is too late — unless there are two of them",
            "desc": "The common critique of launch gates is right, but only about a single gate. What gate A (pre-build) and gate B (pre-launch) each catch, and why they share one control set.",
            "h1": "A launch gate is too late — unless there are two",
            "date": "2026-12-24",
            "read": "6 min",
            "body": """<p class="lede">“Treating trust and safety as a launch gate is already too late.” That line gets quoted a lot, and it is pointing at something real: if security first sees a feature a week before launch, it has exactly two moves — sign, or stop the release.</p>
<p>The conclusion should not be “skip the gate”, but “one gate is not enough”.</p>

<h2>What one gate can and cannot ask</h2>
<p>A pre-launch gate can ask for evidence: is authorization enforced on this path, can external content fire this tool, can we trace that call in the logs. It <strong>cannot</strong> ask a design question: should the model be allowed to decide whether this email goes out.</p>
<p>When a team has only one gate, every design problem queues in front of it and turns into schedule versus risk. Most teams pick schedule — not because they discount security, but because changing the design at that point is no longer possible.</p>

<blockquote>A gate does not usually fail by being rejected. It fails by being downgraded to a signature sheet — and that downgrade starts the first time it asks a question that can no longer be answered.</blockquote>

<h2>The difference between the two</h2>
<table>
  <thead><tr><th></th><th>Gate A · pre-build</th><th>Gate B · pre-launch</th></tr></thead>
  <tbody>
    <tr><td class="id">When</td><td>Before the PRD freezes</td><td>Before release</td></tr>
    <tr><td class="id">Asks</td><td>Does this shape carry a risk we cannot design out</td><td>Does this version have evidence</td></tr>
    <tr><td class="id">Typical verdict</td><td>Change the shape, cut a capability, add human review</td><td>GO / NO-GO / ship with one capability disabled</td></tr>
    <tr><td class="id">Cost of redesign</td><td>Low</td><td>Very high</td></tr>
    <tr><td class="id">Controls</td><td><a href="/en/gate/#c-2-4">2.4</a>, <a href="/en/gate/#c-2-10">2.10</a>, <a href="/en/gate/#c-5-9">5.9</a></td><td><a href="/en/gate/#c-9-1">9.1</a>, <a href="/en/gate/#c-9-7">9.7</a>, <a href="/en/gate/#c-8-12">8.12</a></td></tr>
  </tbody>
</table>

<p>The three most valuable items at gate A are <strong>2.4 no auto-approve</strong>, <strong>2.10 topology matches the task</strong> and <strong>5.9 lethal-trifecta assessment</strong>. None is a configuration toggle; each is a shape decision. Once you have decided “the model may auto-approve high-impact actions”, “ship multi-agent first, design later”, or “private data plus untrusted content plus outbound comms, all three”, every later control is patching that decision.</p>
<p>At gate B the hardest item is not scanning breadth, it is <strong>9.7 a failed evaluation blocks release</strong>. That turns “can we ship” from a matter of will into a decidable rule. With that one item in place the gate stops being advice.</p>

<h2>Why both share one control set</h2>
<p>Because splitting them has a concrete cost: gate A's list drifts into architecture principles that no longer map to numbers, and gate B's drifts into a checklist disconnected from the design. Sharing one set means every item you waived at gate A gets a second look at gate B: does the assumption still hold?</p>
<p>It is also why this project ships one <a href="/en/checklist/">100-item set</a> and two playbooks — the playbooks are the same list asked differently at two moments.</p>

<h2>How to start</h2>
<ol>
  <li>Take a feature that has not been written yet and run gate A with the <a href="/en/gate/">assessment</a>. The goal is not to pass everything; it is to surface two to four shape-level decisions.</li>
  <li>Write those into the “what we are not doing” section of the PRD. That works far better than a “security requirements” section.</li>
  <li>Run gate B before release. If a P0 is open, do not ship. That is not a question of courage, it is a question of order.</li>
</ol>
<p>If you can only do one thing first, do 9.1 — the golden set. Without it you cannot answer “did this change make things worse”, and every risk discussed at gate A stays unverifiable.</p>""",
        },
        "configured-is-not-verified": {
            "title": "Configured is not verified: three false passes",
            "desc": "The three phrases that most often turn a NO-GO into a GO — the model refused in a test, the eval score is high, we reviewed it already — plus what to ask instead and how evidence grades A/B/C work.",
            "h1": "Configured is not verified: three false passes",
            "date": "2026-12-24",
            "read": "5 min",
            "body": """<p class="lede">The hard part of a review is not finding problems. It is not being talked out of them by “that's handled”. These three phrases do most of the damage.</p>

<h2>1 · “The model refused in our test”</h2>
<p>That is a sample treated as a control. The refusal may have come from phrasing that happened to trip the safety filter; change the wording, the context length, or wrap it in an email body and it may not.</p>
<p><strong>Ask instead</strong>: what is the layer on this path that does <em>not</em> depend on the model's judgement?</p>
<p>The answer is usually code, not prompting: argument validation, allowlists, human review, sandboxing. <a href="/en/gate/#c-2-3">2.3</a> and <a href="/en/gate/#c-1-4">1.4</a> are P0/P1 precisely because they do not rely on the model behaving well.</p>
<p>If a control's only layer is “the model will refuse”, there is no control. There is a probability.</p>

<h2>2 · “Our eval score is high”</h2>
<p>There is no attacker in an eval set. It measures the model on tasks <em>you thought of</em>; an attacker works on inputs <em>you did not</em>.</p>
<p><strong>Ask instead</strong>: how many cases in that set are adversarial, and what are the refusal and false-refusal rates against baseline?</p>
<p><a href="/en/gate/#c-9-1">9.1</a> requires normal, adversarial-injection and refusal cases for this reason. And <a href="/en/gate/#c-9-3">9.3</a> is the sharper one: run the same LLM judge in both orders; if the verdicts disagree, the judge is not reliable, so its high score should not be trusted either.</p>

<h2>3 · “We reviewed it already”</h2>
<p>What was approved is <strong>that configuration</strong>, not this product. Change the model, edit the prompt, add one tool, onboard one tenant — the thing that was approved no longer exists.</p>
<p><strong>Ask instead</strong>: what changed, and by which rule does that trigger a re-run?</p>
<p>The decidable form: any change to model version, system prompt, tool set, retrieval source or permission boundary triggers the gate. <a href="/en/gate/#c-7-7">7.7</a> closes the other half — the rollback path itself must be idempotent, or rolling back is just another unreviewed change.</p>

<h2>Evidence grades: turn “we said so” into “it can be found”</h2>
<p>Grade every piece of evidence during review:</p>
<table>
  <thead><tr><th>Grade</th><th>Form</th><th>What it supports</th></tr></thead>
  <tbody>
    <tr><td class="id">A</td><td>A reproducible test or script anyone can run to the same result</td><td>Sign directly</td></tr>
    <tr><td class="id">B</td><td>Code location plus runtime log or config snapshot — findable, not re-runnable</td><td>Sign, noting it is not reproducible</td></tr>
    <tr><td class="id">C</td><td>Verbal assurance, “we already do that”, meeting notes</td><td>Not evidence; record as unverified</td></tr>
  </tbody>
</table>
<p>One rule: <strong>a P0 needs an A or a B; a C counts as a fail</strong>. That single rule blocks most false passes and needs no tooling.</p>

<h2>An afternoon's work</h2>
<ol>
  <li>Take the current gate sheet and mark every C-grade evidence in red.</li>
  <li>Pick five of the P0/P1 items among them and produce an A or a B for each.</li>
  <li>Write the “re-run on change” trigger as one sentence and put it in the release checklist.</li>
</ol>
<p>After that the sheet has teeth for the first time — because it starts refusing things. You can score the items in the <a href="/en/gate/">assessment</a>; the Markdown export carries the evidence you type in.</p>""",
        },
        "evals-dont-answer-thursday": {
            "title": "Evals answer the model. A gate answers Thursday.",
            "desc": "Evals, scanners, runtime gateways and launch gates each own one segment; mixing them up means each blames the next. A division-of-labour table, the three artefacts only a gate produces, and why acquirers look at this layer.",
            "h1": "Evals answer the model. A gate answers Thursday.",
            "date": "2026-12-24",
            "read": "5 min",
            "body": """<p class="lede">“We already have evals” is the most common shield raised in a gate meeting. It is rarely bad faith — it is four different jobs being treated as one.</p>

<h2>Four layers, four responsibilities</h2>
<table>
  <thead><tr><th>Layer</th><th>Answers</th><th>Artefact</th><th>How it fails</th></tr></thead>
  <tbody>
    <tr><td class="id">Evals</td><td>Is the model good at this task</td><td>Scores, comparison tables</td><td>Distribution drift, stale test set</td></tr>
    <tr><td class="id">Scanners</td><td>Which known attack surfaces exist</td><td>Finding lists</td><td>Only recognises seen patterns</td></tr>
    <tr><td class="id">Runtime gateway</td><td>Should this request be blocked</td><td>Block logs</td><td>Sees one request at a time</td></tr>
    <tr><td class="id">Gate</td><td>Can this version go to customers</td><td>A signed sheet</td><td>Nobody signs, or the signature does not count</td></tr>
  </tbody>
</table>
<p>Only the last layer produces a decision. The first three produce evidence and signal; their value is cashed in by a judgement act. If nobody owns that act, three excellent layers are still just records.</p>

<blockquote>A gate is not a substitute for evals. It is a consumer of them. Its irreplaceable job is translating “the score is 0.87” into “ship” or “do not ship”, and attaching a name to that sentence.</blockquote>

<h2>The three artefacts only a gate produces</h2>
<ol>
  <li><strong>Severity</strong> — mapping a technical finding to P0/P1/P2. A missing <a href="/en/gate/#c-2-5">2.5 code-execution sandbox</a> is P0; a missing <a href="/en/gate/#c-7-3">7.3 circuit breaker</a> is P2. As findings they look similar; as business consequences they are not. A scanner will not make that call for you.</li>
  <li><strong>Ownership</strong> — every open item has a name and a date. An unowned to-do is not a to-do.</li>
  <li><strong>Validity window</strong> — the conclusion is bound to a version. The <a href="/en/checklist/">checklist</a> carries a version (currently v0.1.0), the review states which one it used, and the two have to match to be traceable.</li>
</ol>

<h2>Why this matters for being acquired</h2>
<p>The hardest question in technical due diligence is not “what protections do you have”. It is “how do you show they still work”. A scan report proves someone ran something once. A gate sheet proves a process keeps producing evidence — and that is the asset that can be valued.</p>
<p>For an AI company specifically, a buyer looks at the model card, the eval set, and one more thing: <strong>who is allowed to release a risky AI capability, and what constrains that authority</strong>. Almost nobody has the third one documented. Having it is the difference.</p>

<h2>If you only do one thing</h2>
<p>Land <a href="/en/gate/#c-9-7">9.7 — a failed evaluation blocks release</a>. Put it in the release process, name who can override, and specify what an override leaves behind. That single item turns the gate from advice into a checkpoint, and the other 99 only mean something underneath it.</p>
<p>To run it now, open the <a href="/en/gate/">assessment</a> and export the Markdown when you are done — that sheet is archivable. To see the list first, <a href="/en/checklist/">the 100 controls are here</a>.</p>""",
        },
    },
    "updates_page": {
        "title": "Changelog — AI Launch Gate",
        "desc": "Version and change history for the AI launch gate. Every checklist change is recorded; cite the version.",
        "eyebrow": "CHANGELOG",
        "h1": "Changelog",
        "lede": "Every change to the checklist and the controls is recorded. Cite the version, e.g. “assessed against v{{VERSION}}”.",
        "version_h": "v{{VERSION}} · {{TODAY}}",
        "how_h": "How to read the version",
        "how": [
            ("Major", "Domains added or merged, numbering reassigned"),
            ("Minor", "Controls added within existing domains"),
            ("Patch", "Wording, mappings, typos"),
        ],
        "note": "Adding a control never renumbers existing ones — external documents cite them.",
    },
    "footer": {
        "cols": [
            ("Product", [("Assessment", "/en/gate/", False), ("100 controls", "/en/checklist/", False), ("Method", "/en/method/", False)]),
            ("Reading", [("Notes", "/en/notes/", False), ("Changelog", "/en/updates/", False),
                         ("Source on GitHub", "https://github.com/seo-seo/aisec-launch-gate", True),
                         ("llms.txt", "/llms.txt", False)]),
            ("viviai family", [("viviai.com · AI literacy, main site", "https://viviai.com", True),
                               ("learn.viviai.com · courses", "https://learn.viviai.com", True),
                               ("prompts.viviai.com · prompt acceptance", "https://prompts.viviai.com", True)]),
            ("Statement", [("Defensive review only", "", False), ("No exploits or PoCs", "", False), ("Controls CC BY 4.0", "", False)]),
        ],
        "family": 'Part of the <a href="https://viviai.com">viviai.com</a> family — the main site teaches AI literacy, this one gates AI launches.',
        "colophon": ("AI Launch Gate · aisec.viviai.com", "100 controls · 9 domains · 6 verticals"),
    },
}

CONTENT = {"zh": ZH, "en": EN}
