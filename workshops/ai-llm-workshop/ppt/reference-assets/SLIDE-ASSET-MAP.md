# 页码 ↔ 参考素材映射（完整 AI/LLM 叙事）

> 叙事主轴：[NARRATIVE-SPINE.md](../NARRATIVE-SPINE.md)  
> 路径前缀：`reference-assets/curated/`（或构建时 `ppt/static/ref/`）

## 案例锚点（全场回调）

屏上固定句建议：

> **一条销售线索：CRM → 价目/方案 → 审批 → 复盘 —— 每一代技术多自动一段。**

---

## 按五幕映射（非仅 RAG）

### 幕 0 · 案例与地图

| 页 | 建议素材 | 文件 |
|----|----------|------|
| **P004** | **主线案例**（自绘 CRM 泳道即可） | — |
| P005–006 | 可选：LLM 开发整体流程 | `llm-universe/C1-4-flow_chart.png` |
| P005 | 五层变化（自绘为主） | — |
| P010 | 全场地图（自绘时间线） | 可参考 `llm-universe/C1-1-LLMs_0925_final.png` 作副线锚点 |
| P011–012 | 开源模型时间线 / 生态 | `llm-universe/C1-1-Summary_of_Open_Source_LLM.png` |

### 幕 1 · 理解：规则 → ML → Embedding

| 页 | 建议素材 | 文件 / 来源 |
|----|----------|-------------|
| P015–016 | 规则/专家系统（自绘） | — |
| P017 | 混合链路（自绘） | 表述参考 `llm-universe` C6 案例架构 |
| P018 | ML vs 规则（自绘对比） | — |
| P023 | 深度学习拐点 | `so-large-lm/` 训练/架构图任选 |
| P026 | Embedding 语义相近 | `llm-universe/C3-1-embedding.png`, `C3-2-similar.png` |
| P027 | 烟囱式（自绘） | — |

### 幕 2 · 语言接口：Transformer → 产品化

| 页 | 建议素材 | 文件 |
|----|----------|------|
| P029–030 | Attention / Transformer | **`static/ref/transformer.png`**, `transformer-self-attention.png`（Jalammar） |
| P031–032 | BERT/GPT、GPT 系列 | `llm-universe/C1-1-GPT_series.png` |
| P033 | Scaling Law | `llm-universe/C1-1-Scaling_law.png` |
| P050 | ChatGPT 产品化 | `llm-universe/C1-1-ChatGPT.png` |
| P044–049 | Prompt（合并页时） | `dive-into-llms/dive-into-prompting.pdf` 备课 |

### 幕 3 · 记忆：生态（简）+ RAG

| 页 | 建议素材 | 文件 |
|----|----------|------|
| P054–064 | 厂商（Logo 墙为主） | `llm-universe/C1-1-Summary_of_Open_Source_LLM.png` |
| P066 | RAG 动机 | `llm-universe/C1-1-RAG.png` 或 `C1-2-RAG.png` |
| **P066b（建议新增）** | **RAG 四阶段总图** | **`llm-universe/C1-2-RAG.png`**（数据处理→检索→增强→生成） |
| P067–073 | 七步分镜 | `llm-universe/C5-3-rag.png`, `C6-1-rag.png`, `C6-1-structure.jpg` |
| P077 | 评测 | `llm-universe/C5-1-eval.png` |

### 幕 4 · 行动：Agent

| 页 | 建议素材 | 文件 |
|----|----------|------|
| P081–087 | Tool / Agent / MCP / A2A | **`static/ref/react-agent-mcp-local-tools.png`** + **`react-task-llm-tools-loop.gif`**; `tool.png`; **`protocols/mcp-medium-architecture.png`** + `anthropic-mcp-intro-hero.png`; **`protocols/a2a-plainenglish-overview.png`**（A2A 主架构 · Piyush Agnihotri Medium） |
| **P088** | **OpenClaw（龙虾）** | `openclaw/openclaw-logo-text.svg`, `pixel-lobster.svg`；README 架构可截屏 |
| **P089** | 2026 热点 | `hands-on-llm/reasoning.png`；`dive-into-llms/ch11` PDF（GUI Agent 备料） |
| P094 | Cursor 等 | 产品截图需自行截取或使用官方 press kit |

### 幕 5 · 治理与演示

| 页 | 建议素材 | 文件 |
|----|----------|------|
| P099–106 | 落地/治理（自绘金字塔） | — |
| P108 | 裸 LLM vs RAG | `llm-universe/C6-1-Start.png`, `C6-1-QA.png`（若已复制） |
| P114 | 收束时间线 | 同 P011 地图 |

---

## Hands-On LLM · bonus 图（概念加强）

| 概念 | 文件 |
|------|------|
| MoE | `hands-on-llm/moe.png`, `bonus_moe.png` |
| 量化 | `hands-on-llm/quant.png` |
| 推理模型 | `hands-on-llm/reasoning.png` |
| Agent / ReAct | `static/ref/react-agent-mcp-local-tools.png`, `react-task-llm-tools-loop.gif` · 备 `so-large-lm/agent.png`, `hands-on-llm/bonus_agents.png` |
| CoT | `static/ref/cot-zero-shot-promptingguide.png`, `cot-mas-reagent-comparison.png` · 备：`cot-zero-shot.svg`, `dive-into-llms/understanding-CoT.png` |
| GraphRAG | `protocols/graphrag-indexing.svg` |
| Ontology | `enterprise/palantir-ontology-concept.svg` |

---

## 增补素材脚本

```bash
bash ppt/scripts/sync-reference-repos.sh
bash ppt/scripts/sync-reference-assets.sh
bash ppt/scripts/fetch-supplemental-assets.sh   # Jalammar Transformer PNG
```

## 待办（构建管线）

- [ ] `sync-reference-assets.sh` → `ppt/static/ref/` 供 `index.html` 相对路径引用
- [ ] `build-deck.py` 支持 `SlideSpec.ref_image: str` 相对 `static/ref/`
