# 参考素材库（本地克隆 + 精选副本）

> Workshop 外发前请核对各上游 **License** 与署名要求（见下表）。  
> **完整克隆**（含 openclaw，体积较大）：`../_vendor/reference-repos/`（**gitignore**）  
> **Deck 直接引用**（精选副本，体积小）：`curated/`

## 克隆仓库（维护者更新）

```bash
cd OntoAgent/docs/topics/ai-llm-workshop
bash ppt/scripts/sync-reference-repos.sh
bash ppt/scripts/sync-reference-assets.sh   # 从克隆库复制到 curated/
bash ppt/scripts/fetch-supplemental-assets.sh # Jalammar Transformer + 校验 SVG/CoT
```

## 上游来源与许可（摘要）

| 目录 | 上游 | 许可/说明 | 素材类型 |
|------|------|-----------|----------|
| `curated/llm-universe/` | [datawhalechina/llm-universe](https://github.com/datawhalechina/llm-universe) | 开源教程；遵循原仓库 LICENSE | PNG：RAG 流程、Embedding、开发流程、评估 |
| `curated/so-large-lm/` | [datawhalechina/so-large-lm](https://github.com/datawhalechina/so-large-lm) | 同上 | PNG：架构、MoE、Agent |
| `curated/hands-on-llm/` | [HandsOnLLM/Hands-On-Large-Language-Models](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models) | 书配套代码；**书中插图版权归 O'Reilly/作者** — 客户外发前请法务确认或改用自绘 | PNG：MoE、Quantization、Reasoning、Agent 等 bonus 图 |
| `curated/dive-into-llms/` | [Lordog/dive-into-llms](https://github.com/Lordog/dive-into-llms) | 公益教程；课件 PDF | PDF：Prompt、微调、RLHF、GUI Agent 等讲义 |
| `curated/openclaw/` | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 遵循上游 LICENSE | `openclaw-architecture-accucrazy.jpeg`（Deck P90）；`pixel-lobster.svg` 备 |
| `curated/static/ref/` | Transformer · DEV 封面 · MathWorks 原架构图 | [DEV](https://dev.to/evanlausier/transformers-explained-449b) · [MathWorks](https://blogs.mathworks.com/deep-learning/2024/10/31/transformer-models-from-hype-to-implementation/) · **外发请核对版权/署名** | `transformer-dev-explained.webp` · `transformer-mathworks-original-architecture.png` |
| `curated/static/ref/` | [Jay Alammar Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | 博客教育用途 · **外发请署名** | `transformer.png` · `transformer-self-attention.png`（备） |
| `curated/static/ref/` | [ChatGPT AI Hub](https://chatgptaihub.com/) · Coding Agent 架构 + 沙箱执行 | **外发请核对版权/署名** | `codex-ai-coding-agent-architecture.jpg` · `codex-sandboxed-code-execution.jpg`（Codex Deck 双图） |
| `curated/static/ref/` | Anthropic · Constitutional AI 论文 Figure 1 | 论文配图 · Workshop 内用 | `constitutional-ai-pipeline.png`（SL + RLAIF 两阶段） |
| `curated/static/ref/` | [AWS ML Blog](https://aws.amazon.com/blogs/machine-learning/) · RLHF 三步流水线示意 | **外发请核对版权/署名** | `rlhf-three-step-pipeline.jpg`（SFT → RM → PPO） |
| `curated/static/ref/` | RLHF PPO 闭环示意 · Trained/Frozen LLM + KL + RM | Workshop 内用 · **外发请核对版权/署名** | `rlhf-ppo-kl-loop.png`（PPO 更新权重闭环） |
| `curated/static/ref/` | [Prompting Guide](https://www.promptingguide.ai/) · Few-shot vs Zero-shot CoT | 教育用途 · **外发请核对版权/署名** | `cot-zero-shot-promptingguide.png`（CoT Deck 主图） |
| `curated/static/ref/` | CoT vs MAS vs ReAgent 演进示意 | LinkedIn 文章配图 · **外发请核对版权/署名** | `cot-mas-reagent-comparison.png` |
| `curated/static/ref/` | ReAct · Local Agent + MCP 工具映射示意 | Workshop 内用 · **外发请核对版权/署名** | `react-agent-mcp-local-tools.png`（LLM+Tools→Cypher MCP/Local Code） |
| `curated/static/ref/` | ReAct 循环动图 · Task→LLM→Tools→Environment | Substack CDN · **外发请核对版权/署名** | `react-task-llm-tools-loop.gif` |
| `curated/static/ref/` | Gemini · Google Workspace / Cloud 生态示意 | Google Cloud 宣传图 · **外发请核对版权/署名** | `gemini-google-ecosystem.png` |
| `curated/static/ref/` | Microsoft · M365 Copilot 官方 Hero | [Microsoft 365 Blog](https://www.microsoft.com/en-us/microsoft-365/blog/) · **外发请核对版权/署名** | `microsoft-copilot-m365-hero.jpg` |
| `curated/static/ref/` | [EDUCBA · What is Prompt Engineering](https://cdn.educba.com/academy/wp-content/uploads/2025/05/What-is-Prompt-Engineering.jpg) | 流程 + 四原则 · **外发请核对版权/署名** | `prompt-engineering-educba.jpg` |
| `curated/static/ref/` | Prompt Engineering 指南信息图 · Effective vs Pitfalls | 工作坊附图 · **外发请核对版权/署名** | `prompt-engineering-guide-infographic.png` |
| `curated/static/ref/` | [Zilliz · Harness Engineering for AI Agents](https://assets.zilliz.com/harness_engineering_ai_agents_4_2f4bc35890.png) | 三层栈 Prompt→Context→Harness · **外发请核对版权/署名** | `harness-engineering-three-tiers-zilliz.png` |
| `curated/static/ref/` | Harness Engineering · AI Brain → Reliable Software | 约束/反馈/验证/基础设施 · **外发请核对版权/署名** | `harness-engineering-ai-brain-pipeline.png` |
| `curated/static/ref/` | Context Engineering · Write/Select/Compress/Isolate 四操作 | [Webflow CDN](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbaaa8d3aab32815f859f4_image-4.png) · **外发请核对版权/署名** | `context-engineering-four-pillars.png` |
| `curated/static/ref/` | Context Engineering 演化时间线 · Mei et al. Survey Fig.2 | [Greyling Medium](https://cobusgreyling.medium.com/context-engineering-a34fd80ccc26) · [arXiv:2507.13334](https://arxiv.org/abs/2507.13334) · **外发请核对版权/署名** | `context-engineering-survey-evolution-timeline.png` |
| `curated/static/ref/` | T5 text-to-text · vs BERT/GPT · Deep (Learning) Focus / Substack | **外发请核对版权/署名** | `t5-text-to-text-transformer-substack.png`（2019 T5 Deck） |
| `curated/static/ref/` | OpenAI GPT 系列时间线（GPT-1→GPT-4） | Workshop 附图 · **外发请核对版权/署名** | `gpt-series-timeline-openai.png`（2018 GPT-1 Deck） |
| `curated/llm-universe/` | LLM 定义 · 技术演进总览 | [datawhalechina/llm-universe](https://github.com/datawhalechina/llm-universe) · **外发请核对版权/署名** | `C1-1-LLMs_0925_final.png` |
| `curated/static/ref/` | LLM 定义 · NLP vs LLM · AI⊃ML⊃DL 嵌套 | [GeeksforGeeks · NLP vs LLM](https://www.geeksforgeeks.org/nlp/nlp-vs-llm/) · **外发请核对版权/署名** | `nlp-vs-llm-geeksforgeeks.webp` |
| `curated/static/ref/` | LoRA · Full FT vs LoRA vs RAG 对比动图 | [Substack / DailyDoseofDS](https://substackcdn.com/image/fetch/$s_!igxz!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1b402882-3dc1-4d5b-ba11-7f4f6d40d888_914x1116.gif) · **外发请核对版权/署名** | `lora-full-ft-vs-lora-vs-rag.gif` |
| `curated/static/ref/` | CLIP · contrastive pre-train → zero-shot classifier | [OpenAI CLIP figure · Medium/miro](https://miro.medium.com/v2/resize:fit:3662/format:webp/1*tg7akErlMSyCLQxrMtQIYw.png) · **外发请核对版权/署名** | `clip-contrastive-zero-shot.png` |
| `curated/static/ref/` | ToT · IO/CoT/CoT-SC/ToT 四格对比 | [Learn Prompting · tot_cover.svg](https://learnprompting.org/docs/assets/advanced/advanced_covers/tot_cover.svg) · **外发请核对版权/署名** | `tot-io-cot-sc-tot-comparison.svg` |
| `curated/static/ref/` | ToT · Creative writing Plans + Votes | [Learn Prompting · tot_creative_writing.webp](https://learnprompting.org/docs/assets/advanced/tot_creative_writing.webp) · **外发请核对版权/署名** | `tot-creative-writing-plans-votes.webp` |
| `curated/static/ref/` | [Ollama blog](https://ollama.com/blog) · [Lucek.ai Agent Skills](https://lucek.ai/blogs/agent-skills) · [Ollama Hermes](https://ollama.com/blog) | **外发请核对版权/署名** | `claude-code-terminal.png` · `hermes-agent-terminal.png` · `agent-skills-standards.webp` |
| `curated/static/ref/` | [GeeksforGeeks · Support Vectors & Hyperplane](https://www.geeksforgeeks.org/machine-learning/support-vector-machine-algorithm/) | **外发请核对版权/署名** | `support-vectors-hyperplane-geeksforgeeks.webp`（1995 ML Deck · SVM 间隔超平面） |
| `curated/static/ref/` | [Diving into Genetics and Genomics · VAE diagram](https://divingintogeneticsandgenomics.com/) | **外发请核对版权/署名** | `vae-encoder-latent-decoder.png`（2013 VAE Deck · Encoder→潜分布→采样→Decoder） |
| `curated/static/ref/` | [DataHacker.rs · Random Forest](https://datahacker.rs/random-forest-algorithm/) | **外发请核对版权/署名** | `random-forest-majority-voting-datahacker.jpg`（1995 ML Deck · 多树 + 多数表决） |
| `curated/static/ref/` | Timeline Deck Part 0 外链归档 | **外发请核对各图版权/署名** | `dartmouth-1956-ai-founders.png` · `eliza-conversation.png`（[Wikipedia](https://en.wikipedia.org/wiki/ELIZA)）· `knowledge-graph-illustration.png`（[Zilliz](https://zilliz.com)）· `search-engine-browser.jpg`（[MDN](https://developer.mozilla.org/)） |
| `curated/static/ref/` | [Pinecone · ImageNet & AlexNet](https://www.pinecone.io/learn/series/image-search/imagenet/) · ML vs DL 信息图 · CNN 结构图 · 李飞飞肖像 | **外发请核对版权/署名** | `imagenet-wordnet-hierarchy.png` · `ml-vs-deep-learning.jpeg` · `cnn-architecture-convolution-pooling.png` · `fei-fei-li-portrait.jpg` |
| `curated/static/ref/` | Digital Twin · PTC 引擎孪生 · OpenText 概念图 | [PTC](https://www.ptc.com) · [OpenText](https://www.opentext.com) · **外发请核对版权/署名** | `digital-twin-ptc.jpg` · `digital-twin-opentext.png` |
| `curated/static/ref/` | AlphaGo vs Lee Se-dol 插画 | Medium · **外发请核对版权/署名** | `alphago-lee-sedol-medium.webp` |
| `curated/static/ref/` | Knowledge Distillation Teacher–Student | Medium · **外发请核对版权/署名** | `knowledge-distillation-teacher-student.webp` |
| `curated/static/ref/` | Seq2Seq Encoder-Decoder 示意 | Medium · **外发请核对版权/署名** | `seq2seq-encoder-decoder-medium.webp` |
| `curated/static/ref/` | RNN / LSTM 架构示意 | [Colah · Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) · 博客教育用途 · **外发请署名** | `rnn-unrolled-colah.png` · `lstm-chain-colah.png` |
| `curated/static/ref/` | GAN 训练示意（Generator vs Discriminator） | Workshop `images/GAN.png` · **外发请核对版权/署名** | `GAN.png` |
| `curated/static/ref/` | Diffusion Models · Forward / Reverse diffusion | [GeeksforGeeks](https://www.geeksforgeeks.org/deep-learning/diffusion-models-deep-learning/) · **外发请核对版权/署名** | `diffusion-model-geeksforgeeks.webp` |
| `curated/static/ref/` | Agentic RAG 流程动图 | Medium CDN · **外发请核对版权/署名** | `rag-agentic-medium.webp`（GIF） |
| `curated/static/ref/` | Data Fabric Architecture | 产业架构示意 · **外发请核对版权/署名** | `data-fabric-architecture.png` |
| `curated/static/ref/` | Informatica Intelligent Data Fabric | [Informatica ref arch PDF](https://www.informatica.com/content/dam/informatica-com/en/collateral/reference-architecture/intelligent-data-fabric_reference-architecture_4324en.pdf) · **外发请核对版权/署名** | `data-fabric-informatica-idmc.png` |
| `curated/static/ref/` | NVIDIA CUDA 信息图 · Word Embeddings 演进图 | Medium · **外发请核对版权/署名** | `cuda-nvidia-ai-revolution.webp` · `word-embeddings-evolution-medium.png`（[lmpo · Evolution of Word Embeddings](https://medium.com/@lmpo/the-evolution-of-word-embeddings-da81552e9c92)） |
| `curated/static/ref/` | 自绘 CUDA 架构示意（备） | 自绘 | `cuda-host-gpu-architecture.svg` · `nvidia-logo.svg` |
| `curated/static/ref/` | [System Design Handbook — What Is an Expert System](https://www.systemdesignhandbook.com/) | 站内教育图 · **外发请核对版权/署名** | JPEG：`expert-system-what-is.jpeg`（1976 Deck 右栏） |
| `curated/protocols/` | MCP / A2A / GraphRAG 规范 + Medium 科普 | **`mcp-medium-architecture.png`**（[Shaw Talebi](https://medium.com/data-science-collective/model-context-protocol-mcp-explained-ef5c33c5fe05)）· **`a2a-plainenglish-overview.png`**（[Piyush Agnihotri](https://ai.plainenglish.io/a2a-protocol-complete-overview-95b792cc24d6) · 外发请署名）+ `anthropic-mcp-intro-hero.png` 等 |
| `curated/protocols/` | [W3C OWL 2 Overview](https://www.w3.org/TR/owl2-overview/) | W3C 标准图 · 外发请署名 | `owl2-structure-w3c.png` |
| `curated/enterprise/` | [Palantir Foundry Architecture](https://www.palantir.com/docs/foundry/architecture-center/ontology-system/) | Palantir 官方文档图 · **外发请核对版权/署名** | `palantir-ontology-system.png` · `palantir-ontology-system-zoom.png` |
| `curated/enterprise/` | 概念示意（非厂商原图） | 自绘 | `palantir-ontology-concept.svg`（备） |
| `curated/multimodal/` | Sora / 可灵 等 | **未下载产品帧** · 见 README-internal-only.md | 仅内部备料说明 |
| `_vendor/.../mlabonne/llm-course` | 路线图文字 | Apache-2.0 | README 链接为主，几乎无图 |
| `_vendor/.../dive-into-llms`（全文） | 全 repo | 讲义 PDF 全量 | `documents/chapter*/` |

**动图/交互**：Jay Alammar 博文图已归档至 `curated/static/ref/transformer.png`（运行 `fetch-supplemental-assets.sh` 更新）。

## 在 Web Deck 中引用

构建时可将图片复制到 `ppt/static/ref/` 或在 `SlideSpec.extra_html` 中：

```html
<img src="static/ref/C1-2-RAG.png" alt="RAG 四阶段" style="max-height:42vh;width:auto"/>
```

路径规范与映射表：**[SLIDE-ASSET-MAP.md](./SLIDE-ASSET-MAP.md)**。

## 表述摘录

准确措辞优先从克隆库 Markdown 摘录：

| 主题 | 文件路径（相对 `reference-repos/`） |
|------|-------------------------------------|
| LLM 定义、Scaling、GPT 史 | `llm-universe/docs/C1/C1.md` §1.1 |
| RAG 动机与四阶段 | `llm-universe/docs/C1/C1.md` §1.2 |
| Embedding / 切分 | `llm-universe/docs/C3/C3.md` |
| RAG 评估 | `llm-universe/docs/C5/C5.md` |
| 知识库架构 | `llm-universe/docs/C6/案例1：个人知识库助手.md` |
| 理论深化 | `so-large-lm/docs/content/ch*.md` |

`WORKSHOP-DECK-COPY.md` 改写时应对照上述章节，避免口语与定义漂移。
