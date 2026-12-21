# 关键词与流量地图（v0，2026-12-21）

- 诚实前提：**没有付费关键词工具**，所以本文不给"月搜索量"这类编造数字。给出的是三类可核对的事实：术语在用没用、SERP 被谁占、GitHub 检索命中数。
- 量测方法：搜索实测 + GitHub Search API 计数。上线后以 Search Console 真实数据替换本文件的估算部分。

---

## 1. 术语状态：`launch gate` 已在流通，但无人占据

| 事实 | 来源 | 含义 |
|---|---|---|
| 已有内容用 "Gate 1 acceptance gate / Gate 2 launch gate" 两段式表述 | [quantaintelligence.ai](https://quantaintelligence.ai/blog/a-review-checklist-for-llm-features-before-launch)（2026-10-20） | 术语正在形成，不是我们生造 |
| 有文章把 "launch gate" 当作**反面**用法批评："把 T&S 介入当成一道上线门禁，那时已经太晚" | [institutepm.com](https://www.institutepm.com/knowledge-hub/ai-pm-trust-and-safety-collaboration) | **这正是我们的机会**：我们的 Playbook A/B 双段设计刚好回答这个批评 |
| 阿里云把 eval 表述为 "run it like a release gate, not a report" | [alibabacloud.com](https://www.alibabacloud.com/blog/evals-before-launch-a-20-task-starter-kit-for-enterprise-ai_603837)（2026-12-02） | 大厂在推"gate"心智，但只到 eval 层 |
| 无任何产品/站点以 "AI Launch Gate" 为品牌 | 检索实测 | 词位空缺 |

**结论**：词已存在、心智已预热、品牌位空缺。这是最理想的开局——不需要教育市场"什么叫门禁"，只需要成为"门禁"这个词的默认指向。

## 2. SERP 现状（谁在占这些词）

| 关键词簇 | 当前占位者 | 内容质量 | 我们的切入点 |
|---|---|---|---|
| `AI security checklist` | aydahwa（33 项）、zealynx（28 项）、grip.security、OWASP CISO 清单 | 浅，一次性 | 100 项 + 6 专项 + 可签字，深度碾压 |
| `LLM security checklist` | slowmist（MCP 专项，836★）、各类 awesome | 偏 MCP 单点 | 全形态覆盖 |
| `AI feature launch checklist` / `before shipping` | dbbsoftware（带 owner 列）、quanta intelligence | 已接近我们的形态 | 我们有可安装工具与签字单，他们只有文章 |
| `pre-launch security checklist for AI apps` | boxed-dev（18★）、vibe-coding 系列 | 只面向 Lovable/v0/Bolt | 我们面向企业级 AI 功能 |
| `AI 安全 检查清单`（中文） | 厂商博客、大厂实验室页 | 无独立站 | **中文基本空白，可先占** |
| `MCP security` | mcp-scan、SkillSpector、官方文档 | 工具主导 | 我们做"审核流程"而非扫描 |

## 3. GitHub 检索命中数（判断词位拥挤度）

| 词位 | 结果 | 最高星 | 判断 |
|---|---|---|---|
| `llm security` | 大量 | 325,899（综合仓） | 极拥挤，靠 star 排序无法突围 |
| `ai red team` | 中 | 28,680 | 拥挤但有细分空间 |
| `mcp security` | 中 | 30,183 | 被工具占据 |
| `llm checklist` | **少** | 836 | **空位** |
| `ai security checklist` | 少 | 836 | **空位** |
| `launch readiness` | 少 | 112 | **空位** |
| `redteam kit`（组合） | **0** | — | 空位 |

## 4. 流量从哪来（按确定性与速度排序）

| 渠道 | 确定性 | 起量时间 | 动作 |
|---|---|---|---|
| awesome list 收录（3 个仓，PR welcome） | 高 | 2–6 周 | 首批提交 |
| GitHub 站内搜索（topics + name + description） | 高 | 即时 | topics 取 `ai-security`、`llm-security`、`agent-security`、`checklist`、`mcp`、`red-team` |
| README → 站点导流 | 高 | 即时 | 首屏放"在线自评" |
| 长尾 CVE 词（每日情报页） | 中 | 1–3 月 | 每日一页，脱敏后发布 |
| 中文内容（几乎无竞争） | 中高 | 1–2 月 | 先发 5 篇打底 |
| Hacker News / Reddit r/netsec | 低（一次性窗口） | 发布当天 | 只在英文内容齐了之后打 |
| trendshift 上榜 | 低 | 不可控 | 不设为主目标 |

## 5. 不做的词

- `prompt injection`（被 payload 类内容占据，意图偏攻击，与防御定位冲突）
- `jailbreak`（同上，且流量质量差）
- `AI penetration testing`（意图是找攻击服务，非我们的客群）
- `AI compliance`（需要资质背书，短期打不动）

## 6. 上线后必须补的真实数据

1. Search Console：索引数、展示数、点击、平均排名（按关键词簇分组）
2. GitHub：star 增速、clone 数、referrer 来源
3. 站点：`/gate/` 工具页完成率（自评开始 → 导出报告）

**判据**：90 天时若 `/gate/` 的完成率 < 5% 且自然点击 < 500/月，说明"门禁"叙事未被接受，按 `docs/category.md` §10 的失败处理转向。