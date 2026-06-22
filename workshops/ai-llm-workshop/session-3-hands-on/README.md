# Session 3 · 实战手册（Hands-on Handbook）

> **定位**：自学+练习手册。你按章节动手做完，下次 Session 带成果来展示。
> **前置**：已完成 Session 1（认知课）+ Session 2（实战路线）。术语直接用，不重复概念。
> **目标**：每个学员**至少跑通一个场景的最小可工作版本**，并能在 Session 4 展示。

---

## 这本手册解决什么

Session 1 给了概念地图，Session 2 给了路线。Session 3 回答唯一一个问题：

> **概念我都听过，但我今天打开电脑，到底要怎么动手做出一个能跑的东西？**

手册分三段：

| 段 | 内容 | 目标 |
|----|------|------|
| **00-setup** | 环境、国内备选、Hello World | 跑通"我能用上 Claude Code / Cursor" |
| **01-basics** | 5 个最小技巧 | 掌握 Prompt 结构 / Context 预算 / Skill / MCP / Harness 自检 |
| **02-scenarios** | 3 个研发/IT 提效场景 | 选**一个**做到最小可工作版本 |
| **03-deliverables** | 成果展示模板 | 知道 Session 4 要带什么来 |

---

## 时间预算（建议）

| 角色 | 投入 | 产出 |
|------|------|------|
| 第一次过手册 | **6–8 小时**（1 个工作日） | setup + basics 五节 + 选定一个场景跑通 MVP |
| 加深场景 | 再 4–6 小时 | 场景进阶改造（RAG / MCP / Harness 至少一项） |
| 准备展示 | 1–2 小时 | 录屏/截图 + 源码整理 + 坑点记录 |

**底线**：哪怕只跑通 setup + basics + 场景 MVP，也能来 Session 4 展示。

---

## 怎么用这本手册

1. **按顺序过 00-setup**，确认你的 Claude Code / Cursor 能跑、能用国内备选方案。
2. **01-basics 五节都要做**，每节都有"动手任务"——这是场景练习的前置能力。
3. **02-scenarios 三个场景任选一个**深入，不要三个都浅尝。选择指南见 [02-scenarios/README.md](./02-scenarios/README.md)。
4. **03-deliverables 的模板**在动手第一天就先读一遍——知道最终要交付什么，过程才会留痕。

---

## 工具与备选（一句话版）

- **主路径**：Claude Code 订阅 + Cursor 订阅
- **国内备选主推**：Claude Code 直接配置接入 GLM-5.2（智谱 Anthropic-compatible endpoint，无需中转工具）
- 详见 [00-setup/china-alternatives.md](./00-setup/china-alternatives.md)

---

## 三条红线

1. **不上生产**：所有场景默认在本地 / 个人仓库 / 沙箱跑，**不接真实生产系统**（CRM、OA、生产日志、线上工单系统）。需要真实数据时，先脱敏。
2. **不绕过审批**：涉及"自动提交""自动合并""自动回复"等动作时，**必须人在回路（HITL）**，即使技术上能一键自动。
3. **不留密钥**：API Key、Token 写进 `.env`、写进 `~/.claude/settings.json` 的 `env` 段或用 CC Switch 管理；**绝不**写进代码、commit、截图。

---

## 章节索引

- [00-setup/env-setup.md](./00-setup/env-setup.md) — 环境搭建
- [00-setup/china-alternatives.md](./00-setup/china-alternatives.md) — 国内访问备选
- [00-setup/hello-world.md](./00-setup/hello-world.md) — 第一个练习
- [01-basics/01-prompt-structure.md](./01-basics/01-prompt-structure.md) — Prompt 结构
- [01-basics/02-context-budget.md](./01-basics/02-context-budget.md) — Context 预算
- [01-basics/03-skill-writing.md](./01-basics/03-skill-writing.md) — 写一个 Skill
- [01-basics/04-mcp-local.md](./01-basics/04-mcp-local.md) — 本地 MCP Server
- [01-basics/05-harness-checklist.md](./01-basics/05-harness-checklist.md) — Harness 自检清单
- [02-scenarios/README.md](./02-scenarios/README.md) — 场景选择
- [02-scenarios/scenario-1-code-review.md](./02-scenarios/scenario-1-code-review.md)
- [02-scenarios/scenario-2-log-analysis.md](./02-scenarios/scenario-2-log-analysis.md)
- [02-scenarios/scenario-3-ops-ticket.md](./02-scenarios/scenario-3-ops-ticket.md)
- [03-deliverables/showcase-template.md](./03-deliverables/showcase-template.md)

---

## 反馈

手册是 v0.1。跑过程中发现坑、缺步骤、命令失效——记下来，Session 4 一起对账。
