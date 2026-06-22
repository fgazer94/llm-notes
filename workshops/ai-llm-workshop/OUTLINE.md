# Workshop Deck v1 · 页级大纲

> **生成**：`ppt/build-deck-v1.py` → `ppt/index.html`（49 页）  
> **叙事**：[STORYLINE.md](./STORYLINE.md) · **百科**：[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)

## 屏上标识

| 标识 | 含义 |
|------|------|
| **主线**（绿标） | 90 min 必讲 |
| **相关概念 · 可跳**（灰标） | 串联在主线之间；超时整页跳过 |

## 页码表

| # | 标识 | 章节 | 标题 |
|---|------|------|------|
| 001 | 主线 | 封面 | 销售线索走完 LLM 栈 |
| 002 | 主线 | 开场 | 主线案例：业务泳道 |
| 003 | 主线 | 开场 | 全场 GPS（短前史→LLM→2026） |
| 004 | 主线 | 开场 | 90 分钟：主线 vs 相关概念 |
| 005 | — | Part 0 | 短前史：为何轮到 LLM |
| 006 | 主线 | P0 | 业务计算机化 |
| 007 | 主线 | P1 | 规则与专家系统 |
| 008 | 主线 | P2 | 统计 ML / 烟囱 |
| 009 | 主线 | P3 | Embedding 钩子 |
| 010 | 可跳 | P2 旁证 | 搜索 / 推荐位置 |
| 011 | — | Part 1 | LLM 时代 |
| 012 | 主线 | L1 | Transformer 引子 |
| 013 | 主线 | L2 | GPT-3 / Few-shot |
| 014 | 可跳 | L2 | 闭源 API vs 开源（DeepSeek V3） |
| 015 | 主线 | L3 | 对齐 / ChatGPT |
| 016 | 主线 | L4 | Token / Context / Prompt |
| 017 | 可跳 | L4 | CoT / Structured Output |
| 018 | 主线 | L5 | 幻觉与边界 |
| 019 | 可跳 | L4 | 主流模型生态 |
| 020 | — | Part 2 | RAG：价目与制度 |
| 021 | 主线 | L6 | Embedding 地基 |
| 022 | 主线 | L7 | RAG 管线（七步） |
| 023 | 可跳 | L7 | Palantir Ontology vs RAG |
| 024 | 可跳 | L7 | GraphRAG · Agentic RAG |
| 025 | 可跳 | L7 | VectorDB 产品表 |
| 026 | 可跳 | L7 | Dify PoC |
| 027 | 主线 | L8 | 知道 ≠ 能办 |
| 028 | — | Part 3 | Tool · Agent · Thinking |
| 029 | 主线 | L9 | Function Calling |
| 030 | 主线 | L10 | Agent / ReAct |
| 031 | 可跳 | L10 | 框架对照（LangGraph/CrewAI/AutoGen） |
| 032 | 主线 | L11 | Thinking / DeepSeek R1 |
| 033 | 可跳 | L11 | DeepSeek 产品线 |
| 034 | 可跳 | L11 | ReAct vs Thinking |
| 035 | — | Part 4 | Skills · Harness · MCP |
| 036 | 主线 | L12 | Skills |
| 037 | 主线 | L13 | Context Engineering |
| 038 | 主线 | L14 | Harness |
| 039 | 主线 | L15 | MCP |
| 040 | 可跳 | L15 | A2A |
| 041 | — | Part 5 | 2026 与收束 |
| 042 | 主线 | L16 | 多 Agent |
| 043 | 主线 | L16 | OpenClaw（龙虾） |
| 044 | 可跳 | L16 | Dify / Coze vs Harness |
| 045 | 可跳 | L16 | Computer-use / GUI |
| 046 | 主线 | L16 | L1 / L2 / L3 治理 |
| 047 | 主线 | 收束 | 概念关系图 |
| 048 | 主线 | 演示 | 裸 LLM vs RAG |
| 049 | 主线 | 结束 | 带走三句话 |

**统计**：主线 28 · 相关概念 14 · 章节分隔 7（不计入 90 min 口播时长）

## 重建命令

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/ppt
python3 build-deck-v1.py
# 浏览器打开 index.html；←/→ 翻页
```

旧 v0.5 catalog 仍保留在 `ppt/catalog/`，仅 v1 写入 `index.html`。
