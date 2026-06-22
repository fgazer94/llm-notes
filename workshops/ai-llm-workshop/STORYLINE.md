# AI LLM Workshop · 故事主线（从零梳理）

> **状态**：叙事唯一入口（2026-06-01，节奏修订）。PPT 旧稿已归档 → [`_archive/2026-05-ppt-iterations/`](./_archive/2026-05-ppt-iterations/README.md)。  
> **概念全美词典**（主线外的 Palantir/Ontology、Dify、框架大全等）→ **[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)**。  
> **Deck（guizang 重建）**：[ppt-guizang/DECK-BRIEF.md](./ppt-guizang/DECK-BRIEF.md) · **Style A 杂志风 + 靛蓝瓷** · `python3 ppt-guizang/build.py` → `index.html`。

---

## 1. 这份文档解决什么

听众是**客户侧技术部门**（主管、架构师、工程骨干）。第一场课的核心产出：

1. **LLM 时代概念地图要全** — 主线讲透（§7）；**全美**以 [CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md) 为准（含 Palantir/Ontology、DeepSeek、OpenClaw、Dify、LangGraph/CrewAI、GraphRAG、VectorDB 产品等，**M/S/A 分级**）；  
2. **每个概念绑业务场景** — 主链：**营销/销售 · 线索 → 成交**；其它部门在同一格**旁证一句**；  
3. **前史只作铺垫** — 专家系统、ML、深度学习、Embedding **占比压低**（约 **15% 课时**），目的是解释「为何轮到 LLM」，而不是再开一门 AI 通史。

主线写法：**短前史 → 长 LLM**；前史用「撞墙一句」带过，LLM 段**拆细、拆透**。

---

## 2. Workshop 边界

| 做 | 不做 |
|----|------|
| 主线 + [概念百科](./CONCEPT-COVERAGE.md) 全美（M/S/A） | 模型排行榜、自训大模型教程 |
| 业务场景串联 + 部门旁证 | 纯销售培训 / 纯工具推销 |
| 点出 Thinking、ReAct、MCP、渠道 Agent 等 2024–2026 热点 | 承诺上完即上生产 |
| ~8–10 min 演示（建议 RAG：价目/制度） | OpenClaw 写成企业标准方案 |

建议 **90 分钟**（可拉到 120）。**课时预算**：前史 **~12 min** · LLM 主线 **~58 min** · 2026/治理/演示/收束 **~20 min**。

---

## 3. 叙事原则

1. **重心在 LLM**：专家系统 / ML / DL **只回答「为何需要通用语言接口」**，不展开算法细节。  
2. **撞墙出概念**：每一小节结尾仍是「业务仍痛 → 下一概念」。  
3. **主链 + 旁证**：主链 20 秒，旁证 10 秒，轮换客服 / 研发 / 财务。  
4. **概念要全、单点要短**：ReAct、Thinking 等**各给清边界**，避免混成「Agent 是一个大筐」。  
5. **企业 vs 个人**：改 CRM、改价、动生产 — **Harness + 审批**；飞书养龙虾等作**现象**，不占主栈篇幅。

---

## 4. 主故事链（全场 Callback）

屏上固定句（可微调措辞，不换场景）：

> **一条线索从进系统到成交**：获客 → 跟进 → 报价/方案 → 折扣/合同审批 → 回款/复盘。  
> 人在 **CRM、邮件、网盘、OA、BI** 间搬信息；**LLM 栈**解决的是：怎么说清、怎么有据、怎么办事、怎么敢投产。

**旁证轮换示例**

| LLM 概念 | 主链（销售） | 旁证 |
|----------|--------------|------|
| Prompt / Context | 写跟进邮件、方案摘要 | 运维写事故说明；研发写 MR 描述 |
| RAG | Q2 价目、差旅制度 | 客服话术；API 文档问答 |
| Function Call | 查 CRM 客户、查库存 | 查监控、建 Jira |
| ReAct / Agent | 查互动→草稿→提交 OA | 拉日志→归纳→开工单 |
| Thinking | 多规则叠加的折扣是否可批 | 复杂发布依赖、根因分析 |
| Harness | 改价须审批、留痕 | 生产变更、数据出境 |
| MCP | 接 CRM、邮件、数据仓 | 接 Git、Confluence、工单系统 |

---

## 5. 进化结构总览

### 5.1 两段式（课时占比）

```text
【前史 · 铺垫 · ~12 min】
  P0  业务计算机化（1 句痛点）
  P1  规则 / 专家系统（硬约束仍在）
  P2  ML + 互联网 AI（烟囱 + 后台智能）
  P3  DL + Embedding（通向 RAG 的地基，不展开训练）

【LLM 时代 · 主线 · ~58 min】— 见 5.2 逐节
  L1 … L16（Transformer 仅作引子，重点从 GPT-3 起）

【收束 · ~20 min】
  治理分层、演示、一句话带走；2026 现象格（多 Agent / GUI / 渠道 Agent）嵌在 L15–L16
```

### 5.2 覆盖分级（主线 vs 全美）

| 级别 | 含义 | 放哪 |
|------|------|------|
| **M** | 90 min **必点到**（口播或 1 屏） | [STORYLINE.md](./STORYLINE.md) §7 之 L1–L16 |
| **S** | **备料必印/必备**：主线不展开，追问要能答 | [CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md) 各 § 词条 |
| **A** | 术语表/Q&A 附录 | 同上，勾选表 §2 |

**原则**：听众说「概念要全」→ **M+S 合计覆盖 §2 勾选表**；不是 90 分钟每条念一段。

### 5.3 主线必点（M）速查

| 类别 | 概念 | 节点 |
|------|------|------|
| 范式 | Transformer（引子）、预训练、Scaling | L1 |
| 模型 | GPT-3/4、开源权重、API vs 自训；**DeepSeek R1** 在推理段点名 | L2、L11 |
| 对齐 | SFT、RLHF/DPO、ChatGPT | L3 |
| 使用 | Token、Context、Prompt 六要素 | L4 |
| 边界 | 幻觉、知识截止、不能正式写库 | L5 |
| 检索/RAG | Embedding、Chunk、Hybrid、Rerank、Citation、权限、评测 | L6–L8 |
| 行动 | Function Calling、Agent、**ReAct** | L9–L10 |
| 推理 | **Thinking**、o1、**DeepSeek R1** | L11 |
| 编排 | Skills、Context Engineering、Harness、**MCP** | L12–L14 |
| 现象 | 多 Agent、Computer-use、**OpenClaw** | L15 |
| 落地 | L1/L2/L3、安全合规 | L16 |

### 5.4 全美但主线不展开（S · 见百科）

**必须出现在讲义/备料**，否则「概念不全」：

- **数据语义**：Ontology、知识图谱、**Palantir Foundry/Ontology**、GraphRAG、与 RAG 分工  
- **模型生态**：DeepSeek **V3/MoE**、Claude/Gemini、Qwen/GLM/Kimi、量化/蒸馏/私有化（vLLM/Ollama）  
- **RAG 工程**：Agentic RAG、HyDE、RAGAS、Milvus/Qdrant/pgvector 等产品名、Text-to-SQL  
- **框架**：**LangChain**、**LlamaIndex**、**LangGraph**、**CrewAI**、**AutoGen**、OpenAI Agents SDK  
- **低代码/工作流**：**Dify**、**Coze**、n8n、FastGPT 等（§9 辨析表）  
- **协议/扩展**：**A2A**、GPTs/Plugins、Claude Computer Use  
- **产品**：Copilot、**Cursor**、Claude Code、**Perplexity**  
- **治理**：Langfuse/LangSmith、Guardrails、Prompt Injection  

完整勾选表与词条释义 → **[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)**（§2–§12）。

---

## 6. 前史 · 铺垫（压缩讲法）

> **合讲目标**：12 分钟内让听众接受三句话 —— ① 数字化≠智能；② 规则仍在线但写不完；③ 烟囱式 AI 逼出通用语言模型。**不**展开 MYCIN、ImageNet 细节。

### P0 · 业务计算机化（~2 min）

数据已在 CRM/ERP/邮件里，**人仍在搬**。技术讨论的前提：接的是**现有系统**，不是绿field。

### P1 · 规则 / 专家系统（~3 min）

折扣、授信、审批要**可解释、可回放**；规则引擎**今天仍在**。  
**撞墙**：写不完、难维护 → 要从数据学模式（ML）。  
**与 LLM 关系**：LLM 读邮件/PDF；**改费率表仍走规则 + Harness**。

### P2 · 统计 ML + 互联网 AI（~4 min）

线索打分、推荐、搜索排序 — **一任务一模型**。搜索/推荐是第一批「用户觉得聪明」的后台 AI。  
**撞墙**：企业流程里仍是烟囱 → 需要**一个语言通用核心**。

### P3 · 深度学习 + Embedding（~3 min）

DL：表示学习突破（一句）；语言侧仍分任务。  
**Embedding**：「和这条价目条款最像的段落」— **只为后面 RAG 埋钩子**，不在此展开向量库工程。  
**撞墙**：能检索，还要**可靠生成 + 企业引用** → 进入 LLM 段。

---

## 7. LLM 时代 · 分节讲法（主线正文）

以下每节：**主链场景 → 概念边界 → 撞墙 → 与上一节关系**。篇幅设计为 **90 min 的主干**。

---

### L1 · 范式引子：Transformer 与「一个语言核心」（~3 min）

**只讲听众需要的**：Attention / 并行 → 可预训练一个大模型；BERT「读懂」、GPT「续写」两条产品路线。  
**业务句**：同一模型可总结邮件、翻译、抽关键词 —— 降「N 个 NLP 烟囱」运维成本。  
**不展开**：公式、层数、论文推导。

---

### L2 · GPT-3 与规模：**一个 API、多种任务**（~4 min）

**概念**：预训练 + 规模；**In-context learning / Few-shot**（在 Prompt 里给例子，不改权重）。  
**主链**：给两封成交邮件，让模型归纳共性 —— 无需单独训「邮件分类模型」。  
**撞墙**：不知道企业私有价目；行为随 Prompt 飘 → 要对齐 + 产品化。  
**旁证**：研发用同一 API 做日志摘要。  
**备料（S）**：闭源 vs **开源权重**（Llama/Qwen/**DeepSeek V3**）；企业多数 **买 API**，金融等再谈私有化（见百科 §3）。

---

### L3 · 对齐与 ChatGPT：**听指令、人人可用**（~4 min）

**概念**：SFT、RLHF/DPO（**听指令、守格式**）；ChatGPT = 对齐模型 + 对话产品。  
**组织**：Shadow IT、合规、竞品压力 —— 技术部从可选变必选。  
**撞墙**：**权重里没有你们 Q2 折扣政策**；不能正式写 CRM。

---

### L4 · Token、Context、Prompt：**信息怎么装进模型**（~6 min）

| 概念 | 业务句 |
|------|--------|
| **Token** | 计价、上下文上限、中文成本 |
| **Context Window** | 能塞进多少价目片段 + 邮件 + 工具返回 |
| **Prompt** | 角色（谨慎销售助理）、任务（三 bullet 方案）、约束（不得臆测价目）、示例（输出格式）、引用协议 |

**撞墙**：窗口有限、裸 Prompt 仍胡编价目 → **RAG + 工具结果也要算进 Context**（引向 L13）。

---

### L5 · 幻觉与能力边界（~3 min）

**主链**：问「海外住宿标准」— 裸模型像「见过很多公司的平均答案」。  
**要点**：知识截止、无引用不可审计、**不能代替 OA 审批结果**。  
**撞墙** → **必须 RAG（有据）+ 工具（可验证）**。

---

### L6 · Embedding 与检索地基（在 LLM 栈内）（~4 min）

从 P3 收束：**同一 embedding 模型**索引与提问要一致。  
**主链**：价目 PDF 切片 → 向量库 → 「和这个问题最像的条款」。  
**旁证**：相似历史工单、相似代码片段。  
**撞墙**：召回≠答对 → 要 Rerank + 生成 + **Citation**。

---

### L7 · RAG 动机与管线（~8 min）

**动机（主链）**：制度/价目不在训练语料 → 先检索再答，**附章节引用**。  
**管线（概念要全，讲法可压缩）**：

1. 意图/实体（海外、住宿）  
2. Query embedding  
3. 召回（Top-K、**Hybrid** BM25+向量）  
4. **Chunk** 策略  
5. **Rerank**  
6. **Context** 组装（预算内）  
7. 生成 + **Grounding / Citation**

**工程句（技术部）**：权限过滤、索引刷新、**黄金问答评测** —— 不是「接个向量库」就结束。  
**旁证**：客服知识库、研发 Confluence 问答。  
**撞墙**：**只会答，不能建跟进、不能提交审批** → Function Call。

**备料（S）**：**Palantir/Ontology** — 结构化对象 vs 文档 RAG（「商机—合同—客户」在 CRM，价目在 PDF）；**GraphRAG**、**Agentic RAG**；**Dify** 做 PoC；VectorDB 产品名表见百科 §6。

---

### L8 · RAG 与业务：**「知道」≠「能办」**（~2 min）

强调：RAG 解决 **OQA（有据问答）**；不解决写 CRM、走 OA。为 Agent 段铺路。

---

### L9 · Function Calling / Tool Use（~5 min）

**概念**：模型输出**结构化**调用（JSON schema）— 调哪个 API、什么参数；结果塞回对话。  
**主链**：`get_crm_interactions(customer_id)`、`search_price_book(sku)` —— 仍是**单次或少量往返**。  
**与 RAG**：RAG 喂**文档**；Tool 调**系统接口** —— 常同时使用。  
**撞墙**：多步、失败重试、选哪个工具 → **Agent 循环**。

---

### L10 · Agent 与 ReAct（~6 min）

| 术语 | 含义 | 主链 |
|------|------|------|
| **Agent** | 为完成目标的多步循环（含记忆/working state） | 目标：本周跟进 + 折扣申请 |
| **ReAct** | 交替 **Reason（思考）** 与 **Act（调工具）**，根据 **Observation** 再决定 | 先查 CRM → 发现无互动 → 改查邮件 → 再起草 → 再提交 OA |

**对比 RPA**：步骤固定 vs 语义泛化；**对比单次 Chat**：有状态、有工具链。  
**撞墙**：乱调工具、成本爆炸、不可审计 → Harness。

---

### L11 · Thinking / 推理模型（~4 min）

**概念**：**测试时计算**（chain-of-thought 类）— 先「想」再答；**OpenAI o1/o3**、**DeepSeek R1**（及蒸馏到小模型）等；更慢、更贵。  
**主链**：「客户要 30% 折扣且跨区发货，是否违反三条政策？」— 普通模型易漏约束；推理模型适合**多条件规划**。  
**DeepSeek 一句**：R1 把「推理链」做成可开源权重，企业可私有化评测 —— 与 **ReAct 外挂循环** 可组合（Planner 用 R1，执行用小模型+Tool）。  
**边界**：不是默认所有客服问答都上；适合复杂方案、排障、代码分析。  
**与 ReAct**：ReAct 是**外挂循环**；Thinking 是**模型内化**长推理。  
**备料（S）**：CoT/ToT 提示技巧；QwQ 等其它推理权重（百科 §8）。

---

### L12 · Skills（~3 min）

**概念**：可复用**能力包** — schema、执行逻辑、错误处理；平台可编排多个 Skill。  
**主链**：`skill_lookup_pricebook`、`skill_draft_proposal` —— 比「每次写一长 Prompt」稳。  
**与 MCP**：Skill 偏**能力单元**；MCP 偏**连接层**。

---

### L13 · Context Engineering（~3 min）

**概念**：不止写 Prompt —— 编排 **检索片段 + 工具返回 + 会话记忆 + 输出协议（JSON/引用）**。  
**主链**：一次请求里同时有：价目 RAG 片段、CRM 工具结果、用户约束「仅据文档」。  
**地位**：L4 Prompt 的**工程化升级版**；企业落地主战场之一。

---

### L14 · Harness（~5 min）

**概念**：Agent **运行外壳** — 权限（谁能调什么工具）、**HITL**（改价须人批）、trace/日志、熔断、成本、**评测回归**。  
**主链**：Agent 草拟折扣申请 ≠ 自动通过 —— **审批节点在 Harness**。  
**句**：没有 Harness，不要谈 L3 流程 Agent 投产。

---

### L15 · MCP（~4 min）

**概念**：**Model Context Protocol** — Agent/助手与工具、数据源之间的**标准插头**（类比 USB-C）。  
**主链**：一个 MCP Server 暴露 CRM 只读 + OA 提交；少 N 套定制适配器。  
**边界**：MCP **不**含审批逻辑 —— 那是 Harness；**不**替代 RAG 索引。  
**一句**：**A2A**（Agent 间协议）若时间紧可只提「多 Agent 互联在标准化」。

---

### L16 · 2026 现象格 + 治理收束（~8 min）

**2026 现象（各 1–2 min，结合业务）**

| 现象 | 业务句 |
|------|--------|
| **多 Agent** | 查价目 + 出方案 + 审制度 —— **LangGraph/CrewAI/AutoGen** 是编排实现（备料表，百科 §7） |
| **Computer-use / GUI** | 老 OA 无 API，**看屏点按** —— 高权限，仅特例 |
| **OpenClaw（龙虾）** | 飞书/微信 **个人助理**、本地 Gateway、Skills —— **现象**；正式写 CRM 仍 Harness+MCP |
| **低代码 Agent** | **Dify/Coze** 快速 PoC 部门助手 —— 投产仍要评测与权限（百科 §9） |

**治理分层**

- **L1** 个人效率（邮件、纪要）  
- **L2** 部门助手（制度/价目 RAG、研发助手）  
- **L3** 流程 Agent（跨系统，**必须 L14 Harness**）

**收束句**：LLM = 认知接口；**RAG** = 有据；**Function Call + ReAct** = 办事；**Thinking** = 复杂判断；**Skills + MCP** = 可复用可连接；**Harness** = 敢投产。

---

## 8. 90 分钟叙事节奏（修订）

| 时段 | 块 | 内容 |
|------|-----|------|
| **3 min** | 开场 | 主链固定句；本课重心 = **LLM 栈** |
| **12 min** | 前史 P0–P3 | 数字化 → 规则 → ML → Embedding 钩子（§6） |
| **58 min** | LLM L1–L16 | 按 §7 顺序；**RAG L7、ReAct L10、Harness L14** 可略多 1–2 min |
| **8 min** | 演示 | 同一问题：裸 LLM vs RAG（价目/制度） |
| **5 min** | 治理收束 | L16 分层 + 一句话 |
| **4 min** | Q&A 缓冲 | — |

**弹性**：若超时，先砍 P2/P3 细节、L1 引子；**不砍** L7 RAG、L9–L10 Tool/ReAct、L14 Harness、L15 MCP。

**120 min 加时**：+L4 Prompt 拆页、+RAG 七步分镜、+**Palantir/Ontology 与 RAG 分工** 1 页、+**框架对照表**（LangGraph/Dify/OpenClaw）、+厂商生态 1 页。

**备料册**：打印或 PDF 附录 **[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)** §2 勾选表 + 关键 §（Palantir、DeepSeek、Dify、OpenClaw、框架）。

---

## 9. 概念关系简图（讲者可画白板）

```text
Prompt/Context ──► 裸 LLM 问答 ──► 幻觉 ──► RAG（Embedding+检索+生成）
                              │
                              ▼
                    Function Call ──► ReAct Agent 循环
                              │              │
                              ▼              ▼
                         Thinking      Skills + MCP
                              │              │
                              └──────► Harness ──► L1/L2/L3 落地
```

---

## 10. 与「AI LLM 史」课的差异

| AI LLM 史（常见） | 本 Workshop |
|-------------------|-------------|
| 前后史各占一半 | **前史 ~15%，LLM ~65%** |
| Agent 一讲带过 | **Function Call → ReAct → Thinking → Skills → Harness → MCP** 拆开 |
| RAG 一节 | **动机 + 管线 + 评测权限** 三节 |
| 学术例子 | **CRM / 价目 / OA / 工单** |

---

## 11. 待拍板（写 OUTLINE 前）

1. **主链**是否仍用营销/销售？  
2. **百科 S 级**是否单独装订「追问手册」（[CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md)）？  
3. **Palantir/Ontology** 用 1 页备料还是仅口述？（金融/政府客户可能要多讲）  
4. **演示**：RAG 价目对比 vs ReAct 假工具 vs Dify 录屏？  
5. **OpenClaw + Dify + DeepSeek** 是否各保证 **≥1 屏备料**（主线可只点名）？

---

## 12. 后续顺序

1. 试讲 **v1 Deck**（[OUTLINE.md](./OUTLINE.md)）；超时跳过灰标页。  
2. 有遗漏概念 → 补 [CONCEPT-COVERAGE.md](./CONCEPT-COVERAGE.md) + `catalog_v1/` 一页。  
3. 120 min 场次：加 Prompt 拆页、RAG 七步分镜、厂商生态（在 `catalog_v1` 扩展）。

参考：`ppt/reference-assets/`。旧叙事 → `_archive/2026-05-ppt-iterations/`。
