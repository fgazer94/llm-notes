# AI LLM Workshop Topic

> **迁移说明**：本目录从 OntoAgent（AOS）仓库迁移至 `llm-notes` 仓库（2026-06）。
> 迁移时**未带入**：`_vendor/`（第三方仓库副本）、`_archive/`（归档迭代）、`ppt/`（旧 catalog）、客户定制 PPT、`对外演示与视觉设计规范`、timeline-deck 的 `DESIGN-DELIVERY.md` 与 `WIREFRAME-v1.md`（含客户品牌内容）。
> 因此本目录内对这些路径的引用是**历史遗留**，在 `llm-notes` 仓内不再存在；如需查阅原文件，到 AOS 仓库 `docs/topics/ai-llm-workshop/` 下找。

## 定位

面向客户**技术部门**的第一场布道型认知课（约 90 分钟）：用 **AI / LLM 发展史** 的讲法，但每一格用**具体业务部门场景**（主链 + 旁证）串起来，让听众理解概念为何出现、落在本部门意味着什么。

目标不是当场动手做应用，而是建立共同地图，并为后续 PoC、架构与治理讨论打底。

---

## 当前工作方式（2026-06-01 起）

| 优先级 | 文档 | 说明 |
|--------|------|------|
| **1** | **[STORYLINE.md](./STORYLINE.md)** | **故事主线**（90 min 怎么讲、L1–L16） |
| **1b** | **[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)** | **概念全面百科**（Palantir/Ontology、DeepSeek、OpenClaw、Dify、框架… **M/S/A 分级**） |
| **1c** | **[MODEL-ECOSYSTEM.md](./MODEL-ECOSYSTEM.md)** | **模型生态全览**（2022.11 ChatGPT 起 · 类型×开放方式×时间） |
| **1d** | **[CONCEPT-TIMELINE.md](./CONCEPT-TIMELINE.md)** | **概念年表**（1950s—2026 · 时间×背景×论文×◆里程碑） |
| **1e** | **[session-3-hands-on/](./session-3-hands-on/)** | **Session 3 实战手册**（自学+练习）：setup / basics 5 节 / 3 个研发·IT 提效场景（代码 review · 日志分析 · 工单）/ Session 4 展示模板 |
| 2 | **[OUTLINE.md](./OUTLINE.md)** | v1 页级表（49 页 · 主线/可跳） |
| 3 | **[ppt-guizang/index.html](./ppt-guizang/index.html)** | **Web Deck（guizang 重建）** · `ppt-guizang/build.py` |
| 3b | **[timeline-deck/prototype-dial-v2.html](./timeline-deck/prototype-dial-v2.html)** | **纵向时间轴（当前主线）**：表盘 · EN 屏 · **`M` 概念图** · **`O` 全览** · **`S` 讲者** · [CONCEPT-MAP-MODE](./timeline-deck/CONCEPT-MAP-MODE.md) · [OVERVIEW-MODE](./timeline-deck/OVERVIEW-MODE.md) |
| 3c | **[concept-map/](./concept-map/)** | **概念关系图数据**（手工 `graph.json` · `M` 叠加） |
| 3d | [timeline-deck/index.html](./timeline-deck/index.html) | v0 弧线版（**对照 / 已弃用主线**） |
| — | `ppt/` | 旧 catalog 流水线，**已废弃** |
| — | [`_archive/2026-05-ppt-iterations/`](./_archive/2026-05-ppt-iterations/README.md) | 已归档：v0.3–v0.5 叙事稿、文字稿、版本说明 |
| 参考 | [`ppt/reference-assets/`](./ppt/reference-assets/) · [`ppt/OPEN-SOURCE-DECK-REFERENCES.md`](./ppt/OPEN-SOURCE-DECK-REFERENCES.md) | 图示与开源课程对照（仍可用） |
| 评估 | [`_vendor/html-ppt-skill/`](./_vendor/html-ppt-skill/) · [`timeline-deck/HTML-PPT-SKILL-EVAL.md`](./timeline-deck/HTML-PPT-SKILL-EVAL.md) | [html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) 布局 & 演讲者模式 |
| 冻结 | `ppt/index.html`、`ppt/catalog/` | **不再维护**；新 Deck 主线确认后重建或替换 |

---

## 叙事一句话

> **前史约 15% 课时**（数字化→规则→ML→Embedding 铺垫）；**LLM 时代约 65%** — 从 GPT-3 / Prompt 拆到 RAG、Function Call、**ReAct**、**Thinking**、Skills、Harness、MCP 等**概念要全**，并用**营销/销售主链 + 部门旁证**串联。

细节、L1–L16 分节、90 分钟节奏 → 见 **[STORYLINE.md](./STORYLINE.md)**。

---

## 历史材料（勿作当前主线）

- 逐页细纲（早期 28 页）：[`ppt-page-outline.md`](./ppt-page-outline.md) — 仅供对照，服从 `STORYLINE.md`
- 归档叙事：`NARRATIVE-SPINE.md`、`SPEAKER-STORYBOARD.md` 等 → `_archive/2026-05-ppt-iterations/narrative/`
