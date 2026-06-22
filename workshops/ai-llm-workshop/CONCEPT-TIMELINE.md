# AI / LLM 概念年表（通览 · 1950s—2026）

> **状态**：**定稿修订 v2.1**（2026-06）— 增补月份、缩写全拼、一句话概要、依赖链、对比与 Agent 生态；**Timeline Deck 以本文件为内容真源**（改 PPT 须回写，见 **§0.2**）。  
> **读懂 RLHF** → **附录 G** · **Agent 生态（含 Sandbox）** → **附录 H**

---

## 0.1 本地附图库（Git 同步）

> 更新命令：`bash ppt/scripts/sync-reference-repos.sh && bash ppt/scripts/sync-reference-assets.sh`  
> 外发客户前请核对各上游 **LICENSE**（Hands-On LLM 插图版权归 O'Reilly/作者，见 [reference-assets/README.md](./ppt/reference-assets/README.md)）。

| 目录 | 上游 Git | 主要概念 |
|------|----------|----------|
| `curated/llm-universe/` | [datawhalechina/llm-universe](https://github.com/datawhalechina/llm-universe) | GPT 史、Scaling、ChatGPT、RAG、Embedding、评测、开源生态 |
| `curated/so-large-lm/` | [datawhalechina/so-large-lm](https://github.com/datawhalechina/so-large-lm) | Agent、Tool、MoE、Llama 架构、BART |
| `curated/hands-on-llm/` | [HandsOnLLM/Hands-On-Large-Language-Models](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models) | MoE、量化、推理、Diffusion、DeepSeek、Agent bonus 图 |
| `curated/openclaw/` | [openclaw/openclaw](https://github.com/openclaw/openclaw) | OpenClaw 标识、群组流、架构 |
| `curated/static/ref/` | [Jay Alammar Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) + 自绘 | Transformer PNG · CoT SVG |
| `curated/protocols/` | MCP / A2A / GraphRAG 规范 + Medium 科普 | 协议配图与 GraphRAG 流水线 |
| `curated/enterprise/` | 概念示意（非厂商原图） | Palantir Ontology 语义层 |
| `curated/dive-into-llms/` | [Lordog/dive-into-llms](https://github.com/Lordog/dive-into-llms) | Prompt、RLHF PDF · **CoT PNG** |

**Inline 图例**：正文条目下 **📷 参考图** = 已插入预览；**📄 备料** = 仅 PDF/缺 PNG。

---

## 0.2 Timeline Deck 与正文同步

| 原则 | 说明 |
|------|------|
| **基准** | 本文件 **◆ / ★** 条目为**内容真源**；[timeline-deck/prototype-dial-v2.html](./timeline-deck/prototype-dial-v2.html) 内 `#epochs-data` 为呈现层 |
| **顺序** | **先改 CONCEPT-TIMELINE** → 再改 Deck JSON、`notes`、排版 |
| **字段映射** | [DESIGN-METHOD.md](./timeline-deck/DESIGN-METHOD.md)（设计方法定稿）· [EPOCH-CONTENT-PLAYBOOK.md](./timeline-deck/EPOCH-CONTENT-PLAYBOOK.md)（硬性规则）· [PRESENTER-MODE.md](./timeline-deck/PRESENTER-MODE.md) |
| **一致** | 通览 ◆ 与 [附录 D](#附录-d--里程碑速查◆-通览必看)「一句话」列保持同步 |

条目末 **Timeline Deck** 行记录：是否已迁入 Deck、`bilingualLayout`、附图状态。  
**通览 Deck（全概念）**：本文件 **§0—附录 B** 全部 `####`（至 **附录 C** 前，**90** 条）→ [concept_timeline_parser.py](./timeline-deck/concept_timeline_parser.py) → [deck_screen_enrich.py](./timeline-deck/deck_screen_enrich.py)（观众屏英文 + 去重）→ [epochs-data.json](./timeline-deck/epochs-data.json)（`python3 timeline-deck/build-epochs-data.py`）· [prototype-dial-v2.html](./timeline-deck/prototype-dial-v2.html)。**23** 条精修见 `epochs-curated.json`；中文留在 `zh` / `scenarioZh` / `notes`，**不在观众屏渲染中文**。附录 D **24 ◆** 仍为通览子集对照。

---

## 0. 图例与阅读方式

| 字段 | 说明 |
|------|------|
| **时间** | 优先 **`YYYY-MM`**（同月多条按文内顺序）；产品发布可取 **`YYYY-MM-DD`** |
| **类型** | 学术 · 工程模式 · 产品 · 协议 · 基础设施 · 治理 · 现象 |
| **一句话** | **概要** — 每个大概念顶行用 `> **一句话**` 给出定义级摘要 |
| **缩写/全拼** | 如 **RLHF** — Reinforcement Learning from Human Feedback（基于人类反馈的强化学习） |
| **↑ 依赖 / → 引出 / ↔ 并列** | 概念逻辑链（前置 · 后续 · 同层分叉） |
| **背景** | 时代与产业语境（当时大家在做什么、技术处在哪） |
| **痛点（出现前）** | **本概念针对的**、在其出现**之前**的撞墙——谁缺什么、为何忍不了。**不是**本概念局限，**不是**本概念贡献。Deck 观众屏：**Target gap · before**（JSON：`problem` / `problemEn`） |
| **解决的问题** | （遗留 Markdown 字段名；写作时按 **痛点（出现前）** 理解） |
| **人物/机构 · 论文/来源** | 不含 URL |
| **子概念** | 缩进；含 **对比 ⇄**、**趣闻**、**时代背景** 时标出 |
| **场景（业务可感知）** | 非技术人员能联想的一条落地画面（医疗/审批/客服等） |

**标记**：**◆ 里程碑** · **★ 重点** · 无标记 = 备查

### 0.3 痛点 vs 贡献 vs 局限（Deck「Target gap · before」语义）

年表与 Deck 左栏 **Background → Target gap · before → Thesis** 分工如下：

| 写什么 | 字段 | 时间视角 | 句式示例 |
|--------|------|----------|----------|
| 时代语境 | **背景** · `bg` / `bgEn` | 当时 | *Post-war compute grew; CV chased better models while datasets stayed tiny.* |
| **针对的痛点（出现前）** | **痛点** · `problem` / `problemEn` | **此概念出现之前** | 正文宜写清**主体**：*Clinicians needed…* · *Teams could not…* · *NLP lacked…* |
| 本概念贡献 | **一句话** / Thesis · `zh` / `en` | 此概念带来 | *Word2Vec made semantics geometric.* |
| 本概念 trade-off | **子概念 · 局限** · `subs` / `chainOut` | 此概念之后仍存 | *RNN trains step-by-step → hard to parallelize → Transformer.* |

**行标签怎么读**

| 观众屏 EN | 讲者稿中文 | 含义 |
|-----------|------------|------|
| **Target gap · before** | **针对痛点（出现前）** | 这一里程碑**要解决的**、在它**诞生之前**世界上缺什么/什么在痛——**不是**概念自身的 bug |

**常见混写（须拆开）**

| 误写入「痛点/解决的问题」 | 应改到 |
|---------------------------|--------|
| 本概念**能做什么**（Disambiguate… · Object/Link/Action…） | Thesis 或子概念 |
| 本概念**自身缺陷**（难并行、梯度消失、幻觉） | **子概念 · 局限** 或 `chainOut` |
| 本概念**揭示/证明的现象**（ELIZA 效应） | Thesis |
| 竞品动态、行业试水（platforms competed…） | Background 或 Thesis |

新条优先写 `- **痛点**`；旧条 `- **解决的问题**` 仍被解析，逐步按上表修订。

**时代分段**

```text
Part 0  1950s—2005  符号 AI → 统计 ML → 互联网搜索推荐
Part 1  2006—2016   深度学习复兴 → 表示学习
Part 2  2017—2021   Transformer 时代 → GPT-3 / Scaling Law
Part 3  2022—2023   ChatGPT 破圈 → RAG / Agent / 开源权重
Part 4  2024—2026   多模态统一 · 推理模型 · MCP · 个人助理现象
附录    多模态生成支线 · **G RLHF 读懂** · **H Agent 生态** · CONCEPT-COVERAGE 对照
```

---

# Part 0 · 符号 AI 与统计机器学习（1950s—2005）

## 1950s—1960s · AI 作为学科诞生

#### ◆ 1956 · Artificial Intelligence（人工智能 · 学科命名）

- **类型**：学术 / 运动
- **背景**：二战后计算力提升；数学家与认知科学家探索「机器能否思考」
- **解决的问题**：将人类推理形式化并用计算机实现
- **人物/机构**：McCarthy、Minsky、Shannon、Rochester 等；**Dartmouth Workshop**
- **论文/来源**：Dartmouth Summer Research Project on Artificial Intelligence (1956)

  - **子概念 · 符号主义 Symbolic AI**：用显式规则与逻辑表示知识，而非数值学习

- **Timeline Deck**：`id: 1956` · 附图 ✅

![1956 Dartmouth Conference — AI founding figures](./ppt/reference-assets/curated/static/ref/dartmouth-1956-ai-founders.png)

#### 1966 · ELIZA（对话程序原型）

- **类型**：产品 / 学术
- **背景**：早期自然语言「伪理解」实验
- **痛点**：尚无证据：程序能否在**没有真正理解**的情况下，仍让用户感到被听懂？
- **解决的问题**（→ 贡献，见 Thesis）：揭示 **ELIZA 效应**——用户会对程序产生「被理解」错觉
- **人物/机构**：Weizenbaum，MIT
- **论文/来源**：ELIZA—a computer program for the study of natural language communication between man and machine (1966)

- **Timeline Deck**：`id: eliza` · 附图 ✅

![ELIZA DOCTOR script conversation · Wikipedia](./ppt/reference-assets/curated/static/ref/eliza-conversation.png)

---

## 1970s—1980s · 专家系统黄金期

#### ◆ 1976 · Expert System / MYCIN（专家系统）

> **一句话**：把**感染科专家用药细则**写成 IF-THEN 规则——每条决策**可逐条核对**；规则库一膨胀就难以维护，成为 80 年代 **AI 冬天**的重要背景之一。

- **场景（业务可感知）**：像把**感染科主任医师**「血流感染该用什么抗生素」的 checklist **写进程序**——业务方能问「为什么开这个药」，而不是只信一个黑盒分数。
- **缩写/全拼**：**ES** — Expert System（专家系统）· **MYCIN** — Stanford 血液感染治疗咨询专家系统（专名，非通用缩写）
- **↑ 依赖**：符号主义 Symbolic AI（◆ 1956）
- **→ 引出**：★ 1980s XCON · ★ BRM/DMN · 与今日 **LLM 读文档 + 规则改费率** 并存（非二选一）
- **类型**：学术 · 工程模式
- **背景**：符号 AI 把**领域专家经验**固化为显式 **IF-THEN 规则**（**知识库**与**推理机**分离）
- **解决的问题**：医学诊断等**窄域决策**——要**可解释、可回放**（对比后来说不清的神经网络黑盒）
- **人物/机构**：Shortliffe 等 · **Stanford**
- **论文/来源**：Computer-based medical consultations: MYCIN (1976)；相关：Rule-based expert systems

  - **子概念 · 知识库 Knowledge Base**：与 **推理机 Inference Engine** 分离——「记什么」和「怎么推」拆开维护
  - **子概念 · 置信因子 Certainty Factor**：证据不完整时仍给出**带置信度的**治疗建议
  - **子概念 · 规则爆炸 Rule explosion**：领域稍变就要改大量规则 → **写不完、难维护**
  - **撞墙**：维护成本失控 → 80 年代末 **AI 冬天** 诱因之一；产业重心转向 **从数据中学习**（→ 本 Part 后段 ML）

- **对比 ⇄**：**专家系统** — 窄域、可审计、难扩展 · **神经网络（后文）** — 强泛化、难逐条解释

- **与今日 LLM**：模型擅长读材料、写说明；**授信、折扣、合规审批**仍常走 **DMN / 规则引擎**（见 ★ 1980s—1990s BRM）

- **Timeline Deck**：已迁入 [prototype-dial-v2.html](./timeline-deck/prototype-dial-v2.html) · `id: 1976` · 方法见 [DESIGN-METHOD.md](./timeline-deck/DESIGN-METHOD.md) · `editorial` · EN 屏 + 八段 `notes` · 附图 ✅ **可点击 lightbox 大图**

#### ★ 1980s · 商业 Expert System 与 XCON

- **类型**：产品
- **背景**：DEC 等公司将专家系统用于配置、故障诊断
- **解决的问题**：把资深工程师经验产品化
- **人物/机构**：Digital Equipment Corporation (DEC)
- **论文/来源**：XCON/R1 等工业案例（商业系统，无单一论文）

- **Timeline Deck**：年表备查 · **Deck 跳过**（Workshop 不单页呈现；1976 页脚一带而过）

#### ★ 1980s—1990s · Rule Engine / 业务规则管理（BRM）

- **类型**：工程模式 / 产品
- **背景**：专家系统式思想进入**企业软件**（保险、银行、电信）
- **解决的问题**：折扣、授信、审批等**硬约束、可回放**逻辑
- **人物/机构**：ILOG、Fair Isaac；后 **DMN**（Decision Model and Notation）标准化
- **论文/来源**：Business Rules Management Systems 产业实践；DMN 1.0 (OMG, 2015)

  - **子概念 · DMN**：业务流程中决策表的标准表示——**今天仍在**，与 LLM 并存（LLM 读文档，改费率仍走规则）

- **Timeline Deck**：年表备查 · **Deck 跳过**（Workshop 不单页呈现；1976 页脚一带而过）

---

## 1990s—2000s · 统计机器学习与互联网 AI

#### ★ 1990s · Machine Learning / 特征工程（统计学习兴起）

- **类型**：学术 / 工程模式
- **背景**：符号 AI 遇瓶颈；**从数据中学习模式**成为主流
- **解决的问题**：手写规则不可扩展 → **特征 + 模型**（SVM、决策树、随机森林）
- **人物/机构**：Vapnik (SVM)、Breiman (Random Forest) 等
- **论文/来源**：Support Vector Networks (1995)；Random Forests (2001)

  - **子概念 · 特征工程 Feature Engineering**：领域专家设计输入——**一任务一模型**烟囱的来源

- **Timeline Deck**：`id: machine-learning` · 附图 ✅

![Support vectors and maximum-margin hyperplane · GeeksforGeeks](./ppt/reference-assets/curated/static/ref/support-vectors-hyperplane-geeksforgeeks.webp)

![Random Forest · many trees, majority vote · DataHacker.rs](./ppt/reference-assets/curated/static/ref/random-forest-majority-voting-datahacker.jpg)

#### ★ 1998 · Web Search / PageRank（搜索排序）

- **类型**：工程模式 / 产品
- **背景**：互联网信息爆炸
- **解决的问题**：在海量网页中**排序**最相关结果——用户第一批「觉得聪明」的后台 AI
- **人物/机构**：Page、Brin；Google
- **论文/来源**：The PageRank Citation Ranking: Bringing Order to the Web (1998)

  - **子概念 · 搜索排序 Learning to Rank**：后续与 ML 深度结合
  - **关联 · BM25**（1970s 概率检索）：2010s 后常与向量检索组成 **Hybrid Search**（见 Part 3）

- **Timeline Deck**：`id: web-search` · 附图 ✅

![Browser start page with search · MDN](./ppt/reference-assets/curated/static/ref/search-engine-browser.jpg)

#### 2000s · Recommendation / CTR 预测（推荐系统）

- **类型**：工程模式 / 产品
- **背景**：电商、广告、内容平台
- **解决的问题**：个性化推荐、点击率预估
- **人物/机构**：Amazon、Netflix、阿里巴巴、字节等
- **论文/来源**：Matrix Factorization for Recommendation (Koren et al., 2009)；Industrial scale CTR 产业论文众多
- **要点**：从「关注图」到「兴趣图」——行为信号（停留、跳过、点击）驱动 **排序 · 个性化 · 学习 · 自适应** 的决策引擎，而非仅展示视频列表

> **📷 参考图** · Deck · `recommendation-decision-engine.png`（Follow graph vs interest graph · decision engine · 教学引用）

![Recommendation decision engine · follow graph vs interest graph](./ppt/reference-assets/curated/static/ref/recommendation-decision-engine.png)

  - **撞墙**：**一任务一模型**、烟囱林立 → 需要通用能力接口（见 Part 2 LLM）

---

# Part 1 · 深度学习与表示学习（2006—2016）

## 2006—2012 · 深度学习复兴

#### ◆ 2007-06 · CUDA（GPU 通用计算 · NVIDIA）

- **类型**：基础设施 / 平台
- **背景**：GPU 长期只做图形渲染；**GPGPU** 需要让开发者用 C/C++ 直接调用 GPU 大规模并行算力
- **解决的问题**：CPU 训练深层网络不现实；缺少统一、可编程的 GPU 计算 API
- **人物/机构**：**NVIDIA**（Ian Buck、John Nickolls 等）；1993 年成立，2006-11 随 GeForce 8800 公开 CUDA；**2007-06 CUDA 1.0** 正式发布
- **论文/来源**：[CUDA Zone](https://developer.nvidia.com/cuda-zone) · [Wikipedia · CUDA](https://en.wikipedia.org/wiki/CUDA)
- **要点**：CUDA = **Compute Unified Device Architecture**；Host (CPU) 调度 **kernel**，Device (GPU) 并行执行——为 AlexNet 双 GPU 训练提供软件栈
- **与深度学习关系**：ImageNet 提供数据、CUDA 提供算力、CNN 提供模型——**2012 转折的三要素之一**（见 ImageNet / AlexNet 节点）

> **📷 参考图** · Deck · `nvidia-logo.svg` · `cuda-nvidia-ai-revolution.webp`（Medium / NotebookLM 风格 CUDA 信息图）

#### ◆ 2009 · ImageNet（大规模视觉数据集）

- **类型**：学术 / 基础设施
- **背景**：2006 前后计算机视觉圈**重模型、轻数据**；李飞飞认为需要反映真实世界多样性的**更大规模标注数据**
- **解决的问题**：不同算法不可比、公开数据集太小；「靠更多数据提升性能」一度不被主流相信
- **人物/机构**：**Fei-Fei Li（李飞飞）** 领衔，Stanford；与 **WordNet** 共同开发者 **Christiane Felbaum** 会面（2007）后确定「WordNet 本体 + 图像」路线；**Amazon Mechanical Turk** 众包标注
- **论文/来源**：ImageNet: A Large-Scale Hierarchical Image Database (2009)；科普梳理 [Pinecone · ImageNet & AlexNet](https://www.pinecone.io/learn/series/image-search/imagenet/)
- **规模与结构**：首版约 **1200 万**张图、**2.2 万**类别；类别沿 **WordNet 层级**上卷（如 mammal → canine → Siberian husky）
- **竞赛**：**ILSVRC**（2010 起）在 1000 类子集上成为 CV 主 benchmark——为 2012 AlexNet 转折备好舞台
- **与深度学习关系**：没有 ImageNet 的大规模标注与统一评测，**AlexNet 无法证明「深度 + 数据 + GPU」可行**（见下一节点）

> **📷 参考图** · Deck P11 · `imagenet-wordnet-hierarchy.png`（WordNet 层级示例）· `fei-fei-li-portrait.jpg`

#### ◆ 2012 · Deep Learning / AlexNet（ImageNet 突破）

- **类型**：学术 / 范式
- **背景**：**2012-09-30** ILSVRC 结果发布；深层 **CNN** + **CUDA GPU** 训练在 ImageNet 上首次大幅领先
- **解决的问题**：**手工特征 + 浅层分类器**（传统 ML 管线）在视觉任务上触及天花板；深度网络此前被认为「不实用」
- **人物/机构**：Krizhevsky、Sutskever、Hinton；University of Toronto
- **论文/来源**：ImageNet Classification with Deep Convolutional Neural Networks (2012)
- **里程碑数据**：AlexNet **top-5 错误率比第二名低 9.8 个百分点**；8 层、约 6000 万参数、双 GPU、ReLU
- **范式对比**：传统 ML = 人工特征提取 + 分类器；深度学习 = **端到端**神经网络同时学特征与分类（见 Deck P12 对比图）

  - **子概念 · CNN**：卷积神经网络——从边缘/纹理到抽象概念的分层表示；后扩展到语音等
  - **子概念 · GPU 训练**：算力成为 AI 竞赛要素；与 ImageNet 数据规模形成「数据 × 算力 × 深度」三角

> **📷 参考图** · Deck P12 · `ml-vs-deep-learning.jpeg`（ML vs DL 特征工程对比）· `cnn-architecture-convolution-pooling.png`（CNN 卷积/池化/分类流程）

- **链条**：CUDA (2007) → ImageNet (2009) → AlexNet (2012) → Word2Vec / 现代表示学习

#### ★ 2013 · Word2Vec / Distributed Representation（词向量）

- **类型**：学术
- **背景**：NLP 需要**稠密向量**表示词语语义
- **解决的问题**：传统 one-hot 无法表达相似度；为 **Embedding / RAG** 奠基
- **人物/机构**：Mikolov 等，Google
- **论文/来源**：Efficient Estimation of Word Representations in Vector Space (2013)；Distributed Representations of Words and Phrases (2013)

  - **子概念 · Skip-gram / CBOW**：训练词向量的两种架构
  - **演进**：2018+ **Contextual Embedding**（BERT）取代静态词向量用于下游

> **📷 参考图** · `llm-universe` · 词 Embedding 与语义相近

| | |
|:---:|:---:|
| ![Embedding 示意](./ppt/reference-assets/curated/llm-universe/C3-1-embedding.png) | ![语义相似](./ppt/reference-assets/curated/llm-universe/C3-2-similar.png) |

#### ◆ 2013 · RNN / LSTM（循环神经网络）

- **类型**：学术 / 架构
- **背景**：NLP 需**按时间步**读入 token；Word2Vec 给出词向量后，仍需网络**记住前文**才能建模句子
- **痛点**：Word2Vec 之后，NLP 仍缺**按时间步读序列并记住前文**的模型——句子顺序与长程上下文无法仅靠静态词向量表达
- **解决的问题**（→ 贡献）：序列记忆 · 变长输入逐步编码 · 语言建模 / 机器翻译的**时序主干**（Transformer 之前）
- **人物/机构**：Elman (RNN, 1990) · **Hochreiter & Schmidhuber (LSTM, 1997)** · 2010s 深度学习复兴后广泛用于 NLP/语音
- **论文/来源**：Long Short-Term Memory (1997) · [Colah · Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)

  - **子概念 · Hidden state**：\(h_t\) 携带「到目前为止读到了什么」
  - **子概念 · LSTM gates**：forget / input / output 门缓解**梯度消失**，支撑更长上下文
  - **局限**：逐步递推 → **难并行**；极长依赖仍吃力——为 2014 Seq2Seq bottleneck 与 2017 Transformer 铺路

> **📷 参考图** · Deck · `rnn-unrolled-colah.png`（展开 RNN 链）· `lstm-chain-colah.png`（LSTM 单元链 · Colah）

#### 2014 · Sequence-to-Sequence / Encoder-Decoder

- **类型**：学术 / 架构
- **背景**：机器翻译等序列任务
- **解决的问题**：变长输入→变长输出
- **人物/机构**：Sutskever 等，Google
- **论文/来源**：Sequence to Sequence Learning with Neural Networks (2014)

  - **子概念 · Attention（Bahdanau）**：2015 加入对齐机制——**Transformer 的直接前驱**

> **📷 参考图** · Deck · `seq2seq-encoder-decoder-medium.webp`（Encoder → thought vector → Decoder）

#### 2014 · GAN（生成对抗网络）

- **类型**：学术
- **背景**：可学习的数据生成分布
- **解决的问题**：生成逼真样本（图像等）
- **人物/机构**：Goodfellow 等
- **论文/来源**：Generative Adversarial Networks (2014)

  - **关联**：后演进为 **Diffusion Models**（Part 4 图像生成支线）

> **📷 参考图** · Deck · `GAN.png`（Generator vs Discriminator · 假钞类比）

#### ◆ 2016 · AlphaGo（强化学习 + 深度学习）

- **类型**：产品 / 学术
- **背景**：围棋复杂度极高，被视为 AI 里程碑
- **解决的问题**：长期规划 + 直觉评估
- **人物/机构**：DeepMind / Google；Silver 等
- **论文/来源**：Mastering the game of Go with deep neural networks and tree search (2016)

  - **子概念 · Monte Carlo Tree Search (MCTS)**：与神经网络策略/value 结合
  - **产业影响**：提升公众与资本对「AI 能做什么」的预期

> **📷 参考图** · Deck · `alphago-lee-sedol-medium.webp`（AlphaGo vs 李世石 · Medium 插画）

#### ★ 2015 · Knowledge Distillation（知识蒸馏 · 经典）

> **一句话**：**蒸馏** 让小模型（Student）模仿大模型（Teacher）的输出分布——**把能力「压缩」进更小模型**，不是重新预训练。

- **缩写/全拼**：**Knowledge Distillation** — 知识蒸馏
- **↑ 依赖**：Teacher 模型 · 训练数据或 Teacher logits
- **→ 引出**：**2025 DeepSeek-R1-Distill** · 边缘/内网小模型推理
- **↔ 对比 · LoRA**：LoRA **改行为/适配**；蒸馏 **迁移 Teacher 能力到更小架构**
- **类型**：学术 / 工程模式
- **人物/机构**：Hinton 等
- **论文/来源**：Distilling the Knowledge in a Neural Network (2015)

> **📷 参考图** · Deck · `knowledge-distillation-teacher-student.webp`（Teacher 软标签 + 硬标签 → Student）

---

# Part 2 · Transformer 与大语言模型奠基（2017—2021）

> **📷 全场地图（LLM 技术演进总览）** · 来源 `llm-universe`

![LLM 技术演进总览](./ppt/reference-assets/curated/llm-universe/C1-1-LLMs_0925_final.png)

## 2017—2019 · 「Attention Is All You Need」与预训练范式

#### ◆ 2017-06 · Transformer

- **类型**：学术 / 架构
- **背景**：RNN/CNN 并行差、长程依赖难
- **解决的问题**：**并行训练** + **长程依赖** + 统一序列建模框架
- **人物/机构**：Vaswani 等，Google Brain
- **论文/来源**：Attention Is All You Need (2017)

  - **子概念 · Self-Attention**：序列内部相关性
  - **子概念 · Multi-Head Attention**
  - **子概念 · Position Encoding**
  - **意义**：几乎所有现代 LLM、ViT、扩散 Transformer 的骨架

> **📷 参考图** · Deck P · [`transformer-dev-explained.webp`](https://dev.to/evanlausier/transformers-explained-449b) · [`transformer-mathworks-original-architecture.png`](https://blogs.mathworks.com/deep-learning/2024/10/31/transformer-models-from-hype-to-implementation/) · 备：[Jay Alammar Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) · `static/ref/`

| | |
|:---:|:---:|
| ![Transformer Encoder-Decoder Stack](./ppt/reference-assets/curated/static/ref/transformer.png) | ![Self-Attention 可视化](./ppt/reference-assets/curated/static/ref/transformer-self-attention.png) |

#### ★ 2018 · BERT（双向预训练）

- **类型**：学术 / 模型
- **背景**：**预训练 + 微调**范式成熟
- **解决的问题**：「读懂」文本——分类、抽取、问答
- **人物/机构**：Devlin 等，Google
- **论文/来源**：BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding (2018)

  - **子概念 · Masked Language Model (MLM)**
  - **路线**：**Encoder-only** — 理解型

> **📷 参考图** · `so-large-lm` · Encoder-Decoder / BART 变换（理解↔生成路线对照）

![BERT / BART 变换示意](./ppt/reference-assets/curated/so-large-lm/bart-transformations.png)

#### ★ 2018-06 · GPT-1 / 生成式预训练（Generative Pre-Training）

- **缩写/全拼**：**GPT** — **Generative Pre-trained Transformer**（生成式预训练 Transformer）
- **类型**：学术 / 模型
- **背景**：同一 Transformer，**自回归**预测下一 token
- **解决的问题**：**生成**连贯文本；统一多种 NLP 任务
- **人物/机构**：Radford 等，OpenAI
- **论文/来源**：Improving Language Understanding by Generative Pre-Training · **2018-06-11**（OpenAI 发布）

  - **路线**：**Decoder-only** — 生成型 → **GPT 系列主线**

- **Timeline Deck**：`id: gpt-1` · 附图 ✅

![GPT series roadmap · GPT-1 released Jun 11, 2018 → GPT-4 · OpenAI timeline](./ppt/reference-assets/curated/static/ref/gpt-series-timeline-openai.png)

#### ★ 2018 · RAI / Responsible AI（负责任 AI）

> **一句话**：**RAI** 是企业在 AI **全生命周期**中的**公平、透明、隐私、安全、问责**框架——组织级治理，**不能**被 RLHF 单独替代。

- **缩写/全拼**：**RAI** — Responsible AI（负责任的人工智能）
- **↑ 依赖**：ML/AI 进入大规模产品
- **→ 引出**：AI Principles · **Harness** · 红队 · Guardrails · 行业合规
- **类型**：治理
- **背景**：2010s 视觉/推荐误标签等事件；2018 前后 Google、Microsoft 等公开 **AI 原则** 与 RAI 组织
- **人物/机构**：Google PAIR、Microsoft Responsible AI 等
- **与 RLHF 关系**：RLHF 对齐**单模型输出**；RAI 管**产品、流程、组织**

#### ★ 2019-02 · GPT-2

- **类型**：学术 / 模型
- **背景**：Scaling 参数量与数据
- **解决的问题**：零样本任务迁移初现
- **人物/机构**：Radford 等，OpenAI
- **论文/来源**：Language Models are Unsupervised Multitask Learners (2019)

  - **子概念 · Zero-shot**：不给例子直接做任务

> **📷 参考图** · `llm-universe` · GPT 系列时间线（GPT-1→GPT-4 路线）

![GPT 系列演进](./ppt/reference-assets/curated/llm-universe/C1-1-GPT_series.png)

#### 2019 · T5（Text-to-Text Transfer Transformer）

- **缩写/全拼**：**T5** — **Text-to-Text Transfer Transformer**（文本到文本迁移 Transformer）
- **类型**：学术 / 模型
- **背景**：Google 统一「一切任务为 text-to-text」
- **解决的问题**：多任务格式统一——翻译、分类、相似度、摘要都变成「输入字符串 → 输出字符串」
- **人物/机构**：Raffel 等，Google
- **论文/来源**：Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (2019/2020)

  - **↔ 与 BERT / GPT 区别**：
    - **BERT** = Encoder-only，双向「读懂」，常接分类头
    - **GPT** = Decoder-only，从左到右「续写」
    - **T5** = **Encoder–Decoder**，输入整句双向编码，输出逐 token 生成；任务靠前缀（如 `translate:` / `summarize:`）

- **Timeline Deck**：`id: t5` · 附图 ✅

![T5 text-to-text · vs BERT / GPT architectures · Deep (Learning) Focus](./ppt/reference-assets/curated/static/ref/t5-text-to-text-transformer-substack.png)

---

## 2020—2021 · GPT-3、Scaling Law 与对齐前夜

#### ◆ 2020-04 · LLM（Large Language Model · 大语言模型）

> **一句话**：**LLM（大语言模型）** 在 Workshop 里指 **Transformer 骨架 + 大规模自监督预训练 + 通用任务接口（Prompt/微调）** 的语言模型——**产业热词在 2020 GPT-3 前后固化**；技术谱系可追溯到 **2018 BERT/GPT 预训练范式**，但「狭义 LLM」强调 **规模化后的 emergent 通用能力**，不是「有个语言模型就叫 LLM」。

- **缩写/全拼**：**LLM** — Large Language Model（大语言模型）；口语 **大模型** 常指同一类，但工程上要区分 **架构 / 规模 / 产品形态**
- **↑ 依赖**：**Transformer**（骨架）· **BERT / GPT-1/2**（预训练范式）· **Scaling Laws**（为何「Large」）
- **→ 引出**：**GPT-3**（175B 破圈实例）· **ChatGPT**（产品化）· **RAG / 对齐**（补私有知识与指令）
- **↔ 关系 · 不是一回事**：
  - **Transformer** = **架构**（Self-Attention 堆叠）；RNN、ViT、扩散也用 Transformer，**≠ LLM**
  - **BERT** = **Encoder-only** 预训练 LM，擅长「读懂」；是 LLM **家族**一员，但媒体口语里的「LLM」多指 **Decoder / Chat** 路线
  - **GPT** = **Decoder-only** 自回归预训练 **产品谱系**（GPT-1→4→…）；**GPT-3 是 LLM 破圈的标志性 checkpoint**，不是 LLM 的定义本身
  - **Word2Vec / 小 BERT-base 单任务微调** = 传统 **小模型 / 任务专用** 路线，**不算** Workshop 所说的现代 LLM
- **类型**：概念 / 工程统称 · **里程碑（定义页）**
- **背景**：2018–2019 预训练 LM 已存在；2020 **GPT-3 + API** 后 **LLM** 成为产业热词
- **解决的问题**：给听众一个**可操作的定义**——何时说 LLM、何时说 SLM、与 Transformer/GPT/BERT 如何分层

  - **子概念 · 诞生时间（狭义）**：**2020-05 前后** — GPT-3 论文/API 把「一个模型多种任务」推到主流；**2022-11 ChatGPT** 把 LLM 推到消费级
  - **子概念 · 技术谱系（广义）**：**2017 Transformer** → **2018 预训练** → **2020 Scaling** → **2020+ LLM 称谓固化**
  - **子概念 · 核心特征（现代 LLM）**：① Transformer 基座（多为 Decoder）② **大规模**自监督预训练（文本/代码）③ **通用**任务面（Prompt / SFT / RLHF，非一任务一架构）④ **自回归** next-token 接口 ⑤ 规模化后出现 **In-context Learning** 等 emergent 行为
  - **子概念 · Large vs Small · 0.5B 算不算？**：**参数量 alone 无全球统一红线**——**0.5B** 在 2024+ 产业语境多称 **SLM / 小语言模型**（边缘、端侧、专用）；是否叫 LLM 看 **是否走「通用预训练基座 + 多任务接口」** 而非单次分类头。**7B–70B** 常被视为开源 LLM 主力带；**100B+** 为 Frontier。**Chinchilla** 提醒：小参数 + 足够数据也可很强——「Large」= 预训练 **算力/数据/参数** 规模化，不是数字迷信
  - **子概念 · 与 GPT-3 分工**：本页 **定义 LLM**；下一页 **GPT-3** 讲 **175B + Few-shot 破圈** 这一 **实例**

> **📷 参考图** · `llm-universe` · LLM 技术演进总览；[GeeksforGeeks · NLP vs LLM](https://www.geeksforgeeks.org/nlp/nlp-vs-llm/) · AI⊃ML⊃DL，LLM = NLP ∩ DL

| | |
|:---:|:---:|
| ![LLM 技术演进总览](./ppt/reference-assets/curated/llm-universe/C1-1-LLMs_0925_final.png) | ![NLP vs LLM · AI/ML/DL 嵌套](./ppt/reference-assets/curated/static/ref/nlp-vs-llm-geeksforgeeks.webp) |

#### ◆ 2020-05 · GPT-3（大模型规模化破圈）

> **一句话**：GPT-3 用 **175B 级参数 + In-context Learning** 证明「一个 API、多种任务」可规模化——是 **LLM 定义页** 的 **标志性实例**；技术谱系可追溯到 **2018 GPT-1 / 2019 GPT-2**。

- **缩写/全拼**：**GPT-3** — Generative Pre-trained Transformer 3；**LLM** — Large Language Model（大语言模型，**行业统称**，非 GPT-3 发明）
- **↑ 依赖**：Transformer · GPT-1/2 · Scaling Laws
- **→ 引出**：对齐（SFT/RLHF）· ChatGPT · RAG 产业化 · API 商业模式
- **类型**：学术 / 模型 / **里程碑**
- **背景**：算力、数据、参数量**规模化**
- **解决的问题**：**Few-shot / In-context Learning** — Prompt 里给例子即可做任务，**不改权重**
- **人物/机构**：Brown 等，OpenAI
- **论文/来源**：Language Models are Few-Shot Learners (2020)

  - **子概念 · Few-shot / Zero-shot / In-context Learning**
  - **子概念 · API 化**：能力以 **API** 交付 → 企业集成起点
  - **撞墙**：不知企业私有知识；裸模型不听指令 → **对齐 + RAG**
  - **⇄ 称谓说明**：论文标题写 *Language Models are Few-Shot Learners*，未强调「LLM」四字；**2020 后**媒体与产业以 **LLM** 统称 GPT-3 类模型

#### ◆ 2020-01 · Scaling Laws（缩放定律）

- **类型**：学术 / 工程规律
- **背景**：训练大模型成本极高，需可预测收益
- **解决的问题**：参数量、数据量、算力与 loss 的**幂律关系**——是否继续 scale
- **人物/机构**：Kaplan 等，OpenAI；后 Chinchilla (Hoffmann et al., DeepMind, 2022) 修正数据/参数配比
- **论文/来源**：Scaling Laws for Neural Language Models (2020)；Training Compute-Optimal Large Language Models (2022)

  - **子概念 · Chinchilla Optimal**：给定算力预算，最优参数/数据配比
  - **产业意义**：支撑「更大 generally 更强」投资逻辑（后有 **MoE** 等效率路线）

> **📷 参考图** · `llm-universe`

![Scaling Law 缩放定律](./ppt/reference-assets/curated/llm-universe/C1-1-Scaling_law.png)

#### ★ 2020-10 · RAG（Retrieval-Augmented Generation · 论文提出）

> **一句话**：**RAG** — 生成前先**检索**外部文档片段，再让模型据片段作答，缓解幻觉与知识截止。

- **缩写/全拼**：**RAG** — Retrieval-Augmented Generation（检索增强生成）
- **↑ 依赖**：预训练 LLM · Embedding / 向量检索（Word2Vec 以来）
- **→ 引出**：VectorDB · Hybrid Search · Rerank · GraphRAG · Agentic RAG（2023+）
- **类型**：学术 / 工程模式
- **背景**：LLM **知识截止、幻觉**；企业文档在库外
- **解决的问题**：生成前**检索外部知识**并 conditioning
- **人物/机构**：Lewis 等，Facebook AI (Meta)
- **论文/来源**：Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)

  - **子概念 · 朴素 RAG**：retrieve → concatenate → generate
  - **产业化**：2023 起与 VectorDB、Hybrid Search 等组合（见 Part 3）

> **📷 参考图** · Deck · [`rag-agentic-medium.webp`](https://miro.medium.com/v2/resize:fit:1400/format:webp/0*MwqEsP6YWzxVmaPT.gif)（Agentic RAG 流程 · Medium）· 备：`llm-universe` · C1-1-RAG / C1-2-RAG

#### 2021-01 · Switch Transformer / MoE（混合专家 · 早期大规模）

- **类型**：学术 / 架构
- **背景**：Dense 模型推理成本随参数量线性恶化
- **解决的问题**：**总参数量大、每 token 只激活子集专家** → 降推理成本
- **人物/机构**：Fedus 等，Google
- **论文/来源**：Switch Transformers: Scaling to Trillion Parameter Models (2021)

  - **子概念 · MoE (Mixture of Experts)**：路由网络选 Top-K 专家
  - **后续产品**：Mixtral (2023)、DeepSeek-V3 (2024)、GPT-4 传闻 MoE

> **📷 参考图** · `so-large-lm`（上）· `hands-on-llm`（下）

| | |
|:---:|:---:|
| ![MoE 架构 so-large-lm](./ppt/reference-assets/curated/so-large-lm/moe-figure.png) | ![MoE bonus hands-on-llm](./ppt/reference-assets/curated/hands-on-llm/bonus_moe.png) |

#### ★ 2021 · Codex / GitHub Copilot（代码 LLM 产品化）

> **一句话**：**OpenAI Codex** 是在 **GPT-3** 基座上、用 GitHub 等海量代码 **微调** 的专用代码模型——**GitHub Copilot** 把它产品化为 IDE 内补全，是研发侧第一批大规模「AI 写代码」体验；今日 **Cursor / Claude Code / OpenAI Codex CLI** 同属「GPT 系推理 + 工具 + 沙箱」的 **Coding Agent** 谱系，能力远超 2021 单行补全。

- **缩写/全拼**：**Codex** — OpenAI 代码专用 LM（2021 论文模型）；**Copilot** — GitHub 联合 Microsoft 的 IDE 产品
- **↑ 依赖**：GPT-3 · Transformer · 大规模开源代码语料
- **→ 引出**：Cursor · **Claude Code** · Code Interpreter 沙箱 · DeepSeek-Coder · OpenAI **Codex CLI**（2025+ 云 Agent，名称继承）
- **类型**：产品 / 学术
- **背景**：2020 GPT-3 已能写短代码片段；OpenAI 在 **159GB GitHub 代码** 上继续微调，2021-06 Copilot Technical Preview、2021-07 论文 *Evaluating Large Language Models Trained on Code*
- **痛点**：IDE 里手写样板代码、反复查 API 文档打断心流——团队需要**不自己训练模型**也能在编辑器内获得生产级代码建议
- **解决的问题（→ 贡献）**：**代码 LLM 产品化**——自然语言意图 → 编辑器内多行补全（Fill-in-the-middle）
- **人物/机构**：Chen 等，OpenAI；GitHub / Microsoft
- **论文/来源**：Evaluating Large Language Models Trained on Code (2021)

  - **子概念 · Codex 与 GPT 的关系**：**同一 GPT 架构族**——GPT-3 通用预训练 → Codex **代码微调** → Copilot API；后续 GPT-4 / GPT-4o **内建**更强代码能力，2021 独立 Codex 权重逐步被通用 frontier 模型 + Agent 产品层取代，但 **「GPT + 代码」产品命名**（OpenAI Codex CLI）仍沿用
  - **子概念 · 研发工具演进（Copilot → Agent）**：

| 阶段 | 代表 | 模型层 | 产品形态 |
|------|------|--------|----------|
| **2021 补全** | GitHub Copilot | **Codex**（GPT-3 代码微调） | 行/块补全，人在回路 |
| **2023 IDE 助手** | Cursor、Copilot Chat | GPT-4 等 **通用 frontier** | 聊天 + 多文件 diff |
| **2025+ Coding Agent** | **Claude Code**、Cursor Agent、OpenAI Codex CLI | Claude / GPT + **Harness** | 仓库级：工具编排 · 沙箱 · 记忆 · 多步任务 |

  - **子概念 · 与 Cursor / Claude Code**：二者**不是** 2021 Codex 模型本身——而是 **IDE/终端 Harness**（读仓库、调 bash/git、沙箱执行）+ ** frontier 通用 LLM**（Claude Sonnet、GPT-4o 等）；Deck 配图「AI Coding Agent System」示意 **2025+ 完整栈**（Brain + Tools + Sandbox + Memory），**Codex 2021 只覆盖其中「代码补全」最早一环**
  - **子概念 · 名称辨析**：**OpenAI Codex CLI**（2025+ 云/终端 Agent）≠ 2021 论文权重——同名不同代；讲 Workshop 时建议：**2021 页讲「代码 LM 产品化起点」**，**2025 Claude Code 页讲「补全 → 仓库 Agent」**
  - **↔ 对比 · 今日主流产品定位**（2025–2026 · 勿与 2021 Codex 模型混为一谈）

**三条产品路线**（讲者先讲路线，再点名产品）

| 路线 | 含义 | 典型产品 |
|------|------|----------|
| **A · 插件** | 装进现有 IDE，不改编辑器 | Copilot · Amazon Q · Gemini Code Assist · Comate · **灵码/Qoder 插件** |
| **B · AI-native IDE** | 重做 IDE，AI 优先 | Cursor · Windsurf · **Google Antigravity** · Trae · CodeBuddy IDE · **CodeArts 码道** |
| **C · Agent / CLI** | 仓库/云级任务 + 沙箱 | Claude Code · Codex CLI · Devin · Jules · Qoder CLI · Replit Agent |

**国际 · 代表产品**

| 产品 | 厂商 | 典型模型 | 形态 | 定位 / 特点 |
|------|------|----------|------|-------------|
| **Codex（2021 模型）** | OpenAI | GPT-3 代码微调 | 模型/API | **历史起点**；Copilot 首代后端（权重已退役） |
| **GitHub Copilot** | Microsoft/GitHub | GPT-4 / o 系 | **A 插件** | 企业默认；GitHub 深度集成 · 补全→Chat→Agent |
| **Amazon Q Developer** | AWS | Claude/GPT 等 | **A 插件+CLI** | **AWS 原生**；IaC/安全扫描强，多云场景偏弱 |
| **Gemini Code Assist** | Google | Gemini | **A 插件** | GCP · Workspace · Android Studio |
| **Google Antigravity** | Google | Gemini（可选 Claude/GPT-OSS） | **B 平台+IDE** | **Agent-first 开发平台**（口语或误称 Gravity）；编辑器+终端+浏览器 Agent · Artifacts · Managed Agents API |
| **Google Jules** | Google | Gemini | **C 异步云 Agent** | 后台任务 → **开 PR** |
| **Cursor** | Anysphere | **多模型** | **B AI-IDE** | @codebase · Composer/Agent；个人/小团队 |
| **Windsurf** | Cognition（原 Codeium） | 多模型 | **B AI-IDE** | Cascade Agent；与 Devin 同厂 |
| **Claude Code（CC）** | Anthropic | Claude | **C CLI Agent** | 终端/仓库级 · **MCP** |
| **OpenAI Codex CLI** | OpenAI | GPT / o 系 | **C 云+CLI** | OpenAI 官方 Agent（**同名≠2021 权重**） |
| **Devin** | Cognition | 多模型 | **C 自治云 Agent** | 工单→独立沙箱→PR；高 autonomous、高价 |
| **Cody** | Sourcegraph | 多模型 | **A 插件** | **超大 monorepo** · 代码图跨仓库 |
| **Replit Agent** | Replit | 多模型 | **C 云端 IDE Agent** | 零配置 · 在线全栈 |
| **JetBrains Junie** | JetBrains | 多模型 | **A/C** | IntelliJ 系原生 Agent |

**国内 · 代表产品**

| 产品 | 厂商 | 典型模型 | 形态 | 定位 / 特点 |
|------|------|----------|------|-------------|
| **通义灵码 / Qoder CN** | 阿里云 | **Qwen** 系 | **A 插件 + C Agent/CLI** | 企业/VPC 私有化 · 阿里云生态 · MCP（魔搭）· 编程智能体模式 |
| **Trae** | 字节跳动 | 豆包/多模型 | **B AI-IDE** | 国内 AI-native IDE；**Builder** 端到端 · 与 MarsCode 产品线相关 |
| **MarsCode / 豆包编程** | 字节 | 豆包 | **A 插件 / 在线** | 轻量免费 · 上手快 |
| **Comate（文心快码）** | 百度 | ERNIE | **A 插件** | 百度云集成 · 设计稿转代码等 |
| **CodeBuddy** | 腾讯 | 混元等 | **A+B+C 三形态** | 插件+IDE+CLI · **腾讯云/微信**生态 |
| **CodeArts 码道** | 华为云 | GLM/DeepSeek/鸿蒙专模 | **B AI-IDE + Agent** | 鸿蒙/华为栈 · Skills · 项目级生成 |

  - **讲者一句**：先问听众用 **哪条路线**——插件（Copilot/灵码）· AI-IDE（Cursor/Trae/Antigravity）· Agent（CC/Codex CLI/Devin）；**2021 Codex** 只是 GPT 代码线的**模型层起点**；**Antigravity ≠ 2021 Codex**，是 Google 2025+ **Agent 开发平台**（常被口语叫 Gravity）。

- **Timeline Deck**：`id: codex` · `editorial` · 精修 ✅ · 附图 ✅

> **📷 参考图** · [ChatGPT AI Hub](https://chatgptaihub.com/) · 图一 **Agent 全栈** · 图二 **沙箱执行运行时**（非 2021 Codex 单模型）；**外发请核对版权/署名**

| | |
|:---:|:---:|
| ![AI Coding Agent System — architecture overview · ChatGPT AI Hub](./ppt/reference-assets/curated/static/ref/codex-ai-coding-agent-architecture.jpg) | ![Sandboxed AI Code Execution Environment · ChatGPT AI Hub](./ppt/reference-assets/curated/static/ref/codex-sandboxed-code-execution.jpg) |

#### ★ 2021-01 · CLIP（Contrastive Language-Image Pre-training）

> **一句话**：**CLIP** 用海量图文对训练**统一嵌入空间**——「图片和描述在同一向量空间里对齐」，是多模态理解与 Stable Diffusion 文本条件的共同地基。

- **缩写/全拼**：**CLIP** — Contrastive Language-Image Pre-training（对比语言-图像预训练）
- **↑ 依赖**：Transformer · 对比学习 · 大规模图文数据
- **→ 引出**：GPT-4V / 多模态 LLM · **Stable Diffusion 文本编码器** · 以图搜图
- **类型**：学术
- **背景**：要让模型「看懂」图像与文本的对应关系
- **解决的问题**：零样本图像分类、图文检索、为 **文生图** 提供 text encoder
- **人物/机构**：Radford 等，OpenAI
- **论文/来源**：Learning Transferable Visual Models From Natural Language Supervision (2021)

  **三步（配图）**：

  1. **Contrastive pre-training** — 图文双编码器 · batch 内对角线正对、非对角负对  
  2. **Classifier from label text** — 「A photo of a {label}.」模板 → 文本 embedding 当分类器权重  
  3. **Zero-shot prediction** — 新图 embedding 与各类文本 embedding 点积 · 最高相似度即预测  

> **📷 参考图** · [CLIP 三步 · OpenAI paper figure (Medium)](https://miro.medium.com/v2/resize:fit:3662/format:webp/1*tg7akErlMSyCLQxrMtQIYw.png)

![CLIP · contrastive pre-train → text classifier → zero-shot](./ppt/reference-assets/curated/static/ref/clip-contrastive-zero-shot.png)

#### ★ 2021 · LoRA（低秩适配微调）

> **一句话**：**LoRA** 只训练少量「低秩适配矩阵」，在**不改全量权重**的情况下把大模型适配到下游任务——私有化与部门助手的主路径。

- **缩写/全拼**：**LoRA** — Low-Rank Adaptation（低秩适配）；**QLoRA** — Quantized LoRA（量化 + LoRA）
- **↑ 依赖**：预训练 LLM / SFT 基座
- **↔ 并列对比 · 微调路线**：

| | **Full Fine-tuning** 全参微调 | **LoRA** | **QLoRA** |
|--|------------------------------|----------|-----------|
| 改什么 | 全部参数 | 小适配器 | 量化基座 + 适配器 |
| 成本 | 极高 | 低 | 更低（消费级 GPU） |
| 典型用途 | 领域大改、重头训练 | 风格/任务适配 | 笔记本私有化 |

- **类型**：学术 / 工程模式
- **背景**：全参微调 175B 模型不可承受
- **人物/机构**：Hu 等，Microsoft
- **论文/来源**：LoRA: Low-Rank Adaptation of Large Language Models (2021)

  **与 Transformer 的关系 · 为何好用**：

  1. **注入点**：在 Transformer 的 **Attention / MLP** 线性层旁并联 **低秩矩阵** \(W + BA\)，**基座权重冻结**（图中 solid = no gradient flow）  
  2. **只训适配器**：梯度只更新 LoRA 层（~0.1% 参数）——VRAM 与 checkpoint 从「整模型副本」变成「小 adapter 文件」  
  3. **多任务切换**：同一基座 **热插拔** 不同 LoRA（部门助手、风格、SD 角色）——Full FT 每任务一份全量权重  
  4. **↔ 三条路对照**（配图）：**Full FT** 改全部权重 · **LoRA** 改行为/适配 · **RAG** 不改权重、推理时加外部知识  

> **📷 参考图** · [Full Fine Tuning vs LoRA vs RAG](https://substackcdn.com/image/fetch/$s_!igxz!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1b402882-3dc1-4d5b-ba11-7f4f6d40d888_914x1116.gif) · DailyDoseofDS / Substack

![Full FT vs LoRA vs RAG — gradient flow vs frozen base](./ppt/reference-assets/curated/static/ref/lora-full-ft-vs-lora-vs-rag.gif)

#### ★ 2021-01 · DALL·E（文生图 · OpenAI）

> **一句话**：**DALL·E** 用 **Transformer + 离散 VAE（dVAE）** 把文本变成图像 token 序列——与 Stable Diffusion 的「潜空间扩散」是**不同技术路线**。

- **趣闻 · 命名**：**DALL·E** = 超现实主义画家 **Salvador Dalí（达利）** + Pixar 电影 **WALL·E（瓦力）** —— OpenAI 暗示「超现实 + 机器造物」。
- **↑ 依赖**：GPT 系 Transformer · VAE 思想
- **↔ 并列**：**Stable Diffusion**（2022，LDM + CLIP，见下）— 开源、潜扩散，路线不同
- **类型**：产品 / 学术
- **背景**：文本与图像联合生成
- **解决的问题**：自然语言控制视觉创作
- **人物/机构**：Ramesh 等，OpenAI
- **论文/来源**：Zero-Shot Text-to-Image Generation (2021)

  - **关联支线**：见 **附录 A · 图像生成链（VAE→Diffusion→LDM）**

---

# Part 3 · ChatGPT 时代与应用栈（2022—2023）

## 2022 · 对齐产品化与消费破圈

#### ◆ 2022-01 · Chain-of-Thought / CoT（思维链 · 提示技巧）

> **一句话**：**CoT** 让模型**先写出中间推理步骤再答**——用「显式思考过程」提升算术、逻辑题正确率；2024 后部分模型把 CoT **内化**为 Thinking 链。

- **缩写/全拼**：**CoT** — Chain-of-Thought（思维链）
- **↑ 依赖**：大参数 LLM · In-context Learning
- **→ 引出**：**ToT** · **Zero-shot CoT** · o1/R1（内化推理）
- **类型**：学术 / 工程模式
- **背景**：大模型在算术、推理题上直接答易错
- **解决的问题**：**显式中间步骤**提升推理
- **人物/机构**：Wei 等，Google
- **论文/来源**：Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (2022)

  - **子概念 · Zero-shot CoT**：加一句 **「Let's think step by step」** 即可触发逐步推理（Kojima 等，2022）——**无需** few-shot 示范  
  - **子概念 · Few-shot CoT**：在 prompt 里给带推理过程的范例，模型模仿「先想再答」  
  - **演进 · CoT → MAS → ReAgent**：单链思维 → 多 Agent 分工 → 带 **Backtracking** 的回溯搜索；2024+ **Thinking 模型**将 CoT **内化**（见 Part 4）

  **Workshop 演示 · 苹果题（Zero-shot CoT）**：

  ```text
  Prompt（直接问）：
  I went to the market and bought 10 apples. I gave 2 apples to the neighbor
  and 2 to the repairman. I then bought 5 more apples and ate 1.
  How many apples did I remain with?
  → Output: 11 apples  ❌（跳步心算，常见错误）

  Prompt + Zero-shot CoT：
  …同上问题…
  Let's think step by step.
  → Output:
  First, you started with 10 apples.
  You gave away 2 to the neighbor and 2 to the repairman, so you had 6 left.
  Then you bought 5 more, so now you had 11.
  Finally, you ate 1, so you remain with 10 apples.  ✅
  ```

> **📷 参考图** · [Prompting Guide](https://www.promptingguide.ai/) · CoT / MAS / ReAgent 演进

| | |
|:---:|:---:|
| ![Few-shot vs Zero-shot CoT 四格对比](./ppt/reference-assets/curated/static/ref/cot-zero-shot-promptingguide.png) | ![CoT vs Multiagent vs ReAgent（Backtracking）](./ppt/reference-assets/curated/static/ref/cot-mas-reagent-comparison.png) |
| Zero-shot CoT · 加「think step by step」即生效（对应苹果题） | 演进 · 单链 CoT → 多 Agent → 回溯 ReAgent |

> **📄 备料** · `dive-into-llms/understanding-CoT.png` · `static/ref/cot-zero-shot.svg`

#### ★ 2022 · RLHF / 对齐流水线（Alignment · 产品关键路径）

> **一句话**：**RLHF** 在「会续写的大模型」之上，用**人类偏好**再训练一轮，让模型**听指令、更有用、更无害**——ChatGPT 体验的核心，**不是** RAG，**不是** 教模型新知识。

- **缩写/全拼**：**RLHF** — Reinforcement Learning from Human Feedback（基于人类反馈的强化学习）；**SFT** — Supervised Fine-Tuning（监督微调）
- **↑ 依赖**：预训练 LLM（如 GPT-3）· 人工标注的「指令-理想回答」数据
- **→ 引出**：ChatGPT · InstructGPT · **DPO**（简化版对齐）· **Constitutional AI** · **RAI** 治理
- **类型**：学术 / 工程模式
- **背景**：基座模型**不会听指令**（你问它写邮件，它可能续写新闻）；且可能输出**有害、偏见、胡编**内容
- **解决的问题**：**对齐 Alignment** — 让行为符合产品政策与人类偏好
- **人物/机构**：Ouyang 等（InstructGPT），OpenAI；Christiano 等（RLHF 奠基）
- **论文/来源**：Training language models to follow instructions with human feedback (2022)

  **典型三步（读懂 RLHF 只需记这个）**：

  1. **SFT**：用「指令 → 示范回答」做监督微调 —— 先学会**对话格式**与基本服从  
  2. **Reward Model（奖励模型）**：人类对多个回答**排序/打分**，训练一个「什么是好回答」的打分器  
  3. **RL（常用 PPO）**：**Trained LLM** 生成回答 → **Reward Model** 打分 + **KL 散度**约束（相对 **Frozen LLM** 参考模型，防止跑偏/刷分）→ **PPO** 更新权重 —— 类似「训狗做对了给零食，但不能忘本」

  - **时代背景 · 为何产业重视「无害/公平」**：2015 前后，Google Photos 等系统曾出现**错误图像标签**（如将黑人用户误标为 **Gorilla/猩猩** 等），引发对**训练数据偏见与分类伤害**的广泛讨论。RLHF **不能单独解决**数据与结构偏见，但产品层必须减少**明显有害输出**——这也是 **RAI、红队、Constitutional AI** 仍必要的原因。  
  - **子概念 · DPO / ORPO**：不用单独 Reward Model + PPO，**直接用偏好对**优化 —— 2023 后常见  
  - **子概念 · Constitutional AI**：Anthropic 对齐主线 — **宪法原则 + RLAIF**；可接在 helpful RLHF 模型之后；详见 **2022-12 Constitutional AI** 与 **附录 G.7**  
  - **📖 展开**：见 **附录 G · RLHF 读懂指南**

> **📷 参考图** · RLHF 三步流水线 + PPO/KL 闭环

| | |
|:---:|:---:|
| ![RLHF 三步流水线：SFT → Reward Model → PPO](./ppt/reference-assets/curated/static/ref/rlhf-three-step-pipeline.jpg) | ![RLHF PPO 闭环：Trained LLM · Frozen LLM · KL · Reward Model](./ppt/reference-assets/curated/static/ref/rlhf-ppo-kl-loop.png) |
| 概览 · SFT → RM → PPO（[AWS ML Blog](https://aws.amazon.com/blogs/machine-learning/)） | 细节 · 人类反馈训 RM + KL 约束 + PPO 更新 Trained LLM |

> **📄 备料** · `dive-into-llms/RLHF.pdf`

#### ◆ 2022-11-30 · ChatGPT（消费级 LLM 破圈）

> **一句话**：**ChatGPT** 是 **产品时刻**——把已对齐的 GPT-3.5 放进**免费网页对话**，LLM 第一次**零门槛**走进大众；Workshop **现代段起点**。**对齐怎么做**见 **RLHF** 页，本页讲 **产品壳 + 传播 + 产业冲击**。

- **缩写/全拼**：ChatGPT — OpenAI 消费级对话产品（2022-11-30 发布）
- **↑ 依赖**：GPT-3.5 / InstructGPT（能力底座）· **RLHF 对齐栈**（见 **2022 · RLHF** 条目，不在此重复）
- **→ 引出**：GPT-4 · 企业 Copilot 潮 · 国内大模型浪潮 · Shadow IT / 必选评估
- **类型**：产品 · **里程碑**
- **背景**：2022 前，好用的大模型主要在 **API / 开发者文档** 里——普通员工、消费者**摸不到**
- **解决的问题**：**人人可用的自然语言入口**——不是再讲 SFT/RLHF，而是 **Chat UI + 免费试用 + 传播**
- **人物/机构**：OpenAI
- **论文/来源**：产品发布（2022-11-30）；能力基础见 InstructGPT (2022)

  - **子概念 · Chat UI**：从 B2B API 到**网页对话框**——产品壳决定触达  
  - **子概念 · 消费破圈**：极速用户增长、社交媒体传播、「AI 终于能用了」的大众认知  
  - **子概念 · 产业冲击**：Shadow IT、竞品抢跑、企业「不评估就落后」  
  - **↔ 分工 · vs RLHF 页**：RLHF = **怎么对齐**；ChatGPT = **对齐之后怎么产品化、怎么破圈**

> **📷 参考图** · ChatGPT 网页产品界面 · `llm-universe`

![ChatGPT 消费级对话产品界面](./ppt/reference-assets/curated/llm-universe/C1-1-ChatGPT.png)

#### ★ 2022-09 · Whisper（语音识别 · ASR）

- **类型**：学术 / 产品
- **背景**：多语、鲁棒语音转写需求
- **解决的问题**：**语音→文本**基础设施（会议、字幕、客服）
- **人物/机构**：Radford 等，OpenAI
- **论文/来源**：Robust Speech Recognition via Large-Scale Weak Supervision (2022)

  - **开放**：开源权重 + API 并行

#### ★ 2022-08 · Stable Diffusion（Latent Diffusion · 开源文生图）

> **一句话**：**Stable Diffusion** 在 **CLIP 文本编码 + VAE 潜空间** 里做**扩散去噪**生成图像——可本地部署，引爆开源文生图生态。

- **缩写/全拼**：**LDM** — Latent Diffusion Model（潜扩散模型）；**VAE** — Variational Autoencoder（变分自编码器）；**DDPM** — Denoising Diffusion Probabilistic Models（去噪扩散概率模型）
- **↑ 依赖**：**VAE**（图像压到潜空间）· **Diffusion/DDPM**（逐步去噪）· **CLIP**（文本条件）— 见 **附录 A 生成链**
- **↔ 并列**：**DALL·E**（Transformer + dVAE，闭源路线）
- **→ 引出**：SDXL · SD3 · **FLUX** · LoRA 风格模型 · ControlNet
- **类型**：产品 / 学术
- **背景**：Diffusion 在像素空间算力贵；**Latent Diffusion** 在压缩后的潜空间扩散
- **解决的问题**：**可本地、可微调**的高质量文生图
- **人物/机构**：Rombach 等，CompVis / Stability AI
- **论文/来源**：High-Resolution Image Synthesis with Latent Diffusion Models (2022)

  - **子概念 · 生成链（简）**：**VAE** 学潜表示 → **DDPM** 学去噪 → **LDM** 在潜空间做扩散 → **+ CLIP** 接 Prompt

> **📷 参考图** · `hands-on-llm` · Diffusion / Stable Diffusion

| | |
|:---:|:---:|
| ![Diffusion 原理](./ppt/reference-assets/curated/hands-on-llm/diffusion.png) | ![Stable Diffusion](./ppt/reference-assets/curated/hands-on-llm/bonus_sd.png) |

#### 2022-10 · ReAct（Reason + Act）

> **一句话**：**ReAct** 让 LLM **交替「想」与「做」**——**Thought → Action → Observation** 循环，根据工具/环境反馈再规划；是 **Agent 应用栈**（Function Calling、MCP）的理论基础，区别于单次 Chat 或固定 RPA 脚本。

- **缩写/全拼**：**ReAct** — Reason + Act（推理与行动协同）
- **↑ 依赖**：大参数 LLM · In-context Learning · 可调用工具/API
- **→ 引出**：**Function Calling** · **MCP** · Agent 框架 · Multi-Agent · Harness
- **类型**：学术 / 工程模式
- **背景**：LLM 需**多步使用工具**完成目标；单次生成无法查实时数据、调业务 API
- **解决的问题**：**Thought → Action → Observation** 交替，根据环境反馈再决策
- **人物/机构**：Yao 等，Google / Princeton
- **论文/来源**：ReAct: Synergizing Reasoning and Acting in Language Models (2022)

  **ReAct 循环（讲者 30 秒版）**：

  1. **Thought** — 模型写出下一步计划（Reason）  
  2. **Action** — 选择并调用 **Tool**（查 schema、跑查询、执行本地代码…）  
  3. **Observation** — 读取工具返回，进入下一轮 Thought —— 直到可回答用户

  **工程落地 · Local Environment + MCP（见右图）**：

  - **Agent** = **LLM** + **Prompts** + **Tools**（工具清单）  
  - **Tools** 映射到外部能力：**Cypher MCP**（`Get Schema` · `Execute Read Query`）+ **Local Code**（`Get Movie Recs`）  
  - **Execute Write Query** 置灰 = **权限边界**——ReAct 能「做事」，不等于无限写库；生产必须显式约束 Action 面

  - **子概念 · Agent 循环**：与 **Function Calling** / **MCP** 结合成为 2023+ 应用栈核心  
  - **子概念 · MCP 工具面**：MCP Server 把数据库/API 暴露为 Agent 可调 Tools（→ Part 4 **MCP** 条目）  
  - **对比 · RPA**：固定脚本逐步执行 vs **语义泛化** + 动态选工具  
  - **对比 · CoT**：CoT 只在文本里「想」；ReAct **想完要 Act**，Observation 来自真实环境

> **📷 参考图** · Agent + MCP 工程示意 · TAO 循环

| | |
|:---:|:---:|
| ![ReAct Agent · LLM + Tools → Cypher MCP + Local Code](./ppt/reference-assets/curated/static/ref/react-agent-mcp-local-tools.png) | ![ReAct 循环 · Task → LLM → Tools → Environment → Response](./ppt/reference-assets/curated/static/ref/react-task-llm-tools-loop.gif) |
| Local Environment · Agent 调 MCP/本地代码（只读 vs 写权限） | Task → Reasoning → Action → Result → Response · Substack 示意 |

> **📄 备料** · Teams / Neo4j 类 Agent+MCP 演示（内部分享，勿外发会议链接）

#### 2022-12-15 · Constitutional AI（Anthropic 对齐路线）

> **一句话**：**Constitutional AI（CAI）** 用一小套**书面原则（constitution）**驱动模型**自我批评与改写**，并在 RL 阶段用 **AI 反馈（RLAIF）** 替代大量人类偏好标注——**Claude 全系列**的核心无害性对齐技术；**补充 / 替代 RLHF 里的人类标注环节**，而非否定预训练 + SFT 整条路径。

- **全称**：**Constitutional AI: Harmlessness from AI Feedback**
- **缩写/全拼**：**CAI** — Constitutional AI；**RLAIF** — Reinforcement Learning from **AI** Feedback（基于 AI 反馈的强化学习，CAI 论文 RL 阶段）
- **↑ 依赖**：预训练 LLM · 通常已有 **SFT / helpful RLHF 模型**（论文 Figure 1 起点即 *Helpful RLHF Model*）· **红队（Red Teaming）**  prompts
- **→ 引出**：**Claude** 系列 · **RLAIF** · 红队 · **RAI** 治理 · 与 **DPO / ORPO** 同属「偏好优化」家族的不同实现
- **类型**：学术 / 工程模式
- **背景**：纯 **RLHF** 要靠人类对海量回答**排序/打分**，成本高、难覆盖所有有害模式；产品又必须在**无害性**上可扩展
- **解决的问题**：**无害性 Harmlessness 的可扩展对齐**——不靠无限扩人类标注员，而用**成文原则**统一「什么算更好、更安全」
- **人物/机构**：Bai 等，**Anthropic**（Claude 研发公司）
- **论文/来源**：[Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) · arXiv:**2212.08073** · **2022-12-15** 正式发布

  **与 RLHF 的关系（讲者必记）**：

  | 维度 | **RLHF**（OpenAI / InstructGPT 路径） | **Constitutional AI**（Anthropic / Claude 路径） |
  |------|--------------------------------------|--------------------------------------------------|
  | **共同目标** | 对齐：更有用、更无害 | 同左 |
  | **典型起点** | 预训练 → SFT | 常从 **已有 helpful RLHF 模型** 再训无害性 |
  | **「什么是好回答」** | **人类**排序训练 Reward Model | **宪法条文** + 模型自评（critique） |
  | **偏好数据从哪来** | 人类标注员 pairwise 比较 | **AI Feedback**（RLAIF）——模型按原则给样本打分 |
  | **RL 阶段** | PPO + **人类**训练的 PM | PPO + **AI** 训练的 Preference Model |
  | **产业对应** | ChatGPT / GPT 系对齐栈 | **Claude** 全系列对齐栈 |
  | **一句话** | 人类教模型「偏好」 | 原则教模型「自我修正 + AI 互评偏好」 |

  **两阶段流水线（对应 Figure 1）**：

  1. **SL 阶段（监督）**：对红队 prompt 生成回答 → 按宪法 **Critique（批评）** → **Revision（改写）** → 得到 **SL-CAI** 模型（显著改善初始有害行为，减轻 RL 探索风险）  
  2. **RL 阶段（RLAIF）**：SL-CAI 生成样本对 → 按宪法的 **AI Feedback** 建 **Preference Model** → **RLAIF** 训练 → **Final RL-CAI** 模型

  - **子概念 · SL 阶段 · Critique–Revision**：原则引导的**自我批评与改写**循环  
  - **子概念 · RLAIF**：RL 阶段用 **AI 反馈**替代人类 pairwise 标注  
  - **对比 · RLHF**：CAI **不推翻** RLHF 范式，而是把其中**人类偏好采集**换成**宪法 + AI 互评**；OpenAI 重 RLHF，Anthropic 重 CAI——2022 后**并行**两条产业对齐主线  
  - **产品化**：**Claude** 1 / 2 / 3 / 4 等全系列的无害性对齐基础

> **📷 参考图** · 论文 Figure 1 · SL + RL（RLAIF）两阶段

![Constitutional AI 两阶段流水线（SL + RLAIF）](./ppt/reference-assets/curated/static/ref/constitutional-ai-pipeline.png)

---

## 2023 · GPT-4、开源浪潮与 Agent 元年

#### ◆ 2023-03 · GPT-4

- **类型**：产品 · **里程碑**
- **背景**：多模态输入（图像）、更强推理与工具使用
- **解决的问题**：企业严肃场景**可评估**的 frontier 能力
- **人物/机构**：OpenAI
- **论文/来源**：GPT-4 Technical Report (2023)

  - **子概念 · 多模态理解起步 · GPT-4V**（2023-09）
  - **子概念 · Structured Output / JSON mode**（后年成熟）：接 CRM/OA

#### ★ 2023-02 · Llama / 开源权重浪潮（Meta）

- **类型**：产品 / 运动
- **背景**：闭源 API 数据出境、成本、可控性顾虑
- **解决的问题**：**可下载权重** → 私有化、微调、学术复现
- **人物/机构**：Meta AI；Touvron 等
- **论文/来源**：LLaMA: Open and Efficient Foundation Language Models (2023)

  - **子概念 · 开源权重 Open Weights**：与 **闭源 API** 二分生态
  - **后续**：Llama 2 (2023-07)、Llama 3/3.1 (2024)、Llama 4 (2025)
  - **中国**：Qwen、GLM、DeepSeek、Yi、Baichuan 等并行繁荣

> **📷 参考图** · `so-large-lm` · Llama 3 架构；`llm-universe` · 开源 LLM 生态总览

| | |
|:---:|:---:|
| ![Llama 3 架构](./ppt/reference-assets/curated/so-large-lm/llama-3-arch.png) | ![开源 LLM 生态](./ppt/reference-assets/curated/llm-universe/C1-1-Summary_of_Open_Source_LLM.png) |

#### ★ 2023 · Prompt Engineering / Prompt（提示工程）

> **一句话**：**Prompt Engineering** 是在**不改权重**的前提下，用**清晰、有上下文、有格式约束**的输入，把 ICL 行为「驯」成可复现输出——不是一句魔法咒语，而是**可迭代的任务表达协议**。

- **缩写/全拼**：Prompt Engineering — 提示工程（与 **Prompt** 同条；**Context Engineering** 为其 2024+ 升级版，见 Part 4）
- **↑ 依赖**：In-context Learning · ChatGPT 时代产品化 · Token / Context Window
- **→ 引出**：**CoT** · **Few-shot** · **RAG** · **Context Engineering** · 评测与 Harness
- **类型**：工程模式
- **背景**：In-context Learning 行为**高度依赖输入格式**——同一模型，换排版/示例，结果可完全不同
- **解决的问题**：**稳定输出**——角色约束、任务说明、示例、输出协议（JSON/Markdown）
- **人物/机构**：产业实践；OpenAI / Anthropic 文档；Liu 等综述
- **论文/来源**：Pre-train, Prompt, and Predict (Liu et al., 2023) 等

  **关键原则（对应 EDUCBA 图）**：

  1. **Be clear and specific** — 明确任务，避免「分析数据并预测未来」式空泛  
  2. **Give context** — 背景、受众、数据范围  
  3. **Set format and style** — 输出结构、长度、语气  
  4. **Show examples** — Few-shot 示范  
  5. **Iterate and refine** — Prompt → 输出 → 改 Prompt（非一次写完）

  - **子概念 · System / User / Assistant 消息**  
  - **子概念 · Role / Task / Context / Constraints / Examples / Output**（六要素）  
  - **子概念 · Temperature / top-p**：采样控制  
  - **↔ 分工 · vs CoT 页**：CoT = **推理技巧**；Prompt Engineering = **任务表达与协议**（更广）  
  - **演进 · Context Engineering**（2024 命名）：见 Part 4

> **📷 参考图** · [EDUCBA · What is Prompt Engineering](https://www.educba.com/)

| | |
|:---:|:---:|
| ![What is Prompt Engineering · craft → refine → accurate responses](./ppt/reference-assets/curated/static/ref/prompt-engineering-educba.jpg) | ![Prompt Engineering 指南 · Effective vs Pitfalls vs Tips](./ppt/reference-assets/curated/static/ref/prompt-engineering-guide-infographic.png) |
| 流程 · Crafting prompts → 准确输出 · 四原则 | 对比 · 好 Prompt vs 常见坑 · 迭代增强 |

> **📄 备料** · `dive-into-llms/dive-into-prompting.pdf`（Prompt 专题讲义）

#### ★ 2023 · 幻觉 Hallucination（能力边界共识）

- **类型**：工程模式 / 风险
- **背景**：LLM **自信地生成错误**事实
- **解决的问题**：界定「能写」≠「可信」——推动 **RAG、Citation、Harness**
- **人物/机构**：产业实践；Ji 等综述
- **论文/来源**：Survey of Hallucination in Natural Language Generation (2022)

  - **子概念 · 知识截止 Knowledge Cutoff**
  - **子概念 · Grounding / Citation**：强制据检索作答

#### ★ 2023-06 · Function Calling / Tool Use（OpenAI API）

- **类型**：协议 / 工程模式 · **里程碑**
- **背景**：模型需**结构化**调用外部 API
- **解决的问题**：「说」→「调系统」——查 CRM、建工单
- **人物/机构**：OpenAI
- **论文/来源**：OpenAI API 文档；JSON Schema 工具描述

  - **子概念 · Tool Calling / Function Calling**：与 **RAG** 并列（文档 vs API）
  - **子概念 · JSON Schema 工具描述**
  - **后续**：Anthropic **Tool Use**、Google **Function Calling**

> **📷 参考图** · `so-large-lm` · Tool / Function Calling 调用链

![Function Calling / Tool Use](./ppt/reference-assets/curated/so-large-lm/tool.png)

#### ★ 2023-07 · Code Interpreter / Agent Sandbox（代码沙箱 · 先驱）

> **一句话**：**Sandbox（沙箱）** 给 Agent 一块**隔离的执行环境**（跑 Python、读写临时文件）——模型「想」之外，还要**安全地「做」**。

- **缩写/全拼**：**Sandbox** — 沙箱（隔离执行环境）
- **↑ 依赖**：Function Calling / 工具执行
- **→ 引出**：E2B · Docker 沙箱 · Modal/Daytona · Claude Code 隔离环境 · **Harness 安全层**
- **类型**：基础设施 / 工程模式
- **背景**：OpenAI **Code Interpreter**（ChatGPT）首次大规模让模型**执行代码**
- **解决的问题**：LLM 输出代码后在哪跑？如何**不污染宿主机、不越权**？
- **人物/机构**：OpenAI（2023）；后 **E2B**、**Docker**、云沙箱厂商
- **论文/来源**：产品发布；沙箱为工程实践

  - **子概念 · 容器隔离 · 超时/资源限额 · 网络 egress 控制**
  - **与 Harness 关系**：Sandbox = **执行隔离**；Harness = **权限、审批、审计、评测** 外壳（Part 4）
  - **📖 Agent 全表**：见 **附录 H**

#### ★ 2023 · RAG 产业化（VectorDB + Embedding + Hybrid）

- **类型**：工程模式
- **背景**：2020 论文 + 2023 企业 PoC 爆发
- **解决的问题**：企业 **价目/制度/手册** 问答
- **人物/机构**：Pinecone、LangChain、LlamaIndex 等生态

  - **子概念 · Embedding 模型**：OpenAI text-embedding-ada → **text-embedding-3** (2024)；开源 **bge** (BAAI, 2023)、E5、GTE
  - **子概念 · Chunking / overlap**：文档切片策略
  - **子概念 · VectorDB**：FAISS、**Milvus**、**Qdrant**、**Weaviate**、**Pinecone**、**Chroma**、**pgvector**
  - **子概念 · BM25 + Hybrid Search**
  - **子概念 · Rerank / Cross-encoder**：**bge-reranker**、Cohere Rerank
  - **子概念 · Query Rewriting / HyDE / Multi-query**
  - **子概念 · 权限过滤 / 索引刷新**
  - **子概念 · RAGAS 评测 / 黄金集 / LLM-as-judge**
  - **子概念 · Text-to-SQL**：结构化数据问答，与文档 RAG 并列
  - **框架 · LangChain (2022-10 发布)**：编排链；**LlamaIndex (2022)**：数据索引与 RAG

> **📷 参考图** · `llm-universe` · RAG 管线（上：C5-3 详图；下：C6 案例架构）

![RAG 管线详图](./ppt/reference-assets/curated/llm-universe/C5-3-rag.png)

![知识库 RAG 案例架构](./ppt/reference-assets/curated/llm-universe/C6-1-rag.png)

> **📷 评测** · `llm-universe`

| | |
|:---:|:---:|
| ![RAG 评测 C5-1](./ppt/reference-assets/curated/llm-universe/C5-1-eval.png) | ![LLM 评测 C1-4](./ppt/reference-assets/curated/llm-universe/C1-4-LLM_eval.png) |

#### ★ 2023 · Agent 热潮（自主 Agent 实验）

- **类型**：现象 / 工程模式
- **背景**：Function Calling + 循环推理
- **解决的问题**：**多步目标**自动化
- **人物/机构**：开源社区

  - **子概念 · AutoGPT (2023-03)**：早期自主 Agent 符号——**历史语境**
  - **子概念 · BabyAGI / AgentGPT / SuperAGI**：Demo 级实验
  - **子概念 · Agent 定义**：目标 + 状态 + 工具循环（区别于单次 Chat）
  - **子概念 · Plan-and-Execute**：规划器 + 执行器
  - **子概念 · Reflexion**：自我批判重试（Shinn et al., 2023）

> **📷 参考图** · `hands-on-llm` · Agent 模式 bonus 图

![Agent 模式概览](./ppt/reference-assets/curated/hands-on-llm/bonus_agents.png)

#### 2023 · DPO（直接偏好优化）

- **类型**：学术 / 工程模式
- **背景**：RLHF 训练复杂
- **解决的问题**：简化对齐——直接优化偏好对
- **人物/机构**：Rafailov 等
- **论文/来源**：Direct Preference Optimization: Your Language Model is Secretly a Reward Model (2023)

  - **子概念 · ORPO** 等变体
  - **关联 · RLHF / SFT** 对齐工具箱

#### 2023-09 · Mistral 7B / Mixtral MoE（欧洲开源）

- **类型**：产品
- **背景**：高效开源权重挑战 Llama
- **解决的问题**：**MoE 开源**可部署选项
- **人物/机构**：Mistral AI，法国
- **论文/来源**：Mistral 7B (2023)；Mixtral of Experts (2023)

#### 2023 · 中国大模型元年（并列）

- **类型**：产品集群
- **背景**：ChatGPT 后国内产业响应
- **解决的问题**：中文、合规、本地化 API 与权重

  - **通义 Qwen**（阿里巴巴，2023 起）
  - **文心 Ernie**（百度）
  - **ChatGLM / GLM**（智谱 AI）
  - **Kimi 长上下文**（月之暗面，2023-10）
  - **百川 Baichuan**
  - **DeepSeek**（深度求索，2023 末起）

- **Timeline Deck**：`id: 中国大模型元年` · 附图 ✅ · SuperCLUE 全景 + 2024 排行榜（[ChinAI #264](https://chinai.substack.com/p/chinai-264-superclue-april-2024-report)）

![China LLM panorama · closed · open · vertical (SuperCLUE via ChinAI)](./ppt/reference-assets/curated/static/ref/china-llm-superclue-panorama.png)

![SuperCLUE Apr 2024 · GPT-4-Turbo vs Chinese first tier](./ppt/reference-assets/curated/static/ref/china-llm-superclue-leaderboard-apr2024.png)

#### 2023 · Claude 2 / Claude 3 路线（Anthropic）

- **类型**：产品
- **背景**：对齐与安全差异化
- **解决的问题**：长文、企业助手、工具使用
- **人物/机构**：Anthropic，美国
- **论文/来源**：Claude 2 (2023)；Claude 3 Model Card (2024)

#### 2023-12 · Gemini（Google 全栈 AI）

> **一句话**：**Gemini** 是 Google 的**旗舰多模态模型家族**——不只一个 Chat 窗口，而是嵌入 **Search、Workspace、Cloud** 全产品线的「生态型 AI」；与 OpenAI **API 单点**、Meta **开源权重** 形成第三条路线。

- **缩写/全拼**：Gemini — Google DeepMind 多模态基础模型系列（1.0 → 1.5 → 2.x）
- **↑ 依赖**：Transformer · 多模态训练 · Google 搜索/Workspace/Cloud 分发面
- **→ 引出**：Gemini 1.5 **长上下文** · **Gemini Code Assist** · **Antigravity** · Workspace Copilot 类体验
- **类型**：产品 · 模型家族
- **背景**：ChatGPT 后 Google 整合 **DeepMind + Brain**，需要旗舰模型匹配竞争并**喂给现有产品**
- **解决的问题**：**搜索 + Workspace + 云** 统一 AI 层——长上下文、原生多模态
- **人物/机构**：Google DeepMind
- **论文/来源**：Gemini: A Family of Highly Capable Multimodal Models (2023-12)

  - **子概念 · Workspace**：Gmail、Docs、Sheets、Meet、Chat、Slides、Vids…  
  - **子概念 · Google Cloud**：BigQuery、Vertex AI、Cloud 控制台  
  - **子概念 · 长上下文 / 多模态**：1.5 起百万 token 级、视频/文档理解（→ Part 4 续）  
  - **↔ 对比 · GPT-4**：OpenAI **闭源 API 标杆** vs Google **自有生态嵌入**

> **📷 参考图** · Gemini 嵌入 Google 产品线示意

![Gemini 与 Google Workspace / Cloud 生态](./ppt/reference-assets/curated/static/ref/gemini-google-ecosystem.png)

#### 2023-03 · Microsoft Copilot / M365 Copilot

> **一句话**：**M365 Copilot** 把 **GPT-4 类能力**嵌进 **Word、Excel、PowerPoint、Outlook、Teams**——「**Your Copilot for work**」：在员工**已有的 Office 界面**里写稿、分析表格、做幻灯片、总结会议，而不是另开一个 Chat 网站。

- **缩写/全拼**：**M365 Copilot** / **Microsoft Copilot** — Microsoft 365 办公套件内嵌 AI 助手（2023-03 发布）
- **↑ 依赖**：**OpenAI GPT-4**（模型合作）· Microsoft 365 / **Microsoft Graph**（企业数据与身份边界）
- **→ 引出**：企业 Copilot 潮 · **GitHub Copilot**（开发者线）· Copilot Studio · 与 **Gemini Workspace** 对位
- **类型**：产品 · **里程碑**
- **背景**：ChatGPT 破圈后，**全球最大办公桌面**需要 AI——且企业要求落在**现有合规与身份**体系内
- **解决的问题**：**文档、邮件、表格、会议**内的 inline Copilot——知识工作者不必离开 Office
- **人物/机构**：Microsoft + OpenAI
- **论文/来源**：Microsoft 365 Blog · M365 Copilot 发布（2023-03）

  - **子概念 · Word / PowerPoint**：从大纲/邮件/文档**生成演示稿**、改写文案  
  - **子概念 · Excel**：自然语言**问数据、出图表**（「本月销售趋势？」）  
  - **子概念 · Teams / Outlook**：会议摘要、邮件线程、待办跟进  
  - **↔ 对比 · Gemini 页**：Google **Workspace 嵌入** vs Microsoft **M365 + Graph + OpenAI**——两条「生态型 Copilot」路线

> **📷 参考图** · [Microsoft 365 Blog](https://www.microsoft.com/en-us/microsoft-365/blog/) · M365 Copilot 官方 Hero

![M365 Copilot — Your Copilot for work · Office apps](./ppt/reference-assets/curated/static/ref/microsoft-copilot-m365-hero.jpg)

#### 2023 · Perplexity（搜索 + RAG 产品）

- **类型**：产品
- **背景**：「带引用的 AI 搜索」
- **解决的问题**：替代传统搜索 + 摘要
- **人物/机构**：Perplexity AI

#### 2023 · Tree of Thoughts / ToT

> **一句话**：**ToT** 在 CoT「单链推理」之外，**并行探索多条思考分支**、评价、剪枝再选最优——适合需要试错的 puzzle；**生产落地少**，多数场景 CoT / 推理模型已够用。

- **缩写/全拼**：**ToT** — Tree of Thoughts（思维树）
- **↑ 依赖**：Chain-of-Thought（CoT）
- **→ 引出**：Thinking 模型（o1/R1 内化多步）· CoT-SC · 搜索式推理研究
- **类型**：学术 · **备料（A）** — 理解 CoT 演进，非默认工程栈
- **背景**：CoT 单链在需回溯的问题上不够
- **人物/机构**：Yao 等
- **论文/来源**：Tree of Thoughts: Deliberate Problem Solving with Large Language Models (2023)

  **机制（配图）**：

  1. **对比阶梯**：IO → CoT（单链）→ CoT-SC（多链投票）→ **ToT**（树搜索 + 剪枝）  
  2. **Creative writing 例**：Input → 多 **Plans** → **Votes** 选 Plan 2 → 再展开 Passage  

  **局限 · 为何应用不广**：

  | 问题 | 说明 |
  |------|------|
  | **成本/延迟** | 每分支 = 生成 + 评价 + 可能回溯 · token 与 API 调用成倍 |
  | **工程复杂** | 需 controller（BFS/DFS）、prompt 模板、剪枝启发式 — 难进标准产品 |
  | **自评不可靠** | 模型给 Plan 投票可能「自嗨」——评价 prompt 与任务同样脆弱 |
  | **适用面窄** | 论文 puzzle / 创意写作约束题 · 多数企业 QA/流程 **CoT 或 RAG 即可** |
  | **被部分取代** | **o1/R1** 把搜索式推理内化到权重 · Agent 产线多用 **ReAct + Harness** 而非显式 ToT |

> **📷 参考图** · [Learn Prompting · ToT cover](https://learnprompting.org/docs/assets/advanced/advanced_covers/tot_cover.svg) · [Creative writing Plans/Votes](https://learnprompting.org/docs/assets/advanced/tot_creative_writing.webp)

| | |
|:---:|:---:|
| ![IO → CoT → CoT-SC → ToT 对比](./ppt/reference-assets/curated/static/ref/tot-io-cot-sc-tot-comparison.svg) | ![Creative writing · Plans + Votes](./ppt/reference-assets/curated/static/ref/tot-creative-writing-plans-votes.webp) |
| 四格对比 · 单链 → 多链投票 → 树搜索 | 实例 · 多 Plan · 投票选优 · 再生成正文 |

---

# Part 4 · 多模态统一、推理模型与 Agent 协议（2024—2026）

## 2024 · 原生多模态、推理模型、MCP

#### ◆ 2024-05 · GPT-4o（omni · 原生多模态 + 实时语音）

- **类型**：产品 · **里程碑**
- **背景**：文本/视觉/音频**统一模型**
- **解决的问题**：低延迟 **语音对话**、看图问答
- **人物/机构**：OpenAI
- **论文/来源**：产品技术博客 GPT-4o

  - **子概念 · Multimodal 多模态理解**：图文音统一接口
  - **子概念 · Realtime API (2024-10)**：端到端语音

#### ★ 2024-09 · OpenAI o1（推理模型 / Test-time Compute）

- **类型**：产品 / 学术方向 · **里程碑**
- **背景**：CoT 外挂 → **训练内化长推理**
- **解决的问题**：复杂数学、代码、多步规划——**更慢、更贵、更强**
- **人物/机构**：OpenAI
- **论文/来源**：OpenAI o1 System Card (2024)；Learning to Reason with LLMs (OpenAI, 2024)

  - **子概念 · Test-time Compute 测试时计算**
  - **子概念 · Thinking 模型**：与 **ReAct 外挂循环** 可组合
  - **后续 · o3 / o4-mini (2025)**

> **📷 参考图** · `hands-on-llm` · 推理模型 / Test-time Compute

| | |
|:---:|:---:|
| ![推理模型 reasoning](./ppt/reference-assets/curated/hands-on-llm/reasoning.png) | ![推理链 bonus_reasoning1](./ppt/reference-assets/curated/hands-on-llm/bonus_reasoning1.png) |

#### ★ 2024-11 · MCP（Model Context Protocol）

> **一句话**：**MCP** 规定 Agent/应用如何**标准接入**工具与数据源（Tools/Resources）——减少「每个工具一套适配器」；常被比作 AI 应用的 **「USB-C」**。

- **缩写/全拼**：**MCP** — Model Context Protocol（模型上下文协议）
- **↑ 依赖**：Function Calling · Agent 循环
- **→ 引出**：Skills · **A2A** · OpenClaw/Hermes Gateway 集成
- **↔ 对比 · A2A**：MCP = **Agent↔工具/数据**；A2A = **Agent↔Agent** 委托
- **类型**：协议 · **里程碑**
- **背景**：模型能力在涨，但被**数据孤岛**困住——每接一个 CRM/网盘/DB 就要**单独写连接器**，N 数据源 × M 应用不可扩展
- **解决的问题**：用**一套开放协议**替代碎片化定制集成；Host 换模型/换厂商时**少改适配层**
- **人物/机构**：Anthropic（**David Soria Parra**、**Justin Spahr-Summers** 发起）；2024-11 开源；后捐赠 **Agentic AI Foundation**
- **论文/来源**：Model Context Protocol 规范 (2024) · [Anthropic 发布文](https://www.anthropic.com/news/model-context-protocol) · [官方架构](https://modelcontextprotocol.io/docs/learn/architecture) · [Shaw Talebi · MCP Explained](https://medium.com/data-science-collective/model-context-protocol-mcp-explained-ef5c33c5fe05)（Medium 架构配图）

  **发布文 / 官方文档 · 关键点（Workshop 可讲）**：

  1. **动机**：再强的模型也**够不着**企业数据——信息在 silo、遗留系统、各 SaaS 里；「每个数据源一套实现」无法 scale  
  2. **定位**：**双向、安全**连接「AI 应用 ↔ 外部系统」的**开放标准**；开发者要么做 **MCP Server**（暴露数据/工具），要么做 **MCP Client**（接 Server 的应用）  
  3. **2024-11 首批交付**：规范 + SDK · **Claude Desktop 本地 MCP Server** · 开源 **MCP Server 仓库**（预置 GDrive、Slack、GitHub、Git、Postgres、Puppeteer 等）  
  4. **生态**：Block、Apollo；Zed、Replit、Codeium、Sourcegraph 等 IDE/Agent 工具接入  
  5. **架构角色**（勿混）：**Host** = 用户用的 AI 应用（Claude Desktop / VS Code / Cursor）；**Client** = Host 内、与**某一 Server 1:1** 的连接器；**Server** = 暴露能力的独立进程  
  6. **拓扑**：**Host → 各 Client**（星形）；**Client ↔ Server** 专用会话；**Client 之间无直连**；Server **不能**窥视全对话或其它 Server（Host 做隔离与聚合）  
  7. **两层协议**：**Data layer** — JSON-RPC、生命周期、能力协商；**Transport** — 本地 **stdio** 或远端 **Streamable HTTP**（+ OAuth 等）  
  8. **Server 三要素**（最常被问）：

  | 要素 | 谁主导 | 干什么 | 例子 |
  |------|--------|--------|------|
  | **Tools** | **Model** | 模型**主动调用**的函数（可写库、调 API） | 搜航班、发消息 |
  | **Resources** | **Application** | **只读**上下文（文件、schema、日历） | 读手册、查日程 |
  | **Prompts** | **User** | **用户显式触发**的工作流模板 | 「规划假期」 |

  9. **与 Function Calling 关系**：Function Calling 是**模型侧**「输出结构化 tool call」；MCP 是**应用栈**「怎么连上外部世界」——常组合：Host 把 MCP Tools 暴露给 LLM 当 function  
  10. **企业句**：一个 MCP Server 封装「CRM 只读 + OA 提交」；换 frontier 模型时**协议不变**

  **Shaw Talebi · Medium 科普文 · 补充要点**（与上表互补，偏「怎么讲给听众」）：

  1. **Client-Server 类比**：MCP Client 代表 Host 向 Server **发请求**；Server 返回 Tools / Resources / Prompts——像咖啡店点单（Client → Server → 能力）  
  2. **会话三阶段**：**Connect**（初始化 + 能力协商）→ **Exchange**（JSON-RPC 请求/响应/通知）→ **Terminate**（客户端关闭 / 传输断开 / 错误）  
  3. **Client 职责**（内置在 Claude / Cursor 等 Host 里）：发现 Server 能力 · 接收数据 · **管理 LLM 工具执行**——多数听众**不用自己写 Client**  
  4. **Server 三要素（另一表述）**：**Tools** = 函数/API/图像处理 · **Resources** = 数据/文件系统/DB · **Prompts** = 模板  
  5. **传输**：本地 **stdio**（子进程 + 标准 IO）· 远端 **HTTP + SSE**（POST 上行 / SSE 下行）  
  6. **生态句**：一套 Server 可接 Claude Desktop、Cursor、n8n、Agents SDK 等多 Host——**社区预建 Server** 扩产品能力

  - **子概念 · MCP Server / Client / Host · Tools / Resources / Prompts**
  - **对比 · Skills**：Skills = **能力包**；MCP = **连线标准**
  - **架构 · 官方拓扑**：见 [MCP Architecture 规范图](https://modelcontextprotocol.io/specification/2024-11-05/architecture)

> **📷 主配图** · Host App 内含多个 MCP Client → MCP 协议 → 各 Server → Tools / Prompts / Resources（[Shaw Talebi · Medium](https://medium.com/data-science-collective/model-context-protocol-mcp-explained-ef5c33c5fe05) · 教育用途请署名）

![MCP 架构 - Host App 内 Client 连 Server 再映射三要素](./ppt/reference-assets/curated/protocols/mcp-medium-architecture.png)

> **📷 参考图** · Anthropic 发布文配图（「多形状 → 一条标准线 → 统一接口」隐喻 USB-C）

![MCP 发布文配图 - 统一协议隐喻](./ppt/reference-assets/curated/protocols/anthropic-mcp-intro-hero.png)

#### ★ 2025-04 · A2A（Agent2Agent Protocol）

> **一句话**：**A2A** 让**跨组织、跨技术栈**的 Agent **对等协作**、委托子任务——与 MCP（连工具/数据）互补，服务 **Multi-Agent** 与 Agent 网格。

- **缩写/全拼**：**A2A** — Agent-to-Agent Protocol（智能体间协议）
- **↑ 依赖**：Agent · MCP（常并存 · MCP 管「Agent↔工具」，A2A 管「Agent↔Agent」）
- **→ 引出**：Multi-Agent 生产编排 · 企业 Agent 网格 · Agent Card 发现机制
- **↔ 对比 · MCP**：MCP = **Agent↔工具/数据**（stdio/HTTP 连 Server）；A2A = **Agent↔Agent**（HTTP + Agent Card 跨边界委托）
- **类型**：协议 · **里程碑**
- **背景**：各公司/云/框架内的 Agent **彼此隔离**——API 安全、网络隔离、语言/栈不兼容，Multi-Agent 难跨边界
- **解决的问题**：**开放标准**下的发现、认证、消息与**有状态任务**协作；Remote Agent 当**黑盒**，Client 不必知其内部 memory/tools
- **人物/机构**：Google 等发起；**Agentic AI Foundation** 生态；ADK / LangGraph 等框架可并存
- **论文/来源**：A2A 规范 (2024-2025) · [Piyush Agnihotri · A2A Complete Overview](https://ai.plainenglish.io/a2a-protocol-complete-overview-95b792cc24d6)（Medium 架构配图）

  **Piyush Agnihotri · Medium 科普文 · 关键点（Workshop 可讲）**：

  1. **演进链**：**LLM**（被动、无状态）→ **Agent**（memory + goals + tools）→ **Multi-Agent**（组织内分工）→ **A2A**（**跨组织/跨栈**协作）  
  2. **为何需要**：多数 Agent 困在自家 infra；两个能互补的 Agent 因**无共同协议**无法协作——A2A 给每个 Agent 一张「护照」  
  3. **与 MCP / 框架分工**（勿混）：

  | 层 | 干什么 | 例子 |
  |----|--------|------|
  | **MCP** | Agent **用**工具/API/数据 | 查库、调函数、读文件 |
  | **ADK / Agent Framework** | **造** Agent 的构建块 | Vertex ADK、LangGraph |
  | **A2A** | 独立 Agent **彼此**对等协作 | 诊所 Triage Agent → 外部 Lab Agent |

  4. **诊所类比**（文内案例）：用户↔Triage（**A2A**）· 诊断 Agent 调 wearable/症状库（**MCP**）· 诊断 Agent → Lab/Pharmacy Agent（**A2A**）  
  5. **三类角色**：**User**（人或自动化发起方）· **A2A Client / Client Agent**（代表用户向远端发 `tasks/send`）· **A2A Server / Remote Agent**（暴露 HTTP 端点、**黑盒**处理）  
  6. **Agent Card**：公开 JSON 档案，常位于 `/.well-known/agent.json`（或 `agent-card`）——含 name、url、**skills**、capabilities（streaming/push）、认证要求  
  7. **Agent Skill**：可发现的能力单元（id、name、description、tags、examples、input/output modes）  
  8. **有状态交互**：**Task**（`submitted` → `working` → `input-required` → `completed`/`failed`）· **Message**（多轮 turns）· **Part**（Text / File / Data）· **Artifact**（任务交付物，可流式增量）  
  9. **请求生命周期四阶段**：**Discovery**（GET Agent Card）→ **Authentication**（OAuth/OpenID → JWT）→ **Basic Exchange**（`POST /sendMessage`）→ **Streaming**（`sendMessageStream` + SSE 进度/Artifact 事件）  
  10. **发现策略**：Well-known URI · 企业/市场 **Registry 目录** · 开发期 **Direct Config**（env/配置文件）  
  11. **异步**：长任务可用 **SSE 流式**（`TaskStatusUpdateEvent` / `TaskArtifactUpdateEvent`）或 **Webhook Push Notification**（客户端不能长连时）

  - **子概念 · Agent Card / Skill / Task / Artifact**
  - **↔ 对比 · 组织内 Multi-Agent**：共享 memory/上下文 vs A2A **跨边界、系统隔离**

> **📷 主配图** · 组织/技术边界两侧 Agent 栈经 **A2A** 互联，各自经 **MCP** 接企业 API（[Piyush Agnihotri · Medium](https://ai.plainenglish.io/a2a-protocol-complete-overview-95b792cc24d6) · 教育用途请署名）

![A2A 架构 - 跨边界 Agent 协作与 MCP 分工](./ppt/reference-assets/curated/protocols/a2a-plainenglish-overview.png)

#### ★ 2024-06 · Multi-Agent（多智能体编排）

> **一句话**：**Multi-Agent** 把复杂目标拆给**多个角色/Agent** 协作（查数、写稿、审核）——区别于单 Agent 的 ReAct 循环。

- **缩写/全拼**：**Multi-Agent System** — 多智能体系统
- **↑ 依赖**：单 Agent（ReAct）· Function Calling · 编排框架
- **→ 引出**：CrewAI · LangGraph · AutoGen · **A2A**
- **类型**：工程模式
- **背景**：单 Agent 长链路过长、难维护；「软件公司式」分工
- **人物/机构**：LangGraph、CrewAI、Microsoft AutoGen、MetaGPT 等
- **论文/来源**：框架文档与 Multi-Agent 综述

  - **子概念 · 角色分工 / Handoff / 群聊式协作**
  - **↔ 对比 · 单 Agent ReAct**：一个大脑多步 vs 多大脑分工

> **Sandbox 先驱**：见 **Part 3 · 2023-07 Code Interpreter / Agent Sandbox**；**Harness** 见下。

#### ★ 2024-07 · Context Engineering（上下文工程 · 命名普及）

> **一句话**：**Context Engineering** 超越单条 Prompt——系统性地 **Write / Select / Compress / Isolate** 每轮送入 LLM 的上下文；是 Prompt Engineering 的 2024+ 工程化升级版（三层栈中间层：**What to See**）。

- **缩写/全拼**：Context Engineering — 上下文工程
- **↑ 依赖**：Prompt Engineering · RAG · Function Calling · Agent 记忆
- **→ 引出**：**Harness**（执行环境）· Multi-Agent · Skills · MCP
- **↔ 三层栈**：Prompt = What to Say → **Context = What to See** → Harness = Build the World
- **类型**：工程模式
- **背景**：Prompt 不足以描述生产复杂度——检索片段、工具返回、记忆、状态挤满 context window
- **解决的问题**：编排 **检索片段 + 工具返回 + 记忆 + 输出协议**
- **人物/机构**：产业架构师社区；Andrej Karpathy 等；Cobus Greyling 综述传播
- **论文/来源**：工程实践命名；[Mei et al. · A Survey of Context Engineering (arXiv:2507.13334)](https://arxiv.org/abs/2507.13334)

  **四操作（Agent 上下文循环）**：

  1. **Write** — 写入长期记忆 / scratchpad / state  
  2. **Select** — 检索工具、知识、scratchpad、长期记忆  
  3. **Compress** — 摘要保留相关 token · 裁剪无关 token  
  4. **Isolate** — 状态分区 · sandbox · 多 Agent 上下文隔离  

  **综述三分法**（Greyling / Survey）：Retrieval & Generation → Processing → Management  
  **系统实现四分支**：Advanced RAG · Memory · Tool-Integrated Reasoning · Multi-Agent

  - **演进自 · Prompt Engineering**

> **📷 参考图** · [四操作 Write/Select/Compress/Isolate](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaaa8d3aab32815f859f4_image-4.png) · [Cobus Greyling · Context Engineering (Medium)](https://cobusgreyling.medium.com/context-engineering-a34fd80ccc26)

| | |
|:---:|:---:|
| ![四操作 · Write Select Compress Isolate](./ppt/reference-assets/curated/static/ref/context-engineering-four-pillars.png) | ![Context Engineering 演化时间线 · Survey Fig.2](./ppt/reference-assets/curated/static/ref/context-engineering-survey-evolution-timeline.png) |
| 四操作 · 写入/选择/压缩/隔离 | 演化 · RAG → Memory → Tools → Multi-Agent |

#### ★ 2024-06 · Agent 框架成熟化

- **类型**：基础设施
- **背景**：从 Demo 到可维护编排

  - **LangGraph (2024)**：LangChain 生态 **图状态机**、checkpoint、分支
  - **CrewAI (2024)**：**角色剧本**多 Agent
  - **AutoGen / AG2 (Microsoft, 2023-2024)**：对话式多 Agent
  - **OpenAI Assistants API (2023-11)**：threads、runs、内置工具
  - **OpenAI Agents SDK / Swarm (2024-2025)**：handoff 多 Agent
  - **Semantic Kernel (Microsoft)**：插件 + Planner，Azure/Copilot 扩展
  - **LlamaIndex Agents / Workflow**
  - **DSPy (2023-2024)**：程序化 Prompt 优化
  - **Haystack**：Pipeline + RAG Agent
  - **AgentScope (阿里)**、**ModelScope Agent**
  - **Pydantic AI / smolagents (HF) / MetaGPT / Vercel AI SDK / Mastra**：备查框架

> **📷 参考图** · `llm-universe` · LangChain 在 LLM 应用栈中的位置（编排层）

![LangChain 应用栈](./ppt/reference-assets/curated/llm-universe/C1-1-langchain.png)

> **📷 参考图** · `llm-universe` · LLM 应用开发整体流程

![LLM 开发流程](./ppt/reference-assets/curated/llm-universe/C1-4-flow_chart.png)

#### ★ 2024-10 · Skills（Agent Skills · 能力包）

- **类型**：工程模式 / 协议
- **背景**：重复 Prompt + 工具组合需复用；与 **Function Calling**、**MCP** 并列成「能力栈」
- **解决的问题**：**可编排能力单元**（schema、逻辑、错误处理）
- **人物/机构**：Anthropic；OpenClaw / Hermes 等生态借用同名概念
- **论文/来源**：Claude Skills 文档与开发者实践 (2024-2025)

- **Timeline Deck**：`id: skills` · 附图 ✅

![Agent Skills · Function Calling · MCP · standards](./ppt/reference-assets/curated/static/ref/agent-skills-standards.webp)

#### ★ 2024-08 · Harness（Agent 运行外壳 · 工程共识）

> **一句话**：**Harness** 是包在 Agent 外面的**投产外壳**——权限、人工审批、日志追踪、熔断、成本与评测；**没有 Harness 不要谈 L3 流程 Agent 上生产**。

- **缩写/全拼**：**Harness** — Agent Harness（智能体运行外壳/挽具）；**HITL** — Human-in-the-Loop（人在回路）
- **↑ 依赖**：Agent · Tool Calling · **Sandbox**（执行隔离）· **RAI** 治理要求
- **→ 引出**：Langfuse/LangSmith · L1/L2/L3 落地分层 · 企业选型（Dify vs 自研 Harness）
- **↔ 对比 · MCP**：MCP 连工具；Harness 管**敢不敢、谁批准、如何审计**
- **类型**：工程模式
- **背景**：Agent 乱调工具、不可审计、成本失控
- **人物/机构**：企业架构实践；Langfuse、LangSmith、Phoenix 等观测
- **论文/来源**：工程实践（无单一论文）

  - **子概念 · HITL · trace/日志 · 权限矩阵 · 熔断 · 黄金集回归**
  - **子概念 · L1 个人 / L2 部门助手 / L3 流程 Agent**
  - **子概念 · RPA vs Agent**：固定脚本 vs 语义循环
  - **↔ 三层栈 · vs Prompt / Context Engineering**（Zilliz 图）：**Prompt** = What to Say（单轮优化）→ **Context** = What to See（可见信息）→ **Harness** = Build the World（执行环境、工具、规则）
  - **Harness 四支柱**（投产图）：**Constraints** · **Feedback loops** · **Verification** · **Infrastructure** → **Reliable software**

> **📷 参考图** · [Zilliz · Harness Engineering for AI Agents](https://assets.zilliz.com/harness_engineering_ai_agents_4_2f4bc35890.png)

| | |
|:---:|:---:|
| ![三层栈 · Prompt → Context → Harness Engineering](./ppt/reference-assets/curated/static/ref/harness-engineering-three-tiers-zilliz.png) | ![AI Brain → Harness → Reliable Software Development](./ppt/reference-assets/curated/static/ref/harness-engineering-ai-brain-pipeline.png) |
| 三层 · What to Say / See / Build the World | 投产 · 约束 · 反馈 · 验证 · 基础设施 |

#### ★ 2024-02 · Sora（文生视频 · 预览）

- **类型**：产品
- **背景**：Diffusion + **DiT (Diffusion Transformer)**
- **解决的问题**：**文本→视频**生成
- **人物/机构**：OpenAI
- **论文/来源**：Video generation models as world simulators (OpenAI, 2024)

  - **关联 · Runway Gen-2/3、Pika、Kling 可灵、即梦、Luma、CogVideoX**

#### 2024-12 · DeepSeek-V3（开源 MoE 标杆）

- **类型**：产品
- **背景**：国产 **MoE** + 低成本 API
- **解决的问题**：私有化通用 LLM **高性价比**选项
- **人物/机构**：深度求索，中国
- **论文/来源**：DeepSeek-V3 Technical Report (2024)

  - **子概念 · MLA (Multi-head Latent Attention)** 等效率技术
  - **前序 · DeepSeek-V2/V2.5 (2024)**

> **📷 参考图** · `hands-on-llm` · DeepSeek 架构

| | |
|:---:|:---:|
| ![DeepSeek deepseek.png](./ppt/reference-assets/curated/hands-on-llm/deepseek.png) | ![DeepSeek bonus1](./ppt/reference-assets/curated/hands-on-llm/bonus_deepseek1.png) |

#### 2024-04 · GraphRAG（微软推广）

- **类型**：工程模式
- **背景**：朴素 RAG 对**全局性问题**弱
- **解决的问题**：文档→**知识图谱/社区摘要**→分层检索
- **人物/机构**：Microsoft Research；Eduardo 等
- **论文/来源**：From Local to Global: A Graph RAG Approach (2024)

  - **子概念 · Agentic RAG**：检索由 Agent **多步决策**
  - **子概念 · 知识图谱 KG vs 向量库**：显式关系 vs 语义相似

> **📷 参考图** · `protocols/graphrag-indexing.png`（SVG 同源 · 依据 Microsoft GraphRAG MIT 文档自绘）

![GraphRAG 索引流水线](./ppt/reference-assets/curated/protocols/graphrag-indexing.png)

#### 2024-10 · Claude Computer Use / GUI Agent

- **类型**：产品 / 能力
- **背景**：遗留系统无 API
- **解决的问题**：**看屏 + 点按**操作 GUI——高权限特例
- **人物/机构**：Anthropic
- **论文/来源**：Claude Computer Use 发布说明 (2024)

#### ★ 2024-02 · Dify / Coze / n8n（低代码 LLM 平台）

- **类型**：产品

  - **Dify (2023-05 开源，2024 国内普及)**：Workflow + RAG + Agent，可私有化
  - **Coze / 扣子 (2024-02 海外，国内更早)**：云上 Bot + 插件 + 工作流
  - **FastGPT / MaxKB / Bisheng 毕昇 / Ragflow**
  - **Flowise**：可视化 LangChain
  - **n8n / Zapier / Make + LLM 节点**：工作流集成范式
  - **国内云 · 百炼 / 千帆 / 元器**

- **Timeline Deck**：`id: dify` · 关键词 **Dify / Coze / n8n**

#### ★ 2024-03 · 安全与治理

- **类型**：治理

  - **Prompt Injection / 越狱**：恶意内容诱导越权；**RAG 投毒**
  - **Guardrails / Llama Guard**：输出安全过滤
  - **PII 脱敏**
  - **红队 / 越狱测试**
  - **合规 · 数据出境 / 等保 / 行业监管**
  - **成本归因 / token 预算**

#### ★ 2023-09 · 推理基础设施

- **类型**：基础设施

  - **vLLM (2023, PagedAttention)**：高吞吐推理服务
  - **TGI (Hugging Face)**、**SGLang**
  - **Ollama**：本地一键跑开源权重
  - **量化 · GPTQ / AWQ / INT4/INT8**

> **📷 参考图** · `hands-on-llm` · 量化推理

![量化 Quantization](./ppt/reference-assets/curated/hands-on-llm/quant.png)

---

## 2025—2026 · 推理链开源、个人助理现象

#### ◆ 2025-01 · DeepSeek-R1（开源推理模型）

> **一句话**：**DeepSeek-R1** 用 **RL 训练长推理链** 并**开源权重**，还可 **蒸馏** 到小模型——把 o1 类「Thinking」拉到私有化可部署区间。

- **缩写/全拼**：**R1-Distill** — 将大模型推理能力蒸馏到小模型（见 **2015 Knowledge Distillation**）
- **↑ 依赖**：CoT/Thinking 范式 · **Knowledge Distillation（2015）** · RL 对齐思想
- **→ 引出**：QwQ、开源推理小模型 · 边缘部署
- **类型**：产品 / 学术 · **里程碑**
- **背景**：o1 闭源；行业需要可私有化 **Thinking**
- **解决的问题**：**RL 训练长推理链** + **开源权重** + 蒸馏到小模型
- **人物/机构**：深度求索，中国
- **论文/来源**：DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2025)

  - **子概念 · R1-Zero / R1-Distill**
  - **子概念 · 蒸馏 Distillation**：R1 教师 → Qwen/Llama 7B/14B 学生；与 **2015 经典蒸馏** 同逻辑——**大模型教小模型**
  - **对比 · ReAct**：模型内化 vs 外挂循环

> **📷 参考图** · `hands-on-llm` · 推理链（与 o1 同类概念）

![DeepSeek R1 / 推理链 bonus_reasoning2](./ppt/reference-assets/curated/hands-on-llm/bonus_reasoning2.png)

#### ★ 2025-01 · OpenAI o3 / o4-mini、Claude 4、Gemini 2.5

- **类型**：产品
- **背景**：推理与 Agent 原生竞争
- **人物/机构**：OpenAI、Anthropic、Google

#### ★ 2025-02 · Claude Code / Cursor Agent / Devin 类（Coding Agent）

> **一句话**：IDE 从 **Copilot 式补全**（← **Codex 2021**）进化为 **仓库级 Agent**——**Claude Code / Cursor Agent** 用 frontier LLM + **Harness**（读仓库、bash/git、沙箱）做端到端研发任务；与 2021 Codex **同谱系、不同代**。

- **类型**：产品
- **背景**：IDE 从补全到 **仓库级 Agent**（见 **Codex 页**演进表）
- **痛点**：单行补全无法覆盖「改多文件、跑测试、开 PR」等端到端研发任务
- **解决的问题（→ 贡献）**：**仓库级 Coding Agent**——计划 · 编辑 · 执行 · 验证
- **人物/机构**：Anthropic (Claude Code)、Anysphere (Cursor)、Cognition (Devin) 等
- **↔ 与 Codex / GPT**：**Claude Code / Cursor 不运行 2021 Codex 权重**——通常调用 **Claude / GPT-4o 等 frontier 通用模型** + 自研 IDE Harness；**OpenAI Codex CLI** 则沿用 OpenAI 命名、走 GPT 系云 Agent

- **Timeline Deck**：`id: claude-code` · 附图 ✅

![Claude Code terminal · Anthropic / Ollama blog](./ppt/reference-assets/curated/static/ref/claude-code-terminal.png)

#### ★ 2025-12 · OpenClaw / 「养龙虾」（个人 AI 助理现象）

> **一句话**：**OpenClaw** 是**自托管 Gateway + IM 渠道（飞书/微信等）+ Skills** 的个人助理栈——把 Agent 塞进日常聊天软件。

- **缩写/全拼**：OpenClaw — 开源个人 AI 助理项目（中文圈俗称「养龙虾」）
- **↑ 依赖**：LLM API · Function Calling/Agent · MCP/Skills 思想 · 多渠道 Bot
- **→ 引出**：**Hermes Agent**（2026，见下）· 企业 **Harness** 对照需求
- **类型**：现象 / 产品
- **背景**：2025 末–2026 中文 IM 个人助理爆发；降低「助理在群里干活」门槛
- **人物/机构**：OpenClaw 开源社区
- **论文/来源**：开源项目文档 (2025-2026)

  - **子概念 · 本地 Gateway / 多渠道 / Live Canvas**
  - **边界**：个人效率 OK；**写 CRM/OA 须企业 Harness + MCP**

> **📷 参考图** · `openclaw`

![OpenClaw architecture · Channels / Gateway / Workspace / Sandbox / Memory](./ppt/reference-assets/curated/openclaw/openclaw-architecture-accucrazy.jpeg)

#### ★ 2026-02 · Hermes Agent（Nous Research · 持久记忆 Agent）

> **一句话**：**Hermes Agent** 是强调**持久记忆 + 从任务中自动沉淀 Skills + 7×24 自托管**的开源 Agent 运行时——常被视作 OpenClaw 之后又一轮「个人 Agent 平台」热点。

- **缩写/全拼**：Hermes Agent — 开源自主 Agent（Nous Research，MIT）
- **↑ 依赖**：OpenClaw 等**渠道 Agent 现象**（证明需求）· MCP（可作 Server）· 多模型 API
- **→ 引出**：云厂商一键模板（如 Lighthouse）· 「Tier 3 运行时 Agent」讨论
- **类型**：产品 / 现象
- **背景**：OpenClaw 把「IM 里养助理」推上舆论顶；用户要 **更长期记忆、技能复利、可换模型**
- **解决的问题**：会话型 Chat **不累积**；Hermes 主打 **跨会话记忆 + Skill 自动创建 + systemd 常驻**
- **人物/机构**：Nous Research（美国）；2026-02 前后公开发布
- **论文/来源**：Hermes Agent 开源文档与发布说明

- **Timeline Deck**：`id: 2026-hermes` · 附图 ✅

![Hermes Agent terminal · Nous Research](./ppt/reference-assets/curated/static/ref/hermes-agent-terminal.png)

  **为何在 OpenClaw 之后「又火」一层（讨论要点）**：

  1. **需求已被 OpenClaw 验证**：飞书/微信/Telegram 助理形态成立，市场从「有没有」变成「谁更好用、更长久」  
  2. **记忆与复利**：Hermes 强调 **persistent memory + skill compounding** —— 用得越久越省 token、越快（社区 benchmark 称述，需自评测）  
  3. **MIT + 自托管叙事**：数据在自有 VPS；对接 OpenRouter/DeepSeek 等 **200+ 模型**，降低 lock-in  
  4. **MCP 双向**：既可消费 MCP Server，也可对外提供 MCP —— 与现有工具栈拼接  
  5. **传播节奏**：2026 Q1 技术社区（与 OpenClaw 对比评测、一键部署教程）叠加，形成 **第二波** 个人 Agent 热度  

  - **↔ 对比 · OpenClaw**：OpenClaw 偏 **渠道 + Gateway + 龙虾生态**；Hermes 偏 **长期运行 + 记忆/技能复利 + Nous 模型生态** —— **并列现象**，非替代关系  
  - **边界**：同 OpenClaw —— 个人助理 ≠ 企业 L3；写生产系统仍要 **Harness**

#### 2025-04 · Llama 4、Qwen3、GLM-4.5 等

- **类型**：产品
- **背景**：开源权重持续迭代
- **人物/机构**：Meta、阿里巴巴、智谱等

#### ★ 2025-03 · Manus（通用 Agent 产品）

- **类型**：产品 / 现象
- **背景**：「一键完成复杂任务」营销；2025-03 前后引发通用 Agent 讨论
- **人物/机构**：Butterfly Effect（Monica 团队）
- **论文/来源**：产品发布——选型需看 Harness 与评测

- **Timeline Deck**：`id: manus` · 主标题 **Manus**（非泛称）

#### 2025-06 · AI PC / NPU（端侧推理）

- **类型**：基础设施
- **背景**：本地小模型 + 硬件加速
- **人物/机构**：Intel、AMD、Qualcomm、Apple 等

---

# 附录 A · 多模态生成支线（图像 / 视频 / 语音 / 音乐）

> **📷 Hands-On LLM 全书结构**（定位各章与附图分布）

![Hands-On LLM 目录结构 toc](./ppt/reference-assets/curated/hands-on-llm/toc.png)

> 与文本 LLM **时间交错**；通览时保证「**块不缺失**」。

#### ◆ 2013 · VAE（Variational Autoencoder · 变分自编码器）

> **一句话**：**VAE（Variational Autoencoder · 变分自编码器）** 不是傅立叶换频、也不是传统降噪——而是从大量图里**学一张小「潜空间地图」**，再解码画回来；Stable Diffusion 的 **Latent** 就来自这条路。

- **缩写/全拼**：**VAE** — Variational Autoencoder（变分自编码器）
- **↑ 依赖**：深度学习 · 概率编码
- **→ 引出**：**Latent Diffusion / Stable Diffusion** · DALL·E 的 dVAE
- **类型**：学术
- **人物/机构**：Kingma & Welling 等
- **论文/来源**：Auto-Encoding Variational Bayes (2013)

- **Timeline Deck**：`id: vae` · 附图 ✅

![VAE · Encoder → latent distribution → sample → Decoder · Diving into Genetics and Genomics](./ppt/reference-assets/curated/static/ref/vae-encoder-latent-decoder.png)

#### ◆ 2020 · Diffusion Models（扩散模型 / DDPM）

- **类型**：学术 / 生成模型
- **背景**：GAN 训练不稳、模式崩塌
- **解决的问题**：**逐步去噪**生成高质量样本——比 GAN 训练更稳定
- **人物/机构**：Sohl-Dickstein · **Ho & Salimans**（DDPM, 2020）
- **论文/来源**：Denoising Diffusion Probabilistic Models (2020)

  - **子概念 · Forward diffusion**：向数据逐步加噪
  - **子概念 · Reverse diffusion**：学习逐步去噪重建
  - **→ 引出**：Latent Diffusion · **Stable Diffusion (2022)**

> **📷 参考图** · Deck · [`diffusion-model-geeksforgeeks.webp`](https://www.geeksforgeeks.org/deep-learning/diffusion-models-deep-learning/)（Forward / Reverse diffusion · GeeksforGeeks）

**图像生成依赖链（与 DALL·E 分叉）**：

```text
VAE (2013) ──► 潜空间表示
    ↓
DDPM / Diffusion (2020) ──► 逐步去噪生成
    ↓
+ CLIP (2021) ──► 文本条件
    ↓
LDM / Stable Diffusion (2022-08) ──► 开源文生图
    ↓
SDXL / SD3 / FLUX (2023–2024)

并行线：DALL·E (2021) ── Transformer + dVAE，非 LDM 路线
```

#### ★ 2022-04 · DALL·E 2 / Midjourney v4–v6

- **类型**：产品
- **背景**：消费级文生图
- **人物/机构**：OpenAI；Midjourney

#### ★ 2023-07 · Stable Diffusion XL / SD3 / FLUX

- **类型**：产品
- **背景**：开源 vs 闭源文生图并存
- **人物/机构**：Stability AI（SDXL 2023-07）；Black Forest Labs（FLUX 2024-08）；SD3（2024-06）

#### ★ 2023-11 · OpenAI TTS / 2024 Realtime 语音

- **类型**：产品
- **背景**：高质量 **TTS** 与实时对话
- **人物/机构**：OpenAI；ElevenLabs (2023)

#### ★ 2024-06 · Kling · Wanxiang · Kolors（中国文生图 / 视频）

- **通义万相 Wanxiang、可图 Kolors、可灵 Kling、即梦 Seedance、Hailuo MiniMax**

- **Timeline Deck**：`id: kling-wanxiang-kolors` · 关键词 **Kling / Wanxiang / Kolors**

#### 2023-12 · Suno / Udio（文生音乐）

- **类型**：产品
- **背景**：**Music / Audio Generation**
- **人物/机构**：Suno、Udio

#### 2024-05 · CosyVoice / Fish-Speech / ChatTTS（开源 TTS）

- **类型**：产品 / 开源
- **背景**：中文 TTS 与声音克隆
- **人物/机构**：阿里 FunAudio 等

---

# 附录 B · 企业数据语义支线（Ontology / Palantir / 主数据）

#### ★ 2000s · Knowledge Graph（知识图谱）

> **一句话**：**Knowledge Graph** 用 **节点（实体）+ 边（关系）+ 标签** 把真实世界的对象与联系存进图数据库——**Subject · Predicate · Object**（RDF 三元组）；Google **Knowledge Graph（2012）** 把这一概念推上大众搜索界面，规模化后成为 AI 检索与问答的**结构化底座**。

- **缩写/全拼**：**KG** — Knowledge Graph（知识图谱）；**RDF** — Resource Description Framework（资源描述框架）
- **↑ 依赖**：Semantic Web / Berners-Lee · 专家系统时代的显式知识表示
- **→ 引出**：**Ontology（OWL）** · **GraphRAG** · 向量 RAG（**互补**——图给关系遍历，向量给语义相似）
- **类型**：工程模式
- **背景**：1990s–2000s 语义网与 RDF 实践；**2012** Google 在 Search 中发布 Knowledge Graph，「知识图谱」一词广泛普及（见 [IBM · What is a knowledge graph?](https://www.ibm.com/think/topics/knowledge-graph)）
- **痛点**：关键词检索与扁平文档**无法可靠消歧实体、沿业务关系确定性遍历**（如 Apple 公司 vs apple 水果）
- **解决的问题**（→ 贡献）：**显式实体关系**图谱——可查询、可遍历、可消歧的结构化底座
- **人物/机构**：Google（2012 KG）；Berners-Lee（语义网）；Wikimedia **Wikidata**（1.2 亿+ 条目，多语言开放图谱）
- **论文/来源**：IBM What Is a Knowledge Graph? · Google Knowledge Graph 发布说明 (2012)

  - **三要素 · Nodes / Edges / Labels**：节点 = 实体（人、机构、事件）；边 = 关系（如 IBM → customer → Ogilvy）；标签分类节点类型
  - **子概念 · Schemas · Identities · Context**：模式定框架、身份对齐实体、上下文消歧多义词——NLP **语义 enrichment** 从异构数据里抽对象与关系
  - **子概念 · vs RAG / vs Ontology**：KG 强调**实例与关系网络**；Ontology 强调**类型与约束**（见 2004 OWL 页）；RAG 擅长非结构化段落——三者**并存分工**
  - **用例备查**：Google SERP、Wikidata/DBpedia、推荐（零售/Netflix）、金融 KYC、医疗诊断辅助

- **Timeline Deck**：`id: knowledge-graph` · `editorial` · 精修 ✅ · 附图 ✅

![Knowledge graph entities and relations · Zilliz](./ppt/reference-assets/curated/static/ref/knowledge-graph-illustration.png)

#### ★ 2004-02 · OWL Web Ontology Language（企业本体）

> **一句话**：**OWL**（Web Ontology Language）用 **类 / 属性 / 约束** 形式化领域概念——W3C **2004-02** 发布 OWL 1.0，让「客户、合同、商机」等**类型系统**可互操作、可推理；哲学上的 Ontology 很古老，本页标的是**工程标准**节点（非哲学史）。

- **缩写/全拼**：**OWL** — Web Ontology Language；**RDF** — Resource Description Framework
- **↑ 依赖**：Semantic Web · **Knowledge Graph**（实例与关系）· 企业 MDM / 主数据
- **→ 引出**：**Palantir Ontology**（2003 成立 · 产品化语义层）· **GraphRAG** · 向量 RAG（**互补**）
- **类型**：工程模式 · W3C 标准
- **场景（业务可感知）**：CRM 的「客户」、ERP 的「客商」、BI 的「账户」——三套 ID、三种口径；OWL/RDF 项目要把**类、关系、约束**对齐后再做分析与自动化。
- **背景**：2000 年代语义网；**OWL 1.0（2004-02）** 与 **OWL 2（2009）** 定义多种语法（Functional / Manchester / RDF/XML / Turtle）与 **Direct / RDF-Based Semantics**
- **解决的问题**：跨系统 **语义一致** + **可推理的类型约束**——对比「只把文档切块做向量检索」
- **人物/机构**：W3C OWL Working Group；Berners-Lee 语义网
- **论文/来源**：[OWL 2 Web Ontology Language overview (W3C)](https://www.w3.org/TR/owl2-overview/) · OWL 1.0 (2004)

  - **子概念 · 结构**：Ontology Structure ↔ RDF Graph 映射；多种序列化语法
  - **子概念 · vs KG**：KG 偏**实例网络**；OWL 偏**类型、属性、约束**（TBox vs ABox 分工）
  - **子概念 · vs RAG**：**结构化对象** vs **非结构化文档**——并存，分工不同

- **Timeline Deck**：`id: 2000s-ontology` · 主标题 **OWL Web Ontology Language** · `editorial` · 精修 ✅ · 附图 ✅

![OWL 2 structure · syntaxes, ontology core, semantics (W3C)](./ppt/reference-assets/curated/protocols/owl2-structure-w3c.png)

#### ★ 2003-05 · Palantir（Foundry · Ontology · AIP）

> **一句话**：**Palantir** 2003 年 5 月成立——以 **Ontology** 为中枢把数据、逻辑、动作与权限织成企业「数字孪生」；**Foundry / Gotham** 与政府、金融、大型工业客户落地；**AIP** 把 LLM Agent 绑定在 Ontology 权限之上——AI 时代的重要**语义层 + Agent** 关键词。

- **缩写/全拼**：**Palantir** — Palantir Technologies（2003-05 成立）；**AIP** — Artificial Intelligence Platform
- **↑ 依赖**：**OWL / RDF** 思想 · Knowledge Graph · 企业数据集成
- **→ 引出**：GraphRAG · MCP/Dify（**平台语义层** vs 开放协议 vs 低代码 PoC）· 企业 Agent 写库
- **类型**：产品平台
- **背景**：2003-05 硅谷成立；Gotham（政府/情报）→ Foundry（商业数据平台）→ **Ontology System**（Object / Link / **Action**）→ **AIP Agent**
- **痛点**：企业数据困在文档、报表与烟囱系统里——Agent 无法在有**权限与工作流**约束下读写真实业务对象
- **解决的问题**（→ 贡献）：Object / Link / **Action** + 权限 + 工作流 + LLM——**有治理的业务对象**上操作，而非裸文档 RAG
- **人物/机构**：Palantir Technologies（Karp 等），美国
- **论文/来源**：Palantir Foundry Architecture · [Ontology System docs](https://www.palantir.com/docs/foundry/architecture-center/ontology-system/)

  - **子概念 · Ontology System**：Data · Logic · Action · Security——Analytics / Automations / Products / **Agent**
  - **子概念 · AIP Agent**：绑定 Ontology 权限的 Agent
  - **↔ 对比 · MCP / Dify**：平台语义层 vs 工具协议 vs 低代码 PoC

- **Timeline Deck**：`id: palantir` · 关键词 **Palantir** · 附图 ✅

![Palantir Ontology System overview](./ppt/reference-assets/curated/enterprise/palantir-ontology-system.png)

![Palantir Ontology System · Data · Logic · Action · Security (zoom)](./ppt/reference-assets/curated/enterprise/palantir-ontology-system-zoom.png)

#### · 2019 · Data Fabric / 湖仓（Gartner 现代定义）

> **一句话**：**Data Fabric（Gartner 版）** — 以**主动元数据**为核心的数据集成设计范式：逻辑统一访问、数据**原地不动**、全域治理；与 NetApp 2000s–2017 **存储层 Data Fabric** 同名异义，勿混。

- **类型**：工程模式
- **背景**：湖、仓、SaaS 分散；Gartner 自 **2019** 起在 D&A 趋势/Hype Cycle 中系统推广**元数据驱动**织物；与 **湖仓一体（~2020）**、**data mesh** 同期讨论
- **解决的问题**：跨源集成与治理成本高 → **统一发现、血缘、策略**的访问层，而非再建一套 ETL 烟囱
- **论文/来源**：[Gartner Top 10 D&A Trends 2019](https://www.gartner.com/en/newsroom/press-releases/2019-02-18-gartner-identifies-top-10-data-and-analytics-technolo) · [Hype Cycle for Data Management 2019](https://www.gartner.com/en/documents/3955768) · [Top 10 Trends 2021](https://www.gartner.com/en/newsroom/press-releases/2021-03-16-gartner-identifies-top-10-data-and-analytics-technologies-trends-for-2021)

  - **⚠ 同名异义 · NetApp Data Fabric**：约 **2000s–2017** 指**混合云存储/数据移动**架构（如 NetApp WP-7218, 2017-03），**不是** Gartner 主动元数据织物
  - **Gartner 现代 Data Fabric 关键节点（可核对）**：
    - **2019-02**：Top 10 Data & Analytics Technology Trends — **Trend #6 Data Fabric**（悉尼峰会发布；非 #1）
    - **2019-07**：*Hype Cycle for Data Management* — Data Fabric 处于 **Peak of Inflated Expectations**
    - **~2020-12**：*Emerging Technologies: Data Fabric Is the Future of Data Management*（业界常引用的定义强化报告）
    - **2021-03**：Top 10 Trends — **Trend #3「Data Fabric Is the Foundation」**（**非 TOP1**；#1 为 smarter/responsible/scalable AI）
  - **子概念 · Active metadata**：被动元数据 → 持续分析 → 自动化集成/治理建议
  - **子概念 · Connected Data Catalog / Knowledge Graph**
  - **↔ 对比 RAG**：织物管**结构化访问与治理**；RAG 管**非结构化文档** chunk 检索——并存分工

> **📷 参考图** · Deck · `data-fabric-architecture.png`（概念同心圆）· [`data-fabric-informatica-idmc.png`](https://www.informatica.com/content/dam/informatica-com/en/collateral/reference-architecture/intelligent-data-fabric_reference-architecture_4324en.pdf)（Informatica IDMC · CLAIRE · 1–5 层）

#### · 2017 · Digital Twin（数字孪生）

> **一句话**：在数字空间维护**设备 / 产线 / 设施**的可操作镜像——IoT 与仿真支撑监控、预测与闭环控制。

- **类型**：工程模式
- **背景**：NASA 等 **2010** 年代已有孪生体概念；**Gartner 2017** 起将 Digital Twin 列为十大战略技术，工业 IoT 规模化
- **解决的问题**：物理系统难在投产前验证变更 → 需要**传感驱动、可回放**的数字模型
- **关联**：Ontology / 语义对象思想在工业场景；与 LLM 文档 RAG **分工不同**
- **论文/来源**：Gartner Top 10 Strategic Technology Trends (2017)；工业 IoT 产业实践

> **📷 参考图** · Deck · `digital-twin-ptc.jpg`（物理资产 vs 数字模型）· `digital-twin-opentext.png`（OpenText 概念图）

#### · OSL / 数据产品（本仓库语境 · 备查）

- **类型**：工程模式
- **背景**：统一本体与数据产品交付
- **关联**：见仓库 OSL 文档——对客户若相关则作 **A** 级提及

- **Timeline Deck**：年表备查 · **Deck 跳过**（内部产品，不对 Workshop 观众单页呈现）

---

# 附录 C · CONCEPT-COVERAGE §2 覆盖对照

> **验收**：下表每一行应在正文或附录中有对应条目。✓ = 已覆盖。

### §2.1 模型与训练

| 概念 | 年表位置 |
|------|----------|
| GPT-3/4/4o/o1/o3、ChatGPT | Part 2 GPT-3 · Part 3 ChatGPT/GPT-4 · Part 4 GPT-4o/o1 |
| Assistants/Responses API | Part 3 Assistants API · Part 4 Agents SDK |
| Claude + Constitutional AI | Part 3 Constitutional AI · Claude 2/3 · Part 4 Computer Use |
| Gemini 长上下文/多模态 | Part 3 Gemini · Part 4 Gemini 2 |
| Llama 2/3/4 | Part 3 Llama · Part 4 Llama 4 |
| Qwen 通义 | Part 3 中国大模型 · Part 4 Qwen3 |
| DeepSeek 全系 | Part 3 DeepSeek · Part 4 V3 · Part 4/5 R1/Coder/Janus |
| Kimi / GLM / Mistral/Mixtral/MoE | Part 3 各条 |
| 闭源 API vs 开源权重 vs 私有化 | Part 3 Llama 段 |
| 预训练/SFT/RLHF/DPO/ORPO | Part 2-3 对齐段 |
| LoRA/QLoRA/微调 | Part 2 LoRA |
| 量化 GPTQ/AWQ | Part 4 推理基础设施 |
| MoE/蒸馏/多模态/Embedding 模型 | 各 Part 子概念；**蒸馏** Part 1 2015 · R1-Distill Part 5 |
| CLIP / VAE / LDM / Stable Diffusion | Part 2 CLIP/DALL·E · Part 3 SD · **附录 A 生成链** |
| RAI（Responsible AI） | Part 2 RAI · 与 RLHF 对照 |

### §2.2 企业数据语义

| 概念 | 年表位置 |
|------|----------|
| 主数据/CRM 对象 | 附录 B Ontology |
| KG / Ontology / Palantir / GraphRAG | 附录 B · Part 4 GraphRAG |
| Data Fabric / 湖仓 / 数字孪生 / OSL | 附录 B |
| RAG vs 结构化分工 | 附录 B + Part 3 RAG |

### §2.3 LLM 使用层

| 概念 | 年表位置 |
|------|----------|
| Token/BPE/Context/Prompt 六要素 | Part 3 Prompt Engineering |
| System/User/Assistant、Few-shot、ICL | Part 2-3 |
| CoT / ToT | Part 3 CoT · ToT |
| 幻觉/知识截止 | Part 3 幻觉 |
| Temperature/top-p、Structured Output | Part 3 Prompt 子概念 |
| Context Engineering | Part 4 |
| Prompt Injection/PII | Part 4 安全 |

### §2.4 RAG 与知识工程

| 概念 | 年表位置 |
|------|----------|
| RAG/Chunking/Embedding/Hybrid/Rerank | Part 2 RAG 论文 · Part 3 RAG 产业化 |
| VectorDB 产品名 | Part 3 子概念 · 附录 D |
| Query Rewriting/HyDE/Agentic/GraphRAG | Part 3-4 子概念 |
| Citation/Grounding/权限/评测/RAGAS | Part 3 RAG 子概念 |
| LangChain/LlamaIndex | Part 3 |
| Text-to-SQL/文档质量 | Part 3 RAG 子概念 |

### §2.5 Agent 与协议

| 概念 | 年表位置 |
|------|----------|
| Function Calling/Agent/ReAct | Part 3 |
| Plan-and-Execute/Reflexion | Part 3 Agent 段 |
| Assistants/Agents SDK/Swarm | Part 3-4 |
| Claude Tool Use/Computer Use | Part 3-4 |
| LangGraph/CrewAI/AutoGen/等框架 | Part 4 Agent 框架 |
| MCP/A2A/Skills/Harness/HITL | Part 4 |
| Sandbox / Code Interpreter | Part 3 2023-07 · **附录 H** |
| Multi-Agent / Hermes Agent | Part 4 Multi-Agent · Part 5 Hermes |
| RPA vs Agent/OpenClaw/插件 GPTs | Part 4-5 |
| Devin/Manus | Part 5 |

### §2.6—§2.10 其余

| 域 | 年表位置 |
|----|----------|
| Thinking/Test-time/o1/R1/QwQ | Part 4 o1 · Part 5 R1 |
| Dify/Coze/n8n/AutoGPT 等 | Part 3-4 低代码 · Agent 实验 |
| Copilot/Cursor/Perplexity/飞书助手 | Part 3-5 产品 |
| vLLM/Ollama/Langfuse/Guardrails/合规/L1-L3 | Part 4 |
| 专家系统/MYCIN/规则/DMN/ML/CNN/ImageNet/Word2Vec/搜索推荐 | Part 0-1 |

**结论**：§2 勾选表 **100% 映射**至本 timeline；产品名细节见 [MODEL-ECOSYSTEM.md](./MODEL-ECOSYSTEM.md)。

---

# 附录 D · 里程碑速查（◆ 通览必看）

| 时间 | ◆ 里程碑 | 一句话 |
|------|----------|--------|
| 1956 | AI 学科命名 | 符号推理起点 |
| 1976 | Expert System / MYCIN | 感染科规则进电脑，可审计直到写不完 |
| 2012 | AlexNet | 深度学习复兴 |
| 2013 | Word2Vec | 向量表示 → Embedding 前史 |
| 2015 | Knowledge Distillation | 大模型教小模型 |
| 2017 | Transformer | 现代 LLM 骨架 |
| 2018 | BERT / GPT-1 / RAI | 理解 vs 生成；企业 AI 治理 |
| 2020-05 | GPT-3 | 规模化破圈；「LLM」产业热词 |
| 2020-01 | Scaling Laws | 算力换能力 |
| 2020-10 | RAG 论文 | 检索增强生成 |
| 2021-01 | CLIP | 图文统一嵌入 |
| 2022-01 | CoT | 显式推理步骤 |
| 2022 | RLHF + ChatGPT | 对齐 + 消费破圈 |
| 2022-08 | Stable Diffusion | 开源文生图 |
| 2022-10 | ReAct | Reason + Act 循环 |
| 2023-03 | GPT-4 | 多模态 frontier |
| 2023-06 | Function Calling | 模型调 API |
| 2023-07 | Code Interpreter / Sandbox | 隔离执行代码 |
| 2024-05 | GPT-4o | 原生多模态/语音 |
| 2024-09 | o1 | 推理模型 / 测试时计算 |
| 2024-11 | MCP | 工具连接标准协议 |
| 2025-01 | DeepSeek-R1 | 开源推理链 + 蒸馏 |
| 2025-26 | OpenClaw | 个人 IM 助理 |
| 2026-02 | Hermes Agent | 持久记忆 Agent 第二波 |

---

# 附录 E · 概念演进关系（简图）

```text
Expert System ──撞墙──► ML/DL ──► Word2Vec/Embedding
                                      │
Transformer ──► BERT(懂) / GPT(写) ──► GPT-3/Scaling Law
                                      │
                         RLHF/SFT ──► ChatGPT
                                      │
              ┌───────────────────────┼───────────────────────┐
              ▼                       ▼                       ▼
         Prompt/ICL              RAG(2020→23)           Function Call
              │                       │                       │
              ▼                       └───────────┬───────────┘
         CoT/Thinking                         ReAct Agent
              │                                 │
              ▼                                 ▼
         o1/R1(内化推理)              Skills + MCP + Harness + Sandbox
              │                                 │
              └────────────► L1/L2/L3 企业落地 ◄┘
                                    │
                    OpenClaw (2025) ──► Hermes (2026) 个人 Agent 第二波

并行支线：VAE → Diffusion → CLIP → SD/DALL·E/MJ ──► Sora/可灵 (视频)
         Whisper (ASR) ──► TTS/Realtime (语音)
         KG/Ontology/Palantir ──► 与 RAG 并存
```

---

# 附录 F · 附图覆盖度与相关性

> **统计基准**：`ppt/reference-assets/curated/` 共 **86+** 个文件（2026-06 增补 Transformer / MCP / CoT / GraphRAG）；下表按 **CONCEPT-COVERAGE 主线概念** 评估。  
> **相关性**：高 = 图直接对应该概念 · 中 = 同域可借用 · 低 = 仅 Logo/间接 · — = **本地无图**

## F.1 已有附图 · 概念映射

| 概念（年表条目） | 文件 | 来源 | 相关性 | 备注 |
|------------------|------|------|--------|------|
| **LLM 演进总览** | `C1-1-LLMs_0925_final.png` | llm-universe | **高** | Part 2 开篇 |
| **GPT 系列** | `C1-1-GPT_series.png` | llm-universe | **高** | GPT-2 条目 |
| **Scaling Law** | `C1-1-Scaling_law.png` | llm-universe | **高** | |
| **ChatGPT / 对齐** | `C1-1-ChatGPT.png` | llm-universe | **高** | |
| **开源 LLM 生态** | `C1-1-Summary_of_Open_Source_LLM.png` | llm-universe | **高** | Llama 条目 |
| **RAG 动机** | `C1-1-RAG.png` | llm-universe | **高** | |
| **RAG 四阶段** | `C1-2-RAG.png` | llm-universe | **高** | 2020 RAG + 2023 产业化 |
| **RAG 详管线** | `C5-3-rag.png` | llm-universe | **高** | 较大，七步展开 |
| **RAG 案例架构** | `C6-1-rag.png` | llm-universe | **高** | 知识库助手 |
| **Embedding** | `C3-1-embedding.png` | llm-universe | **高** | Word2Vec 后继 |
| **语义相似** | `C3-2-similar.png` | llm-universe | **高** | |
| **RAG/LLM 评测** | `C5-1-eval.png`, `C1-4-LLM_eval.png` | llm-universe | **高** | |
| **LLM 开发流程** | `C1-4-flow_chart.png` | llm-universe | **中** | 工程全景 |
| **LangChain 栈** | `C1-1-langchain.png` | llm-universe | **中** | Agent 框架段 |
| **BERT/Encoder 路线** | `bart-transformations.png` | so-large-lm | **中** | BERT 条目 |
| **MoE** | `moe-figure.png`, `bonus_moe.png` | so-large-lm / hands-on-llm | **高** | |
| **Llama 架构** | `llama-3-arch.png` | so-large-lm | **高** | |
| **Agent / ReAct** | `react-agent-mcp-local-tools.png`, `react-task-llm-tools-loop.gif` | Workshop / Substack | **高** | MCP 工程 + TAO 循环动图 |
| **Function Calling** | `tool.png` | so-large-lm | **高** | |
| **推理 / o1 / R1** | `reasoning.png`, `bonus_reasoning1/2.png` | hands-on-llm | **高** | o1 + DeepSeek-R1 |
| **DeepSeek** | `deepseek.png`, `bonus_deepseek1/2.png` | hands-on-llm | **高** | V3/R1 段 |
| **Diffusion / SD** | `diffusion.png`, `bonus_sd.png` | hands-on-llm | **高** | 附录 A |
| **量化** | `quant.png`, `bonus_int8.png` | hands-on-llm | **高** | 推理基础设施 |
| **OpenClaw** | `openclaw-architecture-accucrazy.jpeg`（+ `pixel-lobster.svg` 备） | openclaw | **高** | 架构示意图（ACCUCRAZY） |
| **Transformer** | `static/ref/transformer.png`, `transformer-self-attention.png` | Jalammar | **高** | 教育用途 · 外发署名 |
| **CoT** | `cot-zero-shot-promptingguide.png`, `cot-mas-reagent-comparison.png` | Prompting Guide / LinkedIn · 备 `cot-zero-shot.svg` | **高** | 苹果题 demo |
| **MCP / A2A / GraphRAG** | `protocols/*`（Medium 科普图 + GraphRAG 自绘） | Medium / 自绘 | **高** | |
| **Palantir Ontology** | `enterprise/palantir-ontology-concept.svg` | 自绘概念 | **中** | 非厂商原图 |
| **Prompt / RLHF** | `dive-into-prompting.pdf`, `RLHF.pdf` | dive-into-llms | **高** | PDF 备料，未 inline |
| **全书结构** | `toc.png`, `bonus_overview.png` | hands-on-llm | **低** | 备查索引 |

## F.2 里程碑 ◆ 概念 · 附图状态

| ◆ 里程碑 | 有图？ | 图/缺图建议 |
|----------|--------|-------------|
| 1956 AI 学科 | ❌ | 自绘 Dartmouth 时间轴 |
| 1976 专家系统 | ✅ | `expert-system-what-is.jpeg` · System Design Handbook |
| 2012 AlexNet | ❌ | 外链 ImageNet 曲线或 Hands-On CNN（未同步） |
| 2013 Word2Vec | ✅ | C3-1 / C3-2 |
| 2017 Transformer | ✅ | `static/ref/transformer.png` · Jalammar |
| 2020 GPT-3 | △ | 借用 GPT_series 局部 |
| 2020 Scaling Law | ✅ | C1-1-Scaling_law |
| 2020 RAG 论文 | ✅ | C1-1-RAG / C1-2-RAG |
| 2022 ChatGPT | ✅ | C1-1-ChatGPT |
| 2022 ReAct | ✅ | react-agent-mcp-local-tools.png + react-task-llm-tools-loop.gif |
| 2022 CoT | ✅ | cot-zero-shot-promptingguide.png + cot-mas-reagent-comparison.png |
| 2023 GPT-4 | ❌ | 产品截图 press kit |
| 2023 Llama | ✅ | llama-3-arch + 开源生态 |
| 2023 Function Call | ✅ | tool.png |
| 2024 GPT-4o | ❌ | 官方 omni 示意图 |
| 2024 o1 | ✅ | reasoning.png |
| 2024 MCP | ✅ | `protocols/mcp-medium-architecture.png`（Medium 主图）+ `anthropic-mcp-intro-hero.png` |
| 2024 GraphRAG | ✅ | `protocols/graphrag-indexing.svg` |
| 2025 A2A | ✅ | `protocols/a2a-plainenglish-overview.png`（Medium 主图） |
| 2025 DeepSeek-R1 | ✅ | bonus_reasoning2 + deepseek |
| 2025-26 OpenClaw | ✅ | openclaw-architecture-accucrazy.jpeg |

**图例**：✅ 已有 · △ 部分覆盖 · ❌ 本地无

## F.3 域覆盖汇总

| 域 | 覆盖率（粗估） | 主要缺口 |
|----|----------------|----------|
| Part 0 符号 AI / ML | **~5%** | 专家系统、PageRank、推荐 — 无现成 Git 图 |
| Part 1 深度学习 | **~25%** | AlexNet |
| Part 2 Transformer→GPT-3 | **~85%** | GPT-3 专图 |
| Part 3 ChatGPT→Agent | **~90%** | GPT-4 专图 |
| Part 4 2024—2026 | **~75%** | Skills、Harness、Sora 产品帧 |
| 附录 A 多模态生成 | **~40%** | 视频/语音/TTS · Sora 见 multimodal/README |
| 附录 B 企业语义 | **~30%** | Palantir 概念 SVG · 非官方白皮书 |

## F.4 增补素材（2026-06 已完成）

| 项 | 状态 | 路径 |
|----|------|------|
| Transformer | ✅ | `curated/static/ref/transformer.png`（Jalammar · `fetch-supplemental-assets.sh`） |
| MCP / A2A | ✅ | `protocols/mcp-medium-architecture.png`（[Shaw Talebi](https://medium.com/data-science-collective/model-context-protocol-mcp-explained-ef5c33c5fe05)）+ `a2a-plainenglish-overview.png`（[Piyush Agnihotri](https://ai.plainenglish.io/a2a-protocol-complete-overview-95b792cc24d6)） |
| CoT | ✅ | `cot-zero-shot-promptingguide.png` + `cot-mas-reagent-comparison.png` |
| GraphRAG | ✅ | `curated/protocols/graphrag-indexing.svg` |
| Palantir | △ | `enterprise/palantir-ontology-concept.svg`（概念示意 · 非官方原图） |
| Sora / 可灵 | ❌ | 版权 · 见 `multimodal/README-internal-only.md` |

完整页码映射见 [SLIDE-ASSET-MAP.md](./ppt/reference-assets/SLIDE-ASSET-MAP.md)。

---

# 附录 G · RLHF 读懂指南（给 Workshop 讲者）

> 读者若对 **Part 2 · 2022 RLHF** 条目仍觉抽象，读本附录即可。**不必先懂强化学习**。

## G.1 先分清三件事

| 概念 | 在干什么 | 常见误解 |
|------|----------|----------|
| **预训练 Pretrain** | 读海量文本，学「下一个词怎么接」 | ≠ 会聊天 |
| **SFT** | 用「指令 → 示范回答」教**对话格式** | ≠ 自动变安全 |
| **RLHF** | 用**人类偏好**再训一轮，让回答**更有用、更无害** | ≠ RAG；≠ 注入新知识 |

**一句话记忆**：预训练让模型**会写**；SFT 让模型**听指令**；RLHF 让模型**像 ChatGPT 那样说话**。

## G.2 RLHF 三步（对应 Part 2 正文）

```text
基座 LLM（如 GPT-3）
        │
        ▼
① SFT — 监督微调
   输入：「写一封请假邮件」→ 标注员写的好范例
   输出：模型学会「用户问什么，我就答什么」
        │
        ▼
② Reward Model — 奖励模型
   输入：同一问题下的多个回答 A/B/C
   人类排序：B > A > C
   输出：一个「打分器」—— 什么像好回答
        │
        ▼
③ RL（常用 PPO）— 强化学习微调
   模型生成回答 → 奖励模型打分 → 调高高分行为概率
   类比：训狗做对了给零食（不是抄标准答案，是优化「偏好」）
        │
        ▼
   InstructGPT / ChatGPT 体验
```

> **📷 对照图** · 见正文 **2022 · RLHF** 条目 · `rlhf-three-step-pipeline.jpg`（SFT → RM → PPO 三栏）· `rlhf-ppo-kl-loop.png`（Trained/Frozen LLM + KL + PPO 闭环）

## G.3 和 RAG、微调、RAI 怎么分？

| | **RLHF** | **RAG** | **LoRA 微调** | **RAI** |
|--|----------|---------|---------------|---------|
| 目的 | 行为对齐、语气与安全 | 接企业文档 | 适配领域任务 | 组织级治理 |
| 改什么 | 模型权重（对齐阶段） | 不改权重，改上下文 | 小适配器 | 流程、政策、审计 |
| 典型问题 | 「别教用户做坏事」 | 「价目表第 3 条是啥」 | 「按我司模板写报告」 | 「谁负责、如何问责」 |

## G.4 为何产业特别谈「无害 / 公平」？

2015 前后 **Google Photos** 等系统曾出现**错误图像标签**（如将黑人用户误标为 **Gorilla**），引发对**训练数据偏见**的广泛讨论。RLHF **不能根除**结构性偏见，但产品必须减少**明显有害输出**——因此 **Constitutional AI、红队、Guardrails、RAI** 仍并行存在。

## G.5 2023 后的简化：DPO / ORPO

完整 RLHF（Reward Model + PPO）**贵且难调**。**DPO** 等直接用「偏好对（好回答 vs 差回答）」优化，跳过单独奖励模型——思路仍是「按人类偏好改行为」，工程上更轻。讲 Workshop 时可说：**RLHF 是家族名；ChatGPT 时代的产品对齐，DPO 是常见实现之一。**

## G.6 讲者可用类比（90 秒版）

> 预训练像让一个人**读遍图书馆**——什么都能续写。  
> SFT 像**岗前话术培训**——客户问什么格式答什么。  
> RLHF 像**质检员打分 + 绩效挂钩**——哪些回答该多产出、哪些该少产出。  
> 它**不会**自动让模型知道你公司的 CRM 字段——那是 **RAG 或微调** 的事。

## G.7 Constitutional AI 与 RLHF：并行还是替代？

**不是二选一的技术宗教**——二者目标都是**对齐**（有用 + 无害），差别在**偏好信号从哪来、如何规模化**。

| | **RLHF** | **Constitutional AI（CAI）** |
|--|----------|------------------------------|
| 偏好来源 | **人类**标注员排序 | **宪法原则** + 模型 **AI 互评（RLAIF）** |
| 典型产品 | ChatGPT / GPT 系 | **Claude** 全系列 |
| 与 RLHF 关系 | 基线范式 | 论文从 **Helpful RLHF Model** 起步，**替换 RL 阶段的人类标注**，不是从零否定 RLHF |
| Workshop 一句话 | OpenAI：**人教偏好** | Anthropic：**原则 + AI 反馈教无害性** |

**90 秒类比**：RLHF 像请**真人评委**给每道菜打分；CAI 像先写一本**《厨房宪法》**，再让厨师**自评改菜**，并让同一套宪法指导**AI 评委**给两版回答排优劣——评委换成 AI，但「什么叫更好」仍由**成文原则**锚定。

**正文条目**：见 **2022-12-15 · Constitutional AI** 与 Figure 1（SL + RLAIF）。

---

# 附录 H · Agent 生态概念表（含 Sandbox）

> **用途**：Part 3–5 Agent 条目分散；本表供 Workshop **一页通览**与 **CONCEPT-COVERAGE §2.5** 对照。

## H.1 核心循环与能力

| 概念 | 缩写/全拼 | 一句话 | 年表 |
|------|-----------|--------|------|
| **ReAct** | Reason + Act | Thought → Action → Observation 交替 | 2022-10 |
| **Function Calling** | Tool / Function Calling | 模型**结构化**调外部 API | 2023-06 |
| **Agent** | AI Agent | 目标 + 状态 + **工具循环**（非单次 Chat） | 2023 |
| **Plan-and-Execute** | — | 先规划再执行，适合长任务 | 2023 |
| **Reflexion** | — | 自我批判后重试 | 2023 |

## H.2 执行与安全层

| 概念 | 缩写/全拼 | 一句话 | 年表 |
|------|-----------|--------|------|
| **Sandbox** | 沙箱 | **隔离环境**跑代码/命令，防污染宿主机 | 2023-07 Code Interpreter |
| **Harness** | Agent Harness | **投产外壳**：权限、HITL、审计、熔断、评测 | 2024 |
| **HITL** | Human-in-the-Loop | 关键步骤**人工批准**再执行 | Harness 子概念 |
| **Computer Use** | GUI Agent | **看屏点按**操作无 API 的遗留系统 | 2024 |

**关系**：`Agent 循环` → 需要 `Sandbox` 安全执行 → 上生产需要 `Harness` 管权限与审计。

## H.3 协议与编排

| 概念 | 缩写/全拼 | 一句话 | 年表 |
|------|-----------|--------|------|
| **MCP** | Model Context Protocol | Agent **连工具/数据**的标准插头 | 2024-11 |
| **A2A** | Agent-to-Agent Protocol | **跨边界** Agent 对等协作 · Agent Card 发现 · 有状态 Task | 2025-04 |
| **Skills** | — | 可复用**能力包**（Prompt + 工具 + 错误处理） | 2024 |
| **Multi-Agent** | 多智能体系统 | 多角色分工（查数/写稿/审核） | 2024 |

**关系**：`MCP` 连外部世界；`A2A` 连多个 Agent；`Multi-Agent` 是架构模式；`Skills` 是能力单元。

## H.4 框架与产品（备查）

| 类别 | 代表 |
|------|------|
| 编排框架 | LangGraph、CrewAI、AutoGen/AG2、Semantic Kernel |
| 低代码 | Dify、Coze、n8n + LLM 节点 |
| OpenAI 系 | Assistants API、Agents SDK、Swarm |
| Coding Agent | Claude Code、Cursor Agent、Devin 类 |
| 个人助理 | **OpenClaw**（渠道 Gateway）、**Hermes Agent**（记忆/技能复利） |
| 观测 | Langfuse、LangSmith、Phoenix |

## H.5 企业落地分层（与 Harness 一致）

| 层级 | 典型场景 | 需要 |
|------|----------|------|
| **L1** | 个人效率、写稿、查资料 | Prompt + 可选 RAG |
| **L2** | 部门助手、知识库 Bot | RAG + 权限 + 观测 |
| **L3** | 流程 Agent（建单、改 CRM） | **Harness + MCP + Sandbox + HITL** |

## H.6 Sandbox 常见实现（工程备查）

- **容器隔离**：Docker / gVisor / Firecracker
- **云沙箱 SaaS**：E2B、Modal、Daytona
- **Code Interpreter 类**：OpenAI、各云厂商「代码执行」工具
- **Coding Agent**：仓库内只读/可写范围 + 命令白名单

---

## 维护说明

- 新模型/协议：在对应 **年份** 下增补条目，并更新 **附录 C 对照表** 与 **附录 D 里程碑**（若达 ◆ 级）。
- **RLHF 讲稿**：优先 **附录 G**；**Agent/Sandbox 一页表**：**附录 H**。
- 与 [MODEL-ECOSYSTEM.md](./MODEL-ECOSYSTEM.md) 分工：本文件答 **何时/为何**；该文件答 **谁/多大/什么 SKU**。
- 截止：**2026-06**。
