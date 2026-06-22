# AI / LLM 概念图谱 · Review 清单

> **用途**：供维护者 Review 当前 `graph.json` 的节点与边。
> **原则**：`label` / 图谱显示 **仅英文**；中文只在 `·` 后作对照（同一事物不拆两节点）。
> **生成**：`python3 concept-map/export-graph-review.py`

- **节点**：181 · **边**：52 · **可跳转年表**：40

---

## 图例

| 边类型 | 含义 |
|--------|------|
| `depends_on` | 依赖 ↑ |
| `leads_to` | 引出 → |
| `parallel` | 并列 ↔ |
| `part_of` | 子概念 ⊂ |
| `related` | 相关 |

| 节点标记 | 含义 |
|----------|------|
| `core` / `key` / `sub` | 年表 ◆ / ★ / 子概念 |
| `cov-M/S/A` | CONCEPT-COVERAGE 分级 |
| `deck:…` | 双击可跳转年表页 |

## ⚠️ 疑似重复（同义多 id，Review 时建议合并）

- **expert system**: `1976` (Expert System/专家系统), `expert-system` (Expert System/专家系统)
- **deep learning**: `2012` (Deep Learning/深度学习复兴), `deep-learning` (Deep Learning/深度学习)
- **transformer**: `2017` (Transformer/), `transformer` (Transformer/注意力架构)
- **rag**: `2020-rag` (RAG/检索增强生成), `rag` (RAG/检索增强生成)
- **scaling laws**: `2020-scaling` (Scaling Laws/缩放定律), `scaling-laws` (Scaling Laws/缩放定律)
- **gpt 3**: `2020-gpt3` (GPT-3/大语言模型破圈), `gpt-3` (GPT-3/大模型规模化)
- **react**: `2022-react` (ReAct/Reason + Act), `react` (ReAct/推理与行动交替)
- **chain of thought**: `2022-cot` (Chain-of-Thought/思维链), `chain-of-thought` (Chain-of-Thought/)
- **chatgpt**: `2022-chatgpt` (ChatGPT/对齐), `chatgpt` (ChatGPT/对话式产品破圈)
- **function calling**: `2023-tools` (Function Calling/工具调用), `function-calling` (Function Calling/工具调用)
- **deepseek r1**: `2025-r1` (DeepSeek-R1/开源推理链), `deepseek-r1` (DeepSeek R1/开源推理模型)
- **openclaw**: `2026-openclaw` (OpenClaw/个人 IM 助理), `openclaw` (OpenClaw/渠道个人助理现象)
- **测试时计算**: `test-time-compute` (Test-time Compute/测试时计算), `测试时计算` (/测试时计算)

---

## 一、概念节点（按时代）

### Part 0 · 1950s—2005

- **Artificial Intelligence** · 人工智能 (`1956.08 · part-0 · core · deck:1956`) `1956`
- **Expert System** · 专家系统 (`1976.00 · part-0 · core · deck:1976`) `1976`
- **Expert System** · 专家系统 (`1976.00 · part-0 · core · deck:1976`) `expert-system`
- **Rule Engine** · 规则引擎 (`1985.00 · part-0 · key · deck:rule-engine`) `rule-engine`
- **Machine Learning** · 统计机器学习 (`1995.00 · part-0 · key · deck:machine-learning`) `machine-learning`
- **Web Search** · 搜索排序 (`1998.00 · part-0 · key · deck:web-search`) `web-search`
- **Business Digitalization** · 业务计算机化 (`1990.00 · part-0 · ref`) `business-digitalization`

### Part 1 · 2006—2016

- **Deep Learning** · 深度学习复兴 (`2012.09 · part-1 · core · deck:2012`) `2012`
- **Word Embeddings** · 词向量 (`2013.01 · part-1 · core · deck:2013`) `2013`
- **Knowledge Distillation** · 知识蒸馏 (`2015.00 · part-1 · core · deck:2015`) `2015`
- **Deep Learning** · 深度学习 (`2012.00 · part-1 · key · deck:2012`) `deep-learning`
- **Embedding** · 向量表示 (`2013.00 · part-1 · key · deck:2013`) `embedding`

### Part 2 · 2017—2021

- **Transformer** (`2017.06 · part-2 · core · deck:2017`) `2017`
- **Transformer** · 注意力架构 (`2017.06 · part-2 · core · deck:2017`) `transformer`
- **Scaling Laws** · 缩放定律 (`2020.01 · part-2 · core · deck:2020-scaling`) `2020-scaling`
- **GPT-3** · 大语言模型破圈 (`2020.05 · part-2 · core · deck:2020-gpt3`) `2020-gpt3`
- **GPT-3** · 大模型规模化 (`2020.05 · part-2 · core · deck:2020-gpt3`) `gpt-3`
- **RAG** · 检索增强生成 (`2020.10 · part-2 · core · deck:2020-rag`) `2020-rag`
- **CLIP** · 图文统一嵌入 (`2021.01 · part-2 · core · deck:2021-clip`) `2021-clip`
- **Scaling Laws** · 缩放定律 (`2020.01 · part-2 · key · deck:2020-scaling`) `scaling-laws`
- **RLHF** · 人类反馈强化学习 (`2022.00 · part-2 · key`) `rlhf`
- **SFT** · 监督微调 (`2022.00 · part-2 · key`) `sft`
- **Open Weights** · 开源权重 (`2023.00 · part-2 · key`) `open-weights`
- **In-Context Learning** · 上下文学习 (`2020.05 · part-2 · sub`) `in-context-learning`

### Part 3 · 2022—2023

- **RAG** · 检索增强生成 (`2020.00 · part-3 · core · deck:2020-rag`) `rag`
- **ReAct** · 推理与行动交替 (`2022.00 · part-3 · core · deck:2022-react`) `react`
- **Chain-of-Thought** · 思维链 (`2022.01 · part-3 · core · deck:2022-cot`) `2022-cot`
- **Stable Diffusion** · 开源文生图 (`2022.08 · part-3 · core · deck:2022-sd`) `2022-sd`
- **ReAct** · Reason + Act (`2022.10 · part-3 · core · deck:2022-react`) `2022-react`
- **ChatGPT** · 对齐 (`2022.11 · part-3 · core · deck:2022-chatgpt`) `2022-chatgpt`
- **ChatGPT** · 对话式产品破圈 (`2022.11 · part-3 · core · deck:2022-chatgpt`) `chatgpt`
- **Agent** · 智能体 (`2023.00 · part-3 · core`) `agent`
- **Function Calling** · 工具调用 (`2023.00 · part-3 · core · deck:2023-tools`) `function-calling`
- **GPT-4** · Frontier 闭源 (`2023.03 · part-3 · core · deck:2023-gpt4`) `2023-gpt4`
- **Function Calling** · 工具调用 (`2023.06 · part-3 · core · deck:2023-tools`) `2023-tools`
- **Agent Sandbox** · 代码沙箱 (`2023.07 · part-3 · core · deck:2023-sandbox`) `2023-sandbox`
- **Citation Grounding** · 引用与有据 (`2022.00 · part-3 · key`) `citation-grounding`
- **Context Window** · 上下文窗口 (`2022.00 · part-3 · key`) `context-window`
- **Hallucination** · 幻觉 (`2022.00 · part-3 · key`) `hallucination`
- **Prompt Engineering** · 提示工程 (`2022.00 · part-3 · key`) `prompt-engineering`
- **Token** · 词元与计费 (`2022.00 · part-3 · key`) `token`
- **Chunking** · 文档分块 (`2022.00 · part-3 · sub`) `chunking`
- **Hybrid Search** · 混合检索 (`2022.00 · part-3 · sub`) `hybrid-search`
- **Rerank** · 重排序 (`2022.00 · part-3 · sub`) `rerank`

### Part 4 · 2024—2026

- **Harness** · 运行外壳 (`2024.00 · part-4 · core`) `harness`
- **MCP** · 模型上下文协议 (`2024.00 · part-4 · core · deck:2024-mcp`) `mcp`
- **GPT-4o** · 原生多模态 (`2024.05 · part-4 · core · deck:2024-4o`) `2024-4o`
- **Reasoning Models** · 推理模型 (`2024.09 · part-4 · core · deck:2024-o1`) `2024-o1`
- **Model Context Protocol** · 工具连接协议 (`2024.11 · part-4 · core · deck:2024-mcp`) `2024-mcp`
- **DeepSeek-R1** · 开源推理链 (`2025.01 · part-4 · core · deck:2025-r1`) `2025-r1`
- **OpenClaw** · 个人 IM 助理 (`2026.01 · part-4 · core · deck:2026-openclaw`) `2026-openclaw`
- **Hermes Agent** · 持久记忆 Agent (`2026.02 · part-4 · core · deck:2026-hermes`) `2026-hermes`
- **Context Engineering** · 上下文工程 (`2024.00 · part-4 · key`) `context-engineering`
- **L3 Deployment Tiers** · L1/L2/L3 落地分层 (`2024.00 · part-4 · key`) `l3-deployment-tiers`
- **OpenAI o1** · 推理系列模型 (`2024.00 · part-4 · key · deck:2024-o1`) `openai-o1`
- **Skills** · 能力包 (`2024.00 · part-4 · key`) `skills`
- **Test-time Compute** · 测试时计算 (`2024.00 · part-4 · key`) `test-time-compute`
- **DeepSeek R1** · 开源推理模型 (`2025.01 · part-4 · key · deck:2025-r1`) `deepseek-r1`
- **OpenClaw** · 渠道个人助理现象 (`2026.00 · part-4 · key · deck:2026-openclaw`) `openclaw`
- **Human-in-the-Loop** · 人在回路 (`2024.00 · part-4 · sub`) `human-in-the-loop`

### 未标注时代（多为 COVERAGE 词条）

- **3-5** (`coverage · cov-S · 模型与训练`) `3-5`
- **企业微信-智能助手** · 企业微信智能助手 (`coverage · cov-S · 产品形态`) `企业微信-智能助手`
- **企业版** · 企业版 (`coverage · cov-S · 模型与训练`)
- **企业选型** · 企业选型 (`coverage · cov-S · 低代码-工作流与-auto-产品`)
- **全参微调** · 全参微调 (`coverage · cov-S · 模型与训练`)
- **合规** · 合规 (`coverage · cov-S · 基础设施与治理`)
- **多模态** · 多模态 (`coverage · cov-S · 模型与训练`)
- **安全护栏** · 安全护栏 (`coverage · cov-S · 基础设施与治理`)
- **微信渠道** · 微信渠道 (`coverage · cov-S · 产品形态`)
- **成本归因** · 成本归因 (`coverage · cov-S · 基础设施与治理`)
- **扫描件** · 扫描件 (`coverage · cov-S · rag-与知识工程`)
- **文档向量** · 文档向量 (`coverage · cov-S · 企业数据-本体与-palantir-线`)
- **文档质量** · 文档质量 (`coverage · cov-S · rag-与知识工程`)
- **本地跑开源权重** · 本地跑开源权重 (`coverage · cov-S · 基础设施与治理`)
- **测试时计算** · 测试时计算 (`coverage · cov-S · 推理与-thinking`)
- **等保** · 等保 (`coverage · cov-S · 基础设施与治理`)
- **结构化对象关系** · 结构化对象关系 (`coverage · cov-S · 企业数据-本体与-palantir-线`)
- **蒸馏** · 蒸馏 (`coverage · cov-S · 模型与训练`)
- **行业监管** · 行业监管 (`coverage · cov-S · 基础设施与治理`)
- **表格** · 表格 (`coverage · cov-S · rag-与知识工程`)
- **规划器-执行器** · 规划器执行器 (`coverage · cov-S · agent-工具与协议`) `规划器-执行器`
- **越狱** · 越狱 (`coverage · cov-S · llm-使用层`)
- **钉钉** · 钉钉 (`coverage · cov-S · 产品形态`)
- **长上下文** · 长上下文 (`coverage · cov-S · 模型与训练`)
- **领域微调** · 领域微调 (`coverage · cov-S · 模型与训练`)
- **飞书** · 飞书 (`coverage · cov-S · 产品形态`)
- **黄金集** · 黄金集 (`coverage · cov-S · rag-与知识工程`)
- **A2A** (`coverage · cov-S · agent-工具与协议`) `a2a`
- **AG2** (`coverage · cov-S · agent-工具与协议`) `ag2`
- **AIP** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `aip`
- **Action** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `action`
- **Agentic RAG** (`coverage · cov-S · rag-与知识工程`) `agentic-rag`
- **AutoGen** (`coverage · cov-S · agent-工具与协议`) `autogen`
- **Bisheng** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `bisheng`
- **CLI Agent** (`coverage · cov-S · 产品形态`) `cli-agent`
- **CSV/ Text-to-SQL** · 数据库 (`coverage · cov-S · rag-与知识工程`) `csv-text-to-sql`
- **Chain-of-Thought** (`coverage · cov-S · llm-使用层`) `chain-of-thought`
- **Chain-of-Thought CoT** · （） (`coverage · cov-S · llm-使用层`) `chain-of-thought-cot`
- **ChatGLM** (`coverage · cov-S · 模型与训练`) `chatglm`
- **Chroma** (`coverage · cov-S · rag-与知识工程`) `chroma`
- **Claude 3** (`coverage · cov-S · 模型与训练`) `claude`
- **Claude Code** (`coverage · cov-S · 产品形态`) `claude-code`
- **Claude Tool Use** (`coverage · cov-S · agent-工具与协议`) `claude-tool`
- **Cody** (`coverage · cov-S · 产品形态`) `cody`
- **Computer Use** (`coverage · cov-S · agent-工具与协议`) `computer-use`
- **Constitutional AI** (`coverage · cov-S · 模型与训练`) `constitutional-ai`
- **Coze /** · 扣子 (`coverage · cov-S · 低代码-工作流与-auto-产品`) `coze`
- **CrewAI** (`coverage · cov-S · agent-工具与协议`) `crewai`
- **Cursor** (`coverage · cov-S · 产品形态`) `cursor`
- **DeepSeek-V3** (`coverage · cov-S · 模型与训练`) `deepseek-v3`
- **Dify** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `dify`
- **FAISS** (`coverage · cov-S · rag-与知识工程`) `faiss`
- **FastGPT** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `fastgpt`
- **GLM** · 智谱 (`coverage · cov-S · 模型与训练`) `glm`
- **Gemini 1.5** (`coverage · cov-S · 模型与训练`) `gemini`
- **GitHub Copilot** (`coverage · cov-S · 产品形态`) `github-copilot`
- **Gotham** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `gotham`
- **GraphRAG** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `graphrag`
- **Guardrails** (`coverage · cov-S · 基础设施与治理`) `guardrails`
- **HyDE** (`coverage · cov-S · rag-与知识工程`) `hyde`
- **JSON mode** (`coverage · cov-S · llm-使用层`) `json-mode`
- **KG** · 知识图谱 (`coverage · cov-S · 企业数据-本体与-palantir-线`) `kg`
- **LCEL** (`coverage · cov-S · agent-工具与协议`) `lcel`
- **LLM-as-judge** (`coverage · cov-S · rag-与知识工程`) `llm-as-judge`
- **LangChain** (`coverage · cov-S · rag-与知识工程`) `langchain`
- **LangGraph** (`coverage · cov-S · agent-工具与协议`) `langgraph`
- **LangSmith** · 观测 (`coverage · cov-S · 基础设施与治理`) `langsmith`
- **Langfuse** (`coverage · cov-S · 基础设施与治理`) `langfuse`
- **Langfuse / LangSmith** (`coverage · cov-S · 基础设施与治理`) `langfuse-langsmith`
- **Link** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `link`
- **Llama 2** (`coverage · cov-S · 模型与训练`) `llama`
- **Llama Guard** (`coverage · cov-S · 基础设施与治理`) `llama-guard`
- **LlamaIndex** (`coverage · cov-S · rag-与知识工程`) `llamaindex`
- **LlamaIndex Agents** (`coverage · cov-S · agent-工具与协议`) `llamaindex-agents`
- **LoRA/QLoRA** (`coverage · cov-S · 模型与训练`) `lora-qlora`
- **M365** (`coverage · cov-S · 产品形态`) `m365`
- **Make + AI** · 节点 (`coverage · cov-S · 低代码-工作流与-auto-产品`) `make-ai`
- **MaxKB** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `maxkb`
- **Meta** · 开源生态 (`coverage · cov-S · 模型与训练`) `meta`
- **Microsoft Copilot** (`coverage · cov-S · 产品形态`) `microsoft-copilot`
- **Milvus** (`coverage · cov-S · rag-与知识工程`) `milvus`
- **Mistral** (`coverage · cov-S · 模型与训练`) `mistral`
- **Mixtral** (`coverage · cov-S · 模型与训练`) `mixtral`
- **MoE** (`coverage · cov-S · 模型与训练`) `moe`
- **Multi-query** (`coverage · cov-S · rag-与知识工程`) `multi-query`
- **Object** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `object`
- **Ollama** (`coverage · cov-S · 基础设施与治理`) `ollama`
- **Ontology /** · 企业本体 (`coverage · cov-S · 企业数据-本体与-palantir-线`) `ontology`
- **OpenAI Agents SDK** (`coverage · cov-S · agent-工具与协议`) `openai-agents`
- **OpenAI Assistants API** (`coverage · cov-S · agent-工具与协议`) `openai-assistants`
- **OpenClaw Gateway** · 本地 (`coverage · cov-S · 产品形态`) `openclaw-gateway`
- **PDF** (`coverage · cov-S · rag-与知识工程`) `pdf`
- **PII/** · 脱敏 (`coverage · cov-S · llm-使用层`) `pii`
- **Palantir Foundry** (`coverage · cov-S · 企业数据-本体与-palantir-线`) `palantir-foundry`
- **Perplexity** (`coverage · cov-S · 产品形态`) `perplexity`
- **Pinecone** (`coverage · cov-S · rag-与知识工程`) `pinecone`
- **Plan-and-Execute** (`coverage · cov-S · agent-工具与协议`) `plan-and-execute`
- **Prompt Injection** (`coverage · cov-S · llm-使用层`) `prompt-injection`
- **Qdrant** (`coverage · cov-S · rag-与知识工程`) `qdrant`
- **Query Rewriting** (`coverage · cov-S · rag-与知识工程`) `query-rewriting`
- **Qwen** · 通义 (`coverage · cov-S · 模型与训练`) `qwen`
- **RAGAS** (`coverage · cov-S · rag-与知识工程`) `ragas`
- **RPA** (`coverage · cov-S · agent-工具与协议`) `rpa`
- **Ragflow** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `ragflow`
- **Runnable** (`coverage · cov-S · agent-工具与协议`) `runnable`
- **SGLang** · 推理服务 (`coverage · cov-S · 基础设施与治理`) `sglang`
- **Structured Output** (`coverage · cov-S · llm-使用层`) `structured-output`
- **Swarm** (`coverage · cov-S · agent-工具与协议`) `swarm`
- **TGI** (`coverage · cov-S · 基础设施与治理`) `tgi`
- **Temperature** (`coverage · cov-S · llm-使用层`) `temperature`
- **Weaviate** (`coverage · cov-S · rag-与知识工程`) `weaviate`
- **Windsurf** (`coverage · cov-S · 产品形态`) `windsurf`
- **Workflow** (`coverage · cov-S · agent-工具与协议`) `workflow`
- **Zapier** (`coverage · cov-S · 低代码-工作流与-auto-产品`) `zapier`
- **n8n** (`coverage · cov-S · 低代码-工作流与-auto-产品`)
- **o3** · 推理系列 (`coverage · cov-S · 推理与-thinking`)
- **pgvector** (`coverage · cov-S · rag-与知识工程`)
- **runs** (`coverage · cov-S · agent-工具与协议`)
- **threads** (`coverage · cov-S · agent-工具与协议`)
- **top-p** (`coverage · cov-S · llm-使用层`)
- **vLLM** (`coverage · cov-S · 基础设施与治理`) `vllm`

---

## 二、关系边（全量）

| 从（英 · 中） | 关系 | 到（英 · 中） | 说明 |
|----------------|------|----------------|------|
| Artificial Intelligence · 人工智能 | 依赖 ↑ | Expert System · 专家系统 | Appendix D chain |
| Knowledge Distillation · 知识蒸馏 | 依赖 ↑ | DeepSeek-R1 · 开源推理链 | Appendix D chain |
| Agent · 智能体 | 依赖 ↑ | Harness · 运行外壳 | 无 Harness 勿谈投产 |
| Context Engineering · 上下文工程 | 依赖 ↑ | Function Calling · 工具调用 | 编排工具返回 |
| Context Engineering · 上下文工程 | 依赖 ↑ | RAG · 检索增强生成 | 编排检索片段 |
| Context Window · 上下文窗口 | 依赖 ↑ | RAG · 检索增强生成 | 片段+工具占预算 |
| Embedding · 向量表示 | 依赖 ↑ | RAG · 检索增强生成 | 索引与提问同模型 |
| Scaling Laws · 缩放定律 | 依赖 ↑ | GPT-3 · 大模型规模化 | 规模前提 |
| Artificial Intelligence · 人工智能 | 引出 → | Expert System · 专家系统 | Appendix D chain |
| Agent · 智能体 | 引出 → | Skills · 能力包 | 能力包复用 |
| Business Digitalization · 业务计算机化 | 引出 → | Expert System · 专家系统 | 数据在系统里但仍靠人搬 |
| ChatGPT · 对话式产品破圈 | 引出 → | Token · 词元与计费 | 进入使用层 |
| Deep Learning · 深度学习 | 引出 → | Embedding · 向量表示 | 稠密向量表示 |
| Embedding · 向量表示 | 引出 → | Transformer · 注意力架构 | 通向统一语言核心 |
| Expert System · 专家系统 | 引出 → | Machine Learning · 统计机器学习 | 规则写不完→从数据学 |
| Function Calling · 工具调用 | 引出 → | Agent · 智能体 | 多步与状态 |
| GPT-3 · 大模型规模化 | 引出 → | SFT · 监督微调 | 行为飘→要对齐 |
| Hallucination · 幻觉 | 引出 → | Function Calling · 工具调用 | 必须可验证 |
| Hallucination · 幻觉 | 引出 → | RAG · 检索增强生成 | 必须有据 |
| Harness · 运行外壳 | 引出 → | L3 Deployment Tiers · L1/L2/L3 落地分层 | 治理分层 |
| Machine Learning · 统计机器学习 | 引出 → | Deep Learning · 深度学习 | 表示学习突破 |
| Prompt Engineering · 提示工程 | 引出 → | Context Engineering · 上下文工程 | 工程化升级版 L13 |
| RAG · 检索增强生成 | 引出 → | Function Calling · 工具调用 | 知道≠能办 |
| RLHF · 人类反馈强化学习 | 引出 → | ChatGPT · 对话式产品破圈 | 对齐产品化 |
| Transformer · 注意力架构 | 引出 → | GPT-3 · 大模型规模化 | 预训练+续写路线 |
| GPT-3 · 大模型规模化 | 并列 ↔ | Open Weights · 开源权重 | API vs 开源权重 |
| RAG · 检索增强生成 | 并列 ↔ | Function Calling · 工具调用 | 文档 vs API 常并用 |
| ReAct · 推理与行动交替 | 并列 ↔ | Test-time Compute · 测试时计算 | 外挂循环 vs 内化推理 |
| Rule Engine · 规则引擎 | 并列 ↔ | Harness · 运行外壳 | 规则与 LLM 并存 |
| SFT · 监督微调 | 并列 ↔ | RLHF · 人类反馈强化学习 | SFT + RLHF/DPO |
| Agent · 智能体 | 子概念 ⊂ | ReAct · 推理与行动交替 | Thought-Action-Obs |
| Expert System · 专家系统 | 子概念 ⊂ | Rule Engine · 规则引擎 | 规则引擎落地 |
| GPT-3 · 大模型规模化 | 子概念 ⊂ | In-Context Learning · 上下文学习 | Few-shot 在 Prompt |
| Harness · 运行外壳 | 子概念 ⊂ | Human-in-the-Loop · 人在回路 | 改价须人批 |
| RAG · 检索增强生成 | 子概念 ⊂ | Chunking · 文档分块 | 切片 |
| RAG · 检索增强生成 | 子概念 ⊂ | Citation Grounding · 引用与有据 | 强制引用 |
| RAG · 检索增强生成 | 子概念 ⊂ | Hybrid Search · 混合检索 | BM25+向量 |
| RAG · 检索增强生成 | 子概念 ⊂ | Rerank · 重排序 | 精排 |
| Test-time Compute · 测试时计算 | 子概念 ⊂ | DeepSeek R1 · 开源推理模型 | R1 开源推理 |
| Test-time Compute · 测试时计算 | 子概念 ⊂ | OpenAI o1 · 推理系列模型 | o 系列 |
| Agent · 智能体 | 相关 | DeepSeek R1 · 开源推理模型 | Planner R1 + 小模型执行 |
| ChatGPT · 对话式产品破圈 | 相关 | Hallucination · 幻觉 | 无企业私有政策 |
| Context Window · 上下文窗口 | 相关 | Prompt Engineering · 提示工程 | 装进模型的信息设计 |
| Expert System · 专家系统 | 相关 | Harness · 运行外壳 | 可解释审批仍重要 |
| Harness · 运行外壳 | 相关 | MCP · 模型上下文协议 | MCP 不含审批 |
| Machine Learning · 统计机器学习 | 相关 | Web Search · 搜索排序 | 搜索/推荐第一批后台 AI |
| MCP · 模型上下文协议 | 相关 | OpenClaw · 渠道个人助理现象 | 渠道个人助理现象 |
| OpenClaw · 渠道个人助理现象 | 相关 | L3 Deployment Tiers · L1/L2/L3 落地分层 | 个人效率 vs 生产流程 |
| Skills · 能力包 | 相关 | MCP · 模型上下文协议 | 能力单元 vs 连接层 |
| Token · 词元与计费 | 相关 | Context Window · 上下文窗口 | 共享上下文预算 |
| Transformer · 注意力架构 | 相关 | Scaling Laws · 缩放定律 | 规模可预测 |
| Web Search · 搜索排序 | 相关 | RAG · 检索增强生成 | 检索思想一脉 |
