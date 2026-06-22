# AI / LLM · 概念全覆盖百科（备料与词典）

> **用途**：Workshop **概念必须全面**；本文档是**词典 + 备料索引**，不要求 90 min 主线逐条展开。  
> **叙事主线**（讲什么、讲多久）→ [STORYLINE.md](./STORYLINE.md) §5–§8。  
> **概念年表**（何时、为何出现）→ [CONCEPT-TIMELINE.md](./CONCEPT-TIMELINE.md)。  
> **覆盖分级**：**M** = 90 min 主线必点到 · **S** = 备料/Stretch/追问展开 · **A** = 附录词条（讲义/Q&A 可查，主线不念）

---

## 1. 如何使用本文

| 读者 | 用法 |
|------|------|
| 讲者 | 主线只背 **M**；听众追问时按词条 **S/A** 回答 |
| 做 PPT | **M** 进主线页；**S** 进备料附录；**A** 进术语表/二维码延伸阅读 |
| 评审 | 用 §2–§12 勾选表自检是否「全美」 |

**业务锚点**（写词条时默认）：

- **主链**：营销/销售 · 线索 → 成交（CRM / 价目 / OA / 邮件）  
- **旁证**：客服、研发、运维、财务、人力（每条至少一句）

---

## 2. 总索引（按域 · 勾选表）

### 2.1 模型与训练（§3）

| 概念 | M/S/A |
|------|-------|
| GPT-3/4/4o/o1/o3、ChatGPT、Assistants/Responses API | M |
| Claude 3/3.5/4、Constitutional AI | S |
| Gemini 1.5/2、长上下文、多模态 | S |
| Llama 2/3/4、Meta 开源生态 | S |
| **Qwen 通义**、企业版、多模态 | S |
| **DeepSeek** 全系：V2/V2.5、**V3**、**R1/R1-Distill**、Coder、Janus（多模态）、API/开源 | **M**（R1）/ **S**（全系表 §3.1） |
| Kimi 长上下文、Moonshot | A |
| GLM 智谱、ChatGLM | S |
| Mistral/Mixtral、MoE | S |
| 闭源 API vs **开源权重** vs 私有化部署 | M |
| 预训练、SFT、**RLHF**、**DPO**、ORPO 等 | M/S |
| **LoRA/QLoRA**、全参微调、领域微调 | S |
| **量化** INT8/INT4、GPTQ、AWQ | A |
| **MoE**、DeepSeek-V3、Mixtral | S |
| **蒸馏**（R1→小模型） | S |
| **多模态**（图文/语音/文档理解） | S |
| **Embedding 模型**（bge、text-embedding-3 等） | M |

### 2.2 企业数据、本体与 Palantir 线（§4）

| 概念 | M/S/A |
|------|-------|
| 主数据 / CRM 对象模型（客户、商机、合同） | M |
| **知识图谱 KG** vs 文档向量 | S |
| **Ontology / 企业本体**（类、关系、属性、约束） | **S** |
| **Palantir Foundry**、**Gotham**（政府/调查）、**AIP**、Ontology、Object/Link/Action | **S**（§4.1 专节） |
| 数字孪生、操作语义（非仅表结构） | A |
| **GraphRAG**（社区摘要 + 图检索） | S |
| 数据编织、Data Fabric、湖仓 | A |
| 与 **RAG** 分工：非结构化文档 vs 结构化对象关系 | S |
| 本仓库 **OSL / 数据产品** 语境（若对客户相关） | A |

### 2.3 LLM 使用层（§5）

| 概念 | M/S/A |
|------|-------|
| **Token**、BPE、计费 | M |
| **Context Window**、长上下文 | M |
| **Prompt** 六要素（Role/Task/Context/Constraints/Examples/Output） | M |
| **System / User / Assistant** 消息 | M |
| **Few-shot / Zero-shot** | M |
| **In-context learning** | M |
| **Chain-of-Thought（CoT）** | S |
| **Tree of Thoughts（ToT）** | A |
| **幻觉**、知识截止、自信错误 | M |
| **Temperature**、top-p | S |
| **Structured Output** / JSON mode | S |
| **Context Engineering** | M |
| **Prompt Injection**、越狱 | S |
| **PII/脱敏** | S |

### 2.4 RAG 与知识工程（§6）

| 概念 | M/S/A |
|------|-------|
| **RAG** 定义、朴素 vs 高级 | M |
| **Chunking**、overlap、按标题/语义切 | M |
| **Embedding**、双塔、重嵌入 | M |
| **VectorDB** | M（类）/ S（产品名） |
| Pinecone、Milvus、Qdrant、Weaviate、Chroma、pgvector、FAISS | S |
| **BM25**、**Hybrid Search** | M |
| **Rerank**、Cross-encoder、bge-reranker、Cohere Rerank | M |
| **Query Rewriting**、HyDE、Multi-query | S |
| **Agentic RAG**（检索由 Agent 多步决定） | S |
| **GraphRAG** | S |
| **Citation / Grounding**、强制引用 | M |
| **LlamaIndex**（数据框架） | S |
| **LangChain**（编排框架） | S |
| 评测 **RAGAS**、黄金集、LLM-as-judge | S |
| 索引刷新、删除同步、**权限过滤** | M |
| 表格/PDF/扫描件、**文档质量** | S |
| **CSV/数据库 Text-to-SQL**（与 RAG 并列） | S |

### 2.5 Agent、工具与协议（§7）

| 概念 | M/S/A |
|------|-------|
| **Tool Calling / Function Calling** | M |
| JSON Schema 工具描述 | M |
| **Agent**（目标、状态、循环） | M |
| **ReAct**（Thought-Action-Observation） | M |
| **Plan-and-Execute**、规划器+执行器 | S |
| **Reflexion**、自我批判重试 | A |
| **OpenAI Assistants API**、threads、runs | S |
| **OpenAI Agents SDK** / Swarm | S |
| **Claude Tool Use**、Computer Use | S |
| **LangGraph**（图状态机） | S |
| **CrewAI**（角色剧本） | S |
| **AutoGen** / **AG2**（对话式多 Agent） | S |
| **LangChain** / LCEL、Runnable | S |
| **LlamaIndex** Agents、Workflow | S |
| **Haystack** Pipelines、Agent | A |
| **DSPy**（程序化 Prompt/优化） | A |
| **Pydantic AI**、**smolagents**（HF） | A |
| **MetaGPT**（软件公司角色模拟） | A |
| **Vercel AI SDK**、**Mastra** | A |
| **AgentScope**（阿里）、**ModelScope Agent** | A |
| **Semantic Kernel**（微软） | A |
| **MCP**（Model Context Protocol） | M |
| **A2A**（Agent2Agent，Google 等） | S |
| **Skills**（Anthropic 等能力包） | M |
| **Harness**（权限、HITL、trace、评测） | M |
| **Human-in-the-loop** | M |
| RPA vs Agent | S |
| **Computer Use / GUI Agent** | S |
| **OpenClaw（龙虾）** | **M**（现象 1–2 min） |
| **Devin / coding agent** 类 | A |
| **Manus** 等通用 Agent 产品 | A |
| 插件/GPTs/ChatGPT Actions | A |

### 2.6 推理与「Thinking」（§8）

| 概念 | M/S/A |
|------|-------|
| **测试时计算** Test-time compute | S |
| **OpenAI o1/o3** 推理系列 | S |
| **DeepSeek R1**、RL 蒸馏链 | **M** |
| **QwQ**、Marco-o1 等开源推理 | A |
| 与 **ReAct** 区别（模型内化 vs 外挂循环） | M |
| 延迟、成本、何时用 | M |

### 2.7 低代码、工作流与「Auto*」产品（§9）

| 概念 | M/S/A |
|------|-------|
| **Dify**（工作流+RAG+Agent/插件） | **S**（§9.1 专节） |
| **Coze / 扣子**（字节） | S |
| FastGPT、MaxKB、Bisheng（毕昇）、**Ragflow** | S |
| 百度**千帆**、腾讯**元器**、阿里**百炼** Agent | A |
| **Flowise**（可视化 LangChain） | A |
| **n8n**、Zapier/Make + AI 节点 | S |
| **AutoGen Studio** | A |
| **AutoGPT**（早期 Agent 实验，历史语境） | A |
| **AutoAgent**（见 §9.3：非标准品名 + 常见误指） | A |
| **SuperAGI**、**AgentGPT**、**BabyAGI**（历史实验） | A |
| 企业选型：低代码 vs 自研 Harness | S |

### 2.8 产品形态（§10）

| 概念 | M/S/A |
|------|-------|
| ChatGPT / Claude / Gemini 消费端 | M |
| **Microsoft Copilot**、M365 | S |
| **GitHub Copilot** | S |
| **Cursor**、Windsurf、Cody | S |
| **Claude Code**、CLI Agent | S |
| **Perplexity**（搜索+RAG 产品） | S |
| 飞书/钉钉/企业微信 智能助手 | S |
| 文心/通义/豆包/Kimi App | A |
| **OpenClaw** 本地 Gateway、飞书/微信渠道 | S |

### 2.9 基础设施与治理（§11）

| 概念 | M/S/A |
|------|-------|
| **vLLM**、TGI、SGLang 推理服务 | S |
| **Ollama**、本地跑开源权重 | S |
| **Langfuse / LangSmith** 观测 | S |
| Guardrails、Llama Guard、安全护栏 | S |
| 红队、越狱测试 | A |
| 成本归因、token 预算 | S |
| 合规：出境、等保、行业监管 | S |
| **L1/L2/L3** 落地分层 | M |
| **AI PC / NPU** | A |

### 2.10 前史（§12 · 压低课时但仍收录）

| 概念 | M/S/A |
|------|-------|
| 专家系统、MYCIN | A |
| 规则引擎、DMN | S |
| 机器学习、特征工程 | A |
| 深度学习、CNN、ImageNet | A |
| Word2Vec | A |
| 搜索排序、推荐、CTR | S |

---

## 3. 模型与训练 · 词条

### DeepSeek（M/S）

| 项 | 内容 |
|----|------|
| **是什么** | 深度求索：**开源权重 + 低价 API**；路线从对话模型 → **MoE 通用** → **RL 推理（R1）** → 持续迭代（R2 等以官方发布为准）。 |
| **业务句** | 复杂折扣/合规判断、长方案推演 — **R1**；日常邮件/摘要 — **V3/API**；代码辅助 — **Coder**；私有化 — 权重 + vLLM/Ollama。 |
| **与 Thinking** | **R1** = 推理模型代表；**不等同 ReAct**（可组合：R1 规划 + 小模型+Tool 执行）。 |
| **与成本** | API 单价常低于同类闭源；**蒸馏（R1-Distill）** 让小模型带推理能力，适合边缘/内网。 |
| **覆盖** | 主线 L11 必提 **R1**；下表 **S** 备料。 |

### DeepSeek 产品线速查（S · 备料表）

| 名称 | 定位 | Workshop 一句 |
|------|------|----------------|
| **DeepSeek-V2 / V2.5** | 早期高性价比对话/MoE 探索 | 「国产 API 把价格打下来」的前奏 |
| **DeepSeek-V3** | 通用 **MoE**（总参大、激活子集）、长上下文 | 日常销售助手、RAG 问答后端 |
| **DeepSeek-R1** | **RL + 长推理链** 开源；含 **R1-Zero** 研究向 | 多条件审批、制度冲突研判 |
| **R1-Distill** | 把 R1 能力蒸馏到 **Qwen/Llama** 等小模型 | 私有化「小模型+推理」 |
| **DeepSeek-Coder / Coder-V2** | 代码补全与仓库理解 | 研发旁证：PR/脚本生成 |
| **Janus** 等 | 多模态（图+文） | 扫描件价目/合同截图理解 |
| **DeepSeek API** | 与开源权重并行；企业签 SLA、数据条款 | 多数企业 **先 API 再谈私有化** |

**核心概念（听众常问）**

- **MoE**：V3 降成本的关键；选型看 **延迟/单价** 不是参数量榜。  
- **蒸馏**：R1 → 7B/14B，适合「推理能力进内网」。  
- **与 Qwen/GLM**：同属国产权重生态；**评测集（黄金问答）** 比品牌重要。  
- **与 o1**：同属 **Thinking** 赛道；R1 **可开源部署** 是差异点。

### MoE（S）

混合专家：总参数量大、**每 token 激活子集**，降推理成本。DeepSeek-V3、Mixtral 为代表。企业选型问的是 **延迟、单价、私有化**，不是参数量排行榜。

### 开源权重 vs 闭源 API（M）

| 闭源 API | 开源权重 |
|----------|----------|
| 迭代快、合规谈判对象清晰 | 可私有化、可微调、可气隙部署 |
| 数据出境条款 | 需自建推理 **vLLM/Ollama** 与 MLOps |

---

## 4. 本体、知识图谱与 Palantir 线 · 词条

> **为何进 Workshop**：企业技术部常问「RAG 和知识图谱/Ontology 什么关系」「Palantir 是不是替代 LLM」— 必须能一句话分清。

### Ontology / 企业本体（S）

| 项 | 内容 |
|----|------|
| **是什么** | 业务对象的**形式化语义模型**：类（Customer、Opportunity）、关系（owns、applies_discount）、属性、约束；常服务于**可推理、可审计、跨系统对齐**。 |
| **与 RAG** | RAG 擅**非结构化文档**（价目 PDF、制度 Word）；本体擅**结构化对象与关系**（谁能看哪类商机、折扣规则挂在哪张表）。**生产常并存**。 |
| **主链** | 「客户 A → 商机 B → 合同 C」在 CRM 里本是对象图；价目条款在 PDF — **LLM+RAG 读 PDF，写回 CRM 走 API+规则**。 |
| **旁证** | 研发：服务依赖图；供应链：物料 BOM。 |

### Palantir Foundry + Ontology（S）

| 项 | 内容 |
|----|------|
| **是什么** | 企业数据/决策平台；**Ontology 层**把分散数据映射成统一业务对象（Object Types、Links、Actions），在此之上做分析、工作流、**AIP**（AI Platform）与 LLM 应用。 |
| **不是** | 不是「另一个 ChatGPT」；是**数据语义层 + 治理 + 应用构建**，LLM 常作为其中一种能力（如询问、生成、Agent）。 |
| **业务句** | 跨国企业把「客户/资产/事件」建成 Ontology 后，再在之上接 **AIP Agents** 做调查、排障、审批辅助 — **语义一致性强于纯文档堆**。 |
| **与 MCP** | 都强调「连系统」；Palantir 更重**对象模型与权限一体**；MCP 是**开放协议**接工具。 |
| **覆盖** | 备料 1–2 页或口述 **S**；不抢 RAG 主线时间。 |

### Palantir 栈 · 组件速查（S · §4.1）

| 组件 | 是什么 | 与 LLM Workshop 的关系 |
|------|--------|------------------------|
| **Foundry** | 企业数据平台：接入、管道、分析、应用构建 | 多数「Ontology」讨论发生在此 |
| **Gotham** | 调查/情报/关联分析（政府、金融调查语境） | 与 Foundry 共享 Ontology 思想，受众偏监管/安全 |
| **Ontology** | **Object Type**（类）、**Properties**、**Link Type**（关系）、**Action Type**（可执行业务动作） | 「商机—客户—合同」的**语义 API**，不是 PDF chunk |
| **Pipeline / Dataset** | 把湖仓表洗成 Ontology 对象 | 数据工程；LLM 不替代这一步 |
| **AIP（Artificial Intelligence Platform）** | 在 Ontology 上的 LLM 能力：**Assist**、**Logic**、**Agent** | 「问对象」「跑工作流 Agent」 |
| **AIP Agent** | 带工具、可调用 Action、可审计的 Agent | 对标企业 Harness，但绑定 Ontology 权限 |
| **与 RAG** | 制度/价目 **PDF** → RAG；**CRM 对象与关系** → Ontology + API/Action | **并存**，勿二选一 |
| **与 Dify** | Dify 快速搭聊天/RAG；Palantir 重**全企业语义与治理** | PoC vs 平台工程 |

**一句话答辩**：「Palantir 解决 **对象语义一致 + 谁能在哪类商机上做什么**；RAG 解决 **非结构化文档怎么答**；LLM 两边都能挂。」

### 知识图谱 KG vs VectorDB（S）

| KG | 向量库 |
|----|--------|
| 显式实体关系、可路径查询 | 语义相似度、非结构化片段 |
| 适合关系推理、合规路径 | 适合制度/手册问答 |
| **GraphRAG** 尝试把文档建成图再检索 | 朴素 RAG 直接 chunk+embed |

### GraphRAG（S）

Microsoft 等推动：从文档抽实体关系 → 社区检测 → 分层摘要 → 检索时走子图。适合**全局性问题**（「公司制度整体如何规定差旅」）；工程成本高。与 **Agentic RAG** 可组合。

---

## 5. LLM 使用层 · 词条（补充）

### Chain-of-Thought（S）

显式「一步步想」再答；Prompt 可写「逐步推理」。**Thinking 模型**把此内化并加长内部链。

### Structured Output（S）

强制 JSON/XML，便于接 OA/CRM。**Function Calling** 是工具专用结构；**JSON mode** 是生成约束。

---

## 6. RAG · 词条（补充）

### Agentic RAG（S）

检索不再「一次查询」，由 **Agent** 决定：先查价目还是查合同、是否改写 query、是否多轮检索。与 **ReAct** 共享循环逻辑；评测更难。

### Dify 在栈中的位置（S）

| 项 | 内容 |
|----|------|
| **是什么** | 开源 LLM 应用平台：**可视化工作流**、知识库、Agent、模型接入、发布为 API/聊天。 |
| **业务句** | 部门助手 PoC：上传价目+制度 → 配 RAG → 加工具节点调 CRM — **快**，但投产仍要 **权限/评测/Harness**。 |
| **与 LangGraph** | Dify 偏**低代码交付**；LangGraph 偏**代码编排**。 |
| **与 Coze** | Coze 偏**云上生态/飞书**；Dify 偏**可私有化部署**。 |
| **覆盖** | 备料 **S**；主线可不演示 UI。 |

### VectorDB 产品（S · 一句各）

| 产品 | 一句 |
|------|------|
| **Milvus** | 云原生、大规模向量，国内常见 |
| **Qdrant** | Rust、过滤强 |
| **Weaviate** | 内置向量化、GraphQL |
| **Pinecone** | 全托管 SaaS |
| **pgvector** | 复用 Postgres，运维简单 |
| **Chroma** | 轻量 PoC |

---

## 7. Agent 框架与协议 · 词条

### 框架对照（S · 备料表）

| 框架 | 心智 | 典型场景 | 主链/旁证 |
|------|------|----------|-----------|
| **LangChain** | 通用链接件（LCEL、Runnable） | 接模型/检索/工具；**生产常只取模块** | 全栈 PoC |
| **LangGraph** | **图状态机**、分支、checkpoint | 折扣审批多分支、可恢复 | 销售/OA |
| **LlamaIndex** | 数据索引、RAG、Workflow/Agent | 知识库问答、文档 Agent | 客服/研发 |
| **CrewAI** | **角色剧本**（分析/写作/审核） | 方案+合规双角色 | 市场+法务 |
| **AutoGen / AG2** | **多 Agent 对话**、人机混合 | 研发讨论式排障 | 研发 |
| **OpenAI Agents SDK** | 与 OpenAI 工具链、handoff | 快速原型 | S |
| **Haystack** | Pipeline、RAG、Agent 节点 | 欧式企业栈、可自托管 | A |
| **DSPy** | 声明式模块、**自动优化 Prompt** | 评测驱动调 prompt | A |
| **Pydantic AI** | 类型安全 Agent、Python 原生 | 后端团队自研助手 | A |
| **smolagents** | HF 轻量 Agent、code agent | 教学/小工具 | A |
| **MetaGPT** | 多角色模拟「软件公司」 | 需求→代码实验 | A |
| **AgentScope** | 阿里多 Agent 框架 | 国内研究/原型 | A |
| **Semantic Kernel** | 微软栈插件、Planner | Azure/Office/Copilot 扩展 | A |
| **Vercel AI SDK** | 前端流式、tool streaming | Web 聊天壳 | A |

**选型口诀（备料）**：要 **可视化 PoC** → Dify/Coze；要 **可控生产图** → LangGraph + Harness；要 **角色分工演示** → CrewAI；要 **微软栈** → Semantic Kernel / Copilot Studio。

### MCP（M · 词条加长）

| 项 | 内容 |
|----|------|
| **是什么** | 开放协议：LLM 应用（Host）通过 **MCP Client** 连 **MCP Server**，暴露 Tools/Resources/Prompts。 |
| **业务句** | 一个 MCP Server 封装「CRM 只读 + OA 提交」；换模型厂商时**少改适配器**。 |
| **与 Skills** | Skills 是**能力包格式**；MCP 是**连线标准** — 可并存。 |
| **与 OpenClaw** | OpenClaw 是**完整个人助理产品**（Gateway+渠道+Skills 生态）；MCP 是**企业集成协议**。 |
| **与 Palantir** | Palantir Actions 是 Ontology 上的「业务动作」；MCP 是通用工具协议 — 层次不同。 |

### A2A（S）

Google 等推动的 **Agent↔Agent** 互操作协议（与 MCP 互补）：一个 Agent 把子任务委托给另一个 Agent。企业问得多但落地少，备料即可。

### OpenClaw / 龙虾（M + S）

| 项 | 内容 |
|----|------|
| **是什么** | 开源 **个人 AI 助理** 栈：本地/自托管 **Gateway**、多渠道（**飞书、微信、Telegram、Slack**…）、**Skills**、Live Canvas、多 Agent 路由；中文圈俗称「养龙虾」。 |
| **现象** | 2025 末–2026 爆发；拉高「助理在 IM 里干活」的预期。 |
| **业务句** | 销售在飞书私聊里让龙虾**起草邮件** — OK；**自动改 CRM 商机金额** — 必须企业 Harness + 正式集成。 |
| **安全** | 高权限、提示注入风险；建议隔离环境，**生产账号勿裸连**。 |
| **与 AOS** | 飞书长连接、渠道 Agent 与企业助手形态相近；企业版差异在**治理与数据边界**（若对客户提本仓库产品，放 **A**）。 |
| **覆盖** | 主线 **M** 1–2 min；细节 **S** 备料页。 |

### Computer Use / GUI Agent（S）

模型看屏幕、点鼠标键盘，操作无 API 的老系统（老 OA、遗留 Win 客户端）。**高权限、高风控**；销售主链上只作「特例」，不作默认集成方式。

---

## 8. Thinking / 推理模型 · 词条

| 模型/代表 | 特点 | 业务句 |
|-----------|------|--------|
| **OpenAI o1/o3** | 内化长推理、慢、贵 | 多条件折扣审批 |
| **DeepSeek R1** | 开源推理权重、蒸馏生态 | 私有化复杂研判 |
| **Claude extended thinking** | 产品化「思考」 | 长文档合规比对 |

**与 ReAct**：ReAct 用**通用模型 + 外挂循环**；推理模型用**更长内部链**。可组合：推理模型作 Planner，小模型作 Tool 执行。

---

## 9. 低代码与「Auto*」辨析（S/A）

### Dify（§9.1 · 专节）

| 项 | 内容 |
|----|------|
| **是什么** | 开源 **LLM 应用 OS**：可视化 **Workflow**、知识库（RAG）、**Agent** 节点、工具/插件、模型路由、发布为 **Web/API/嵌入**。 |
| **核心模块** | 知识库（分段/索引）、对话应用、工作流编排、Agent（ReAct 类）、模型供应商配置、观测日志（基础） |
| **业务句** | 市场部 **2 周 PoC**：价目+制度上传 → RAG 问答 → 加 HTTP 工具查 CRM — **快**；上线前补 **权限过滤、黄金集、Harness 审批**。 |
| **与 LangGraph** | Dify = **低代码交付**；LangGraph = **代码图编排**（可嵌入 Dify 外的自研服务）。 |
| **与 Coze** | Dify 常 **私有化/Docker**；Coze 偏 **字节云 + 飞书生态**。 |
| **与 OpenClaw** | OpenClaw = **IM 个人助理产品**；Dify = **企业应用构建台** — 可对接企业微信/飞书 webhook，但治理模型不同。 |
| **覆盖** | **S** 备料 1 页；主线 L16 点名即可。 |

### Coze / 扣子

云上 Bot 构建、插件、工作流；国内 IM 生态好；**数据驻留与合规**需单独评估。

### n8n / 工作流 + LLM 节点

企业已有 **n8n/Zapier** 时，加 LLM 节点做「触发器→总结→写回」— 是 **集成范式**，不是新范式；与 Agent 框架可并存。

### AutoGPT / AutoAgent / AutoGen Studio（A）

| 名称 | 说明 |
|------|------|
| **AutoGPT** | 2023 早期「自主 Agent」实验，循环调用工具；**历史符号**，生产少见 |
| **AgentGPT** / **BabyAGI** / **SuperAGI** | 同期 Demo/平台实验；用于解释「Agent 热潮从哪来」，非选型 |
| **AutoGen Studio** | AutoGen **低代码 UI** |
| **AutoAgent** | **无统一标准品名**。听众可能指：① 泛称「自动 Agent 平台」② 某篇论文/开源 repo 标题 ③ 误听 **AutoGen** / **Dify Agent** / 某厂商「Auto Agent」功能。 |

**讲者口径**：听到「AutoAgent」→ **先澄清具体产品**（Dify？Coze？OpenClaw？LangGraph 自研？）→ 再谈架构；勿假设是单一框架。

### 国内云厂商 Agent 构建（A · 点名即可）

| 平台 | 一句 |
|------|------|
| 阿里 **百炼** | 模型+应用+插件，钉钉生态 |
| 百度 **千帆** | 企业大模型应用与知识库 |
| 腾讯 **元器** | 微信生态 Bot |
| 华为 **盘古** / 行业套件 | 偏行业交付 |

与 **Dify 私有化** 对比：云厂商套件 **上线快、绑定生态**；私有化 Dify/LangGraph **控数据边界**。

---

## 10. 产品形态 · 词条（补充）

| 产品 | 一句 | 覆盖 |
|------|------|------|
| **Perplexity** | 搜索体验 + RAG 总结 + 引用 | S |
| **Cursor** | IDE 内 Agent、代码库 RAG | S · 研发旁证 |
| **Claude Code** | CLI、仓库级 Agent | S |
| **GitHub Copilot** | 补全 + Chat + Agent 方向 | S |

---

## 11. 基础设施与治理 · 词条

### 观测（S）

**Langfuse / LangSmith / Phoenix**：记录 prompt、检索片段、tool call、延迟与成本 — **Harness 组成部分**。

### 安全（S）

**Prompt Injection**：恶意文档诱导模型越权；**RAG 投毒**。对策：权限、来源白名单、输出校验、人工批。

---

## 12. 概念关系图（备料 · 可画 PPT）

```text
                    ┌── Palantir Ontology / KG（结构化语义）
                    │
  企业数据 ─────────┼── 文档 / 价目 / 制度 ──► RAG（向量+检索+引用）
                    │
                    └── CRM/OA API ──► Function Call ──► ReAct Agent
                                                      │
                    DeepSeek R1 / o1 ◄── Thinking ────┤
                    Dify / Coze / LangGraph ◄─编排────┤
                    MCP ◄── 连接 ──► Skills ◄── OpenClaw（个人渠道）
                                      │
                                  Harness ──► 投产
```

---

## 13. 与 STORYLINE 主线映射（M 清单速查）

90 min **必须点到**（与 [STORYLINE.md](./STORYLINE.md) L1–L16 对齐）：

GPT-3 · 对齐/ChatGPT · Token/Context/Prompt · 幻觉 · Embedding · RAG 管线 · Function Call · ReAct · Thinking(**DeepSeek R1**/o1) · Skills · Context Engineering · Harness · MCP · OpenClaw(现象) · L1/L2/L3

**建议备料必含（S）** 但主线不展开：Palantir/Ontology、GraphRAG、Dify/Coze、LangGraph/CrewAI/AutoGen、DeepSeek V3/MoE、VectorDB 产品表、A2A、Computer Use、观测与安全

**附录（A）**：AutoGPT、Manus、量化细节、AI PC 等

---

## 14. 自检：听众常点名概念是否都有？

| 你关心的 | 在本文位置 | 90 min 主线 |
|----------|------------|-------------|
| **Palantir / Ontology** | §2.2、§4、关系图 §12 | S 备料（主线 L7–L8 口述一句） |
| **DeepSeek V3/R1/蒸馏/Coder** | §2.1、§3 DeepSeek 表 | R1 **M**（L11），其余 **S** |
| **OpenClaw / 龙虾** | §2.5、§7 OpenClaw | **M** 1–2 min（L16） |
| **LangGraph / CrewAI / AutoGen** | §2.5、§7 框架表 | **S** |
| **Dify / Coze / n8n** | §2.7、§6、§9 | **S**（L16 点名 Dify） |
| **AutoAgent** | §9.3 辨析 | **A**（澄清误指） |
| **MCP / A2A / Skills / Harness** | §2.5、§7 | **M** |
| **GraphRAG / Agentic RAG** | §2.2、§2.4、§6 | **S** |
| **RAG 产品栈（Milvus…）** | §2.4、§6 VectorDB 表 | **S** |

若仍缺词：在 §2 对应域加一行 + 写 3 行词条，勿堆进 90 min 口播。

---

## 15. 维护说明

- 新增热点（新模型、新协议）在 §2 勾选表加一行，并在对应 § 写词条。  
- 若客户行业固定（金融/制造），在词条下加「行业旁证」子 bullet。  
- 与 PPT 同步：出 [OUTLINE.md](./OUTLINE.md) 时每页标注 M/S/A。
