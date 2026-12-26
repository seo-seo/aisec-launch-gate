# AI Launch Gate · AI 上线门禁

**AI 功能上线时往往只有一份评测分数，没有人签字。这套东西就是那张签字单。**

面向 AI 产品的上线前评审体系：**100 项控制、9 个审计角色、2 套 Playbook、1 张 GO/NO-GO 门禁单**。可以装进 Claude Code / Cursor / Codex 当技能用，也可以让一个不懂安全的产品团队直接照着走。

[English](./README.md) · [为什么是“门禁”而不是“清单”](./docs/category.md) · [变更记录](./CHANGELOG.md)

**站点：[aisec.viviai.com](https://aisec.viviai.com/)**。在线逐条勾选 100 项（不用登录、不上传数据，导出 Markdown 门禁单）、看 [完整清单](https://aisec.viviai.com/checklist/)，或者先读论证。

## 先读这三篇

- **[上线前才看，很多问题已经改不动了](https://aisec.viviai.com/notes/two-gates/)**：如果安全第一次看这个功能是在发布前一周，它能做的只剩签字或叫停。所以这里有两道门，立项前一道，上线前一道，共用一份清单。
- **[配置了，为什么还是没通过](https://aisec.viviai.com/notes/configured-is-not-verified/)**：测试里模型拒绝了、评测分数很高、上次审过了。这三句话各自漏掉了什么，以及证据 A/B/C 怎么打。
- **[评测、扫描器、网关、门禁分别管什么](https://aisec.viviai.com/notes/evals-dont-answer-thursday/)**：四件事、四个主人，以及只有门禁会产出的三件东西。

---

## 它解决什么问题

现在每个 AI 团队都有评测集。但几乎没有团队能回答一个更简单的问题：

> **这个功能是谁签的字、对照哪份清单签的、证据存在哪？**

评测回答的是"模型在这个任务上好不好"，回答不了"星期四能不能放到客户面前"。安全清单回答的是安全工程师的问题：它假设读者知道 SSRF、BFLA 是什么，而且它止步于代码。两者都没覆盖真正的难点：产品、工程和创始人对"可以发了"这三个字要达成一致。

于是 AI 功能靠感觉加一块看板上线，缺口只在事故复盘时才显现。

**这个仓库就是缺的那件东西**：一次发生在发布之前的评审，产出一份带版本号的签字记录，并且在模型、提示词或工具集变化时可以重跑。

## 里面有什么

| 资产 | 是什么 | 为什么存在 |
|---|---|---|
| [`checklists/core-100.md`](./checklists/core-100.md) | 9 域 100 项控制：注入 → 智能体与工具 → 记忆/RAG → MCP/A2A → 供应链 → 应用与输出 → 消耗 → 可观测 → 评估 | 真正要逐项过的那张表，每项带 P0–P3 定级与框架映射 |
| [`checklists/`](./checklists) | 6 类形态专项：IoT 固件、移动 App、支付、云原生、多租户、传统 Web 与运维 | 同一套门禁，按你实际在发的东西适配 |
| [`roles/`](./roles) | 9 个审计角色提示 + 1 个总控 | 把"评审一下这个 AI 功能"变成九个专业角色的交叉复核 |
| [`playbooks/`](./playbooks) | A：立项前评审 · B：上线前门禁 | 时机不同问题不同；多数团队只做 B，等发现 A 的答案时已经太晚 |
| [`templates/`](./templates) | 门禁单 · 评审报告 | 能活过发布的那份产物：谁签的、还开着什么、接受了什么 |
| [`skills/launch-gate/`](./skills/launch-gate) | 可安装的 agent 技能 | 让门禁跑在团队本来就在用的工具里 |
| [`docs/backlog.md`](./docs/backlog.md) | 8 条只有单一来源、暂不入 100 项的控制，以及为什么这条规矩不能破 |
| [`rules/`](./rules) | Semgrep 规则：Python 动态分派 | 100 项里有一项被做成了机械检查。能强制的控制，胜过要靠记忆的控制 |

## 安装

### Claude Code

```bash
git clone https://github.com/<owner>/aisec-launch-gate.git
mkdir -p .claude/skills
cp -r aisec-launch-gate/skills/launch-gate .claude/skills/
```

然后说：`run the AI launch gate on this repo`。

### Cursor

```bash
mkdir -p .cursor/rules
cp aisec-launch-gate/skills/launch-gate/SKILL.md .cursor/rules/launch-gate.mdc
```

### 不用 agent

打开 [`templates/gate-signoff.md`](./templates/gate-signoff.md)，对着 [`checklists/core-100.md`](./checklists/core-100.md) 逐项走，手写结论。**门禁在纸上也成立，这是故意的。**

## 一次评审怎么走

1. **先声明形态**：有没有工具调用？MCP？RAG？记忆？多租户？答案决定用哪份清单。
2. **画数据流**：输入 → 模型 → 工具/连接器 → 落点（HTML、SQL、shell、文件、外发 URL）。逐个节点标身份、权限、默认配置、是否人审。
3. **过 9 个域**：每项填 符合 / 不符合 / 不适用 **附证据**。"配置了"不等于"验证过"。
4. **加形态专项**：支付、移动、多租户，按你实际发的加。
5. **定级**：任一 P0 开着 ⇒ NO-GO；P0/P1 全关、P2 有主有日期 ⇒ GO；其余是书面担责，不是通过。
6. **签字留档**：填 [`templates/gate-signoff.md`](./templates/gate-signoff.md)，跟着版本走。
7. **变了就重跑**：换模型、改提示词、加工具 = 一次新门禁。门禁覆盖一个版本，不覆盖一个产品。

## 与标准的关系

这**不是** OWASP / NIST / ISO 的替代品，也不声称是。每一项控制都带来源映射（OWASP LLM Top10 2025/2026、Agentic ASI、Agentic Skills AST、MCP 安全指引、MITRE ATLAS、NIST AI RMF）。

标准解决"有哪些风险类别"，门禁解决标准留给你的那部分：**谁查、什么时候查、看什么证据、谁签字**。

要读标准就读标准；要星期四发版，用这个。

## 它不是什么

- **不是扫描器**。不替代 promptfoo、garak、PyRIT 或 SAST 工具，有些控制项直接假设你已经在跑，然后问你怎么处理结果。
- **不是合规证书**。过门禁不等于符合任何法规。
- **不做攻击**。只做防御评审，不输出 exploit、PoC、绕过方法。发现用"组件 + 后果"描述，不给复现步骤。

## 证据分级

- **A**：可从代码/配置或仓库内可复现测试验证
- **B**：可从运行记录、日志、评审留档验证
- **C**：只能靠判断，需要具名负责人

C 级不是没用，但它单独撑不起一个 P0。

## 许可

- 代码与机器可读规则：**Apache-2.0**（[LICENSE](./LICENSE)）
- 清单、Playbook、角色提示、文档：**CC BY 4.0**（[LICENSE-CONTENT](./LICENSE-CONTENT)）。可以整份抄进你自己的仓库，改完保留署名即可

安全报告请见 [SECURITY.md](./SECURITY.md)。

## 谁在维护

一支自己也在发 AI 功能的产品团队维护，受够了每次靠记忆回答"这个能上了吗"。清单背后是一条每日漏洞情报流水线：每个公开的 AI / Agent / MCP 事件都会被抽象成模式并与清单对照，所以它自己会往前走，不需要谁排期重写。