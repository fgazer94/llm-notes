# Concept Map · 待合并清单（NLP 抽取）

> 生成：`python3 03_export_merge_candidates.py` · 日期 2026-06-04
> **不自动写入** [`../graph.json`](../graph.json)。勾选后改 `rebuild-graph.py` 的 `KEEP_COVERAGE_IDS` 或手工编辑。

## 统计

- 手工图节点：119 · 语料中命中：72
- **建议新增节点**：30（Tier A≥50 · B≥35）
- **建议新增边**：8（一端已在手工图，共现≥2）
- 机器可读：`merge-candidates.json`

### 分级

| Tier | 含义 |
|------|------|
| **A** | Glossary 标题词 / 高置信术语 |
| **B** | COVERAGE 粗体 + 多文档短语命中 |

---

## 1. 建议新增节点

| ✓ | Tier | id | label | score | docFreq | 依据 |
|---|------|-----|-------|-------|---------|------|
| [ ] | A | `mcp-server` | MCP Server | 95 | 2 | ms_glossary, coverage_bold, docFreq=2 |
| [ ] | A | `vector-store` | Vector Store | 65 | 1 | ms_glossary, phrase_lexicon |
| [ ] | A | `agent-loop` | Agent Loop | 50 | 1 | ms_glossary |
| [ ] | A | `chunk-chunking` | Chunk / Chunking | 50 | 1 | ms_glossary |
| [ ] | A | `chunk-overlap` | Chunk Overlap | 50 | 1 | ms_glossary |
| [ ] | A | `cosine-similarity` | Cosine Similarity | 50 | 1 | ms_glossary |
| [ ] | A | `document` | Document | 50 | 1 | ms_glossary |
| [ ] | A | `document-loader` | Document Loader | 50 | 1 | ms_glossary |
| [ ] | A | `dpo` | DPO | 50 | 1 | coverage_bold, known_acronym |
| [ ] | A | `embedding-model` | Embedding Model | 50 | 1 | ms_glossary |
| [ ] | A | `few-shot-prompting` | Few-Shot Prompting | 50 | 1 | ms_glossary |
| [ ] | A | `fine-tuning` | Fine-Tuning | 50 | 1 | ms_glossary |
| [ ] | A | `lcel-langchain-expression-language` | LCEL (LangChain Expression Language) | 50 | 1 | ms_glossary |
| [ ] | A | `llm-large-language-model` | LLM (Large Language Model) | 50 | 1 | ms_glossary |
| [ ] | A | `max-tokens` | Max Tokens | 50 | 1 | ms_glossary |
| [ ] | A | `mcp-model-context-protocol` | MCP (Model Context Protocol) | 50 | 1 | ms_glossary |
| [ ] | A | `memory` | Memory | 50 | 1 | ms_glossary |
| [ ] | A | `metadata` | Metadata | 50 | 1 | ms_glossary |
| [ ] | A | `mmr-maximum-marginal-relevance` | MMR (Maximum Marginal Relevance) | 50 | 1 | ms_glossary |
| [ ] | A | `output-parser` | Output Parser | 50 | 1 | ms_glossary |
| [ ] | A | `prompt-template` | Prompt Template | 50 | 1 | ms_glossary |
| [ ] | A | `provider` | Provider | 50 | 1 | ms_glossary |
| [ ] | A | `rag-retrieval-augmented-generation` | RAG (Retrieval Augmented Generation) | 50 | 1 | ms_glossary |
| [ ] | A | `rate-limit` | Rate Limit | 50 | 1 | ms_glossary |
| [ ] | A | `react-pattern` | ReAct Pattern | 50 | 1 | ms_glossary |
| [ ] | A | `retriever` | Retriever | 50 | 1 | ms_glossary |
| [ ] | A | `semantic-search` | Semantic Search | 50 | 1 | ms_glossary |
| [ ] | A | `streaming` | Streaming | 50 | 1 | ms_glossary |
| [ ] | A | `text-splitter` | Text Splitter | 50 | 1 | ms_glossary |
| [ ] | A | `zod-schema` | Zod Schema | 50 | 1 | ms_glossary |

---

## 2. 建议新增边（连到现有主线）

| ✓ | from | to | type | weight | 说明 |
|---|------|-----|------|--------|------|
| [ ] | `rag` (✓) | `retrieval-augmented-generation` (NEW) | related | 5 | co-occur×5, hub |
| [ ] | `embedding` (✓) | `vector-store` (NEW) | related | 2 | co-occur×2, hub, ms_glossary_peer |
| [ ] | `anthropic` (✓) | `tool-calling` (NEW) | related | 2 | co-occur×2, hub |
| [ ] | `embedding` (✓) | `retrieval-augmented-generation` (NEW) | related | 2 | co-occur×2, hub |
| [ ] | `function-calling` (✓) | `tool-calling` (NEW) | related | 2 | co-occur×2, hub |
| [ ] | `harness` (✓) | `tool-calling` (NEW) | related | 2 | co-occur×2, hub |
| [ ] | `mcp` (✓) | `retrieval-augmented-generation` (NEW) | related | 2 | co-occur×2, hub |
| [ ] | `mcp` (✓) | `tool-calling` (NEW) | related | 2 | co-occur×2, hub |

---

## 3. 备选观察（语料命中、未达 Tier A/B 阈值）

| id | label | score | docFreq |
|-----|-------|-------|---------|
| `action-type` | Action Type | 35 | 1 |
| `agentgpt` | AgentGPT | 35 | 1 |
| `agentscope` | AgentScope | 35 | 1 |
| `ai-pc-npu` | AI PC / NPU | 35 | 1 |
| `aip` | AIP | 35 | 1 |
| `aip-agent` | AIP Agent | 35 | 1 |
| `aip-agents` | AIP Agents | 35 | 1 |
| `autoagent` | AutoAgent | 35 | 1 |
| `autogen-ag2` | AutoGen / AG2 | 35 | 1 |
| `autogen-studio` | AutoGen Studio | 35 | 1 |
| `autogpt` | AutoGPT | 35 | 1 |
| `babyagi` | BabyAGI | 35 | 1 |
| `bm25` | BM25 | 35 | 1 |
| `claude-extended-thinking` | Claude extended thinking | 35 | 1 |
| `coder` | Coder | 35 | 1 |
| `computer-use-gui-agent` | Computer Use / GUI Agent | 35 | 1 |
| `deepseek-api` | DeepSeek API | 35 | 1 |
| `deepseek-coder-coder-v2` | DeepSeek-Coder / Coder-V2 | 35 | 1 |
| `devin-coding-agent` | Devin / coding agent | 35 | 1 |
| `dify-agent` | Dify Agent | 35 | 1 |
| `dspy` | DSPy | 35 | 1 |
| `few-shot-zero-shot` | Few-shot / Zero-shot | 35 | 1 |
| `flowise` | Flowise | 35 | 1 |
| `gateway` | Gateway | 35 | 1 |
| `gotham` | Gotham | 35 | 1 |

*（另有 69 条见 `merge-candidates.json` → `watchlist`）*

---

## 4. 手工图未在语料出现的节点（供补语料或保留）

```
1956, 1976, 2012, 2013, 2015, 2017, 2020-gpt3, 2020-rag, 2020-scaling, 2021-clip, 2022-chatgpt, 2022-cot, 2022-react, 2022-sd, 2023-gpt4, 2023-sandbox, 2023-tools, 2024-4o, 2024-mcp, 2024-o1, 2025-r1, 2026-hermes, 2026-openclaw, alibaba, baidu, chatglm, computer-use, coze, deepseek-v3, glm, google, hallucination, kg, l3-deployment-tiers, langfuse, langsmith, llamaindex-agents, microsoft, mistral, multi-query
…
```

---

## 5. 合并步骤

1. 勾选上表要纳入的 `id`
2. 写入 [`../rebuild-graph.py`](../rebuild-graph.py) → `KEEP_COVERAGE_IDS`
3. `python3 ../rebuild-graph.py && python3 ../enrich-graph.py`
4. 手工边可写入 `graph.json` 或扩展 `rebuild-graph.py` 的 `CLUSTER_EDGES`

