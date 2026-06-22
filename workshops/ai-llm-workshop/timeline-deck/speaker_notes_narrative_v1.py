#!/usr/bin/env python3
"""Narrative speaker notes v1 — 90-min story arc, EN/ZH sentence pairs.

Apply: python3 speaker_notes_narrative_v1.py
Updates notes in epochs-data.json (does not touch other fields).
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EPOCHS = ROOT / "epochs-data.json"


def esc(s: str) -> str:
    return html.escape(s or "", quote=False)


def pair(en: str, zh: str) -> str:
    return (
        f'<p><span class="notes-en">{en}</span><br>'
        f'<span class="notes-zh">{zh}</span></p>'
    )


def bridge(en: str, zh: str) -> str:
    return (
        f'<p class="notes-bridge"><span class="notes-en"><em>Next →</em> {en}</span><br>'
        f'<span class="notes-zh"><em>下一格 →</em> {zh}</span></p>'
    )


def note(timing: str, *lines: tuple[str, str], next_: tuple[str, str] | None = None) -> str:
    parts = [f'<p class="notes-timing"><strong>{timing}</strong></p>']
    parts.extend(pair(en, zh) for en, zh in lines)
    if next_:
        parts.append(bridge(next_[0], next_[1]))
    return "".join(parts)


# ── Hand-crafted narrative (id → notes HTML) ───────────────────────────────
# Milestones ◆: ~1 min · ref ·: ~25 sec · core anchors: ~2.5 min

NARRATIVE: dict[str, str] = {}

# Cover — open the 90-minute arc
NARRATIVE["cover"] = note(
    "~1 min · Opening",
    (
        "Welcome. In the next ninety minutes, we will follow <strong>one river of ideas</strong>—from "
        "1956 to 2026—and see why each concept appeared when it did.",
        "欢迎。接下来九十分钟，我们沿着<strong>一条概念时间河</strong>，从 1956 走到 2026，看每个想法为什么在那个时候出现。",
    ),
    (
        "The story has a simple spine: <strong>rules → data → scale → agents</strong>. "
        "Along the way, structure and vectors learn to work together.",
        "主线很简单：<strong>规则 → 数据 → 规模 → Agent</strong>；结构化知识与向量检索也会一路并存。",
    ),
    (
        "Diamond milestones get a few minutes; other slides we pass quickly—just enough to keep the thread.",
        "◆ 里程碑多讲几句；其它页快速带过，只为把故事串起来。",
    ),
    (
        "Scroll the dial on the left, or use the wheel. Press <strong>S</strong> for presenter view with these scripts.",
        "左侧表盘或滚轮翻页；按 <strong>S</strong> 打开讲者视图看这份逐字稿。",
    ),
    next_=(
        "1956 — when the field got its name: <strong>Artificial Intelligence</strong>.",
        "1956 年——领域被正式命名：<strong>人工智能</strong>。",
    ),
)

NARRATIVE["artificial-intelligence"] = note(
    "~1.5 min · ◆ Act 1 begins",
    (
        "In 1956, a summer workshop at Dartmouth gave our field its name: <strong>Artificial Intelligence</strong>.",
        "1956 年，Dartmouth 夏季研讨会给这个领域起了名字：<strong>人工智能</strong>。",
    ),
    (
        "The bet was bold: if we write down the rules of reasoning, a computer can follow them—like logic on a machine.",
        "当时的赌注很大：把推理写成规则，计算机就能照着走——像机器上的逻辑。",
    ),
    (
        "This is <strong>symbolic AI</strong>: explicit rules, not learning from data—at least not yet.",
        "这就是<strong>符号主义 AI</strong>：显式规则，还不是从数据里学——至少当时还不是。",
    ),
    (
        "Post-war computers were finally fast enough to try. McCarthy, Minsky, Shannon and others asked: can machines think?",
        "战后计算机总算够快了。McCarthy、Minsky、Shannon 等人开始问：机器能思考吗？",
    ),
    (
        "Point at the founders photo—this is where the seventy-year journey starts.",
        "指一下先驱合影——七十年的故事从这里开始。",
    ),
    next_=(
        "Ten years later, ELIZA shows how easily we trust a chat script.",
        "十年后，ELIZA 告诉我们：人多么容易相信一段对话脚本。",
    ),
)

NARRATIVE["eliza"] = note(
    "~25 sec",
    (
        "1966: MIT's <strong>ELIZA</strong> matched patterns—it did not understand you, but users felt heard.",
        "1966 年：MIT 的 <strong>ELIZA</strong> 只做模式匹配——并不真懂你在说什么，但用户觉得被听懂了。",
    ),
    (
        "We call that the <strong>ELIZA effect</strong>. It still matters when we demo ChatGPT today.",
        "这叫 <strong>ELIZA 效应</strong>。今天演示 ChatGPT 时，它依然值得警惕。",
    ),
    next_=(
        "1976 — rules enter medicine: <strong>Expert Systems</strong> and MYCIN.",
        "1976 年——规则走进医学：<strong>专家系统</strong>与 MYCIN。",
    ),
)

NARRATIVE["expert-system"] = note(
    "~1.5 min · ◆ Rules that explain themselves",
    (
        "Expert systems took the 1956 dream into narrow domains—like an infectious-disease checklist in software.",
        "专家系统把 1956 年的梦想落进窄域场景——像把感染科用药 checklist 写进软件。",
    ),
    (
        "The headline pattern is <strong>Expert System</strong>; <strong>MYCIN</strong> at Stanford is the famous case—not the concept itself.",
        "主概念是<strong>专家系统</strong>；斯坦福 <strong>MYCIN</strong> 是著名案例，不是概念本身。",
    ),
    (
        "Therapy became IF-THEN rules. Every step could be traced—unlike a black-box score.",
        "用药逻辑写成 IF-THEN 规则。每一步都能追溯——不像黑盒分数说不清为什么。",
    ),
    (
        "Knowledge base and inference engine were kept separate—what you know vs how you reason.",
        "知识库和推理机分开——「记什么」和「怎么推」分开维护。",
    ),
    (
        "The wall came later: rule bases exploded, maintenance broke, and the first <strong>AI winter</strong> followed.",
        "后来的墙是：规则库膨胀、维护崩溃，第一次 <strong>AI 冬天</strong> 随之而来。",
    ),
    (
        "Today, rules and LLMs coexist—auditable logic still matters in regulated work.",
        "今天，规则和 LLM 并存——在强监管场景里，可审计的逻辑依然重要。",
    ),
    next_=(
        "1995 — we need more than keywords: <strong>Knowledge Graphs</strong>.",
        "1995 年——光有关键词不够：<strong>知识图谱</strong>。",
    ),
)

NARRATIVE["knowledge-graph"] = note(
    "~1 min · ◆ Structure on the graph",
    (
        "A knowledge graph maps <strong>entities and relations</strong>—who is customer of whom—not just similar text chunks.",
        "知识图谱记录<strong>实体和关系</strong>——谁是谁的客户——不只是相似的文本片段。",
    ),
    (
        "Nodes, edges, labels; RDF triples: Subject · Predicate · Object.",
        "节点、边、标签；RDF 三元组：主语 · 谓语 · 宾语。",
    ),
    (
        "Keyword search could not disambiguate Apple the company from apple the fruit, or walk a business chain reliably.",
        "关键词搜不出 Apple 公司还是 apple 水果，也没法稳定地沿业务链往下走。",
    ),
    (
        "Google popularized the term in 2012; Wikidata shows how big open graphs can grow.",
        "Google 在 2012 年让这个词出圈；Wikidata 展示了开放图谱能长多大。",
    ),
    (
        "This thread returns later with RAG and GraphRAG—structure plus language models.",
        "这条线在后面的 RAG、GraphRAG 还会回来——结构加大模型。",
    ),
    next_=(
        "Same year, another path opens: learn patterns from data—<strong>Machine Learning</strong>.",
        "同一年，另一条路打开：从数据里学模式——<strong>机器学习</strong>。",
    ),
)

NARRATIVE["machine-learning"] = note(
    "~50 sec",
    (
        "When hand-written rules stopped scaling, <strong>machine learning</strong> became the default: features plus models.",
        "手写规则撑不住之后，<strong>机器学习</strong>成了默认路线：特征加模型。",
    ),
    (
        "Point at the diagram: <strong>support vectors</strong> anchor the boundary; the <strong>hyperplane</strong> separates classes with maximum margin—classic SVM intuition.",
        "指右图：<strong>支持向量</strong>锚定边界；<strong>超平面</strong>以最大间隔分开两类——SVM 的经典直觉。",
    ),
    (
        "Scroll to the second figure: a <strong>random forest</strong> trains many decision trees; <strong>majority voting</strong> picks the final class—ensemble beats one fragile tree.",
        "看第二张图：<strong>随机森林</strong>训练多棵决策树；<strong>多数表决</strong>定最终类别——集成比单棵树更稳。",
    ),
    (
        "Same era pattern—features plus model—but now we stack models, not hand-written rules.",
        "同一时代套路——特征加模型——只是从手写规则变成堆模型。",
    ),
    next_=(
        "1998 — the web explodes; <strong>search ranking</strong> is the first mass-scale 'smart' backend.",
        "1998 年——互联网爆发；<strong>搜索排序</strong>是第一个大规模「聪明」后台。",
    ),
)

NARRATIVE["web-search"] = note(
    "~25 sec",
    (
        "Billions of pages needed order. <strong>PageRank-style</strong> signals made search feel intelligent before chatbots.",
        "数十亿网页需要排序。<strong>PageRank 类</strong>信号让搜索在聊天机器人之前就显得「很聪明」。",
    ),
    (
        "Users met AI as search long before they met AI as conversation.",
        "用户先以搜索认识 AI，很久以后才以对话认识 AI。",
    ),
    next_=(
        "2003 — enterprise ontology in production: <strong>Palantir</strong>.",
        "2003 年——企业本体落地生产：<strong>Palantir</strong>。",
    ),
)

NARRATIVE["palantir"] = note(
    "~1 min · ◆ Ontology in the enterprise",
    (
        "Palantir sits our structure thread in the enterprise: <strong>Object · Link · Action</strong> with governance.",
        "Palantir 把结构线放进企业：<strong>对象 · 链接 · 动作</strong>，而且要有治理。",
    ),
    (
        "Not document RAG alone—typed objects agents can read and write back safely.",
        "不只是文档 RAG——而是 Agent 能安全读写的类型化对象。",
    ),
    (
        "Gotham to Foundry to Ontology to AIP—the same arc many teams now rebuild with LLMs.",
        "Gotham → Foundry → Ontology → AIP——很多团队今天用 LLM 重建的正是这条弧。",
    ),
    next_=(
        "2004 — the W3C standardizes semantics: <strong>OWL</strong>.",
        "2004 年——W3C 把语义标准化：<strong>OWL</strong>。",
    ),
)

NARRATIVE["owl-web-ontology-language"] = note(
    "~1 min · ◆ Typed semantics",
    (
        "<strong>OWL</strong> is an engineering standard—classes and constraints teams can share across systems.",
        "<strong>OWL</strong> 是工程标准——团队能在系统之间共享的类和约束。",
    ),
    (
        "Three CRMs, three meanings of 'Customer'—OWL aligns the schema before agents write back.",
        "三套 CRM、三种「客户」含义——OWL 在 Agent 回写之前先把 schema 对齐。",
    ),
    (
        "TBox schema complements ABox instances—the type layer on top of the graph.",
        "TBox 模式层 complement ABox 实例层——图上的类型层。",
    ),
    next_=(
        "2005 — feeds decide what you see: <strong>Recommendation</strong>.",
        "2005 年——信息流决定你看到什么：<strong>推荐系统</strong>。",
    ),
)

NARRATIVE["recommendation"] = note(
    "~25 sec",
    (
        "The app shows videos; the <strong>engine</strong> decides reality—CTR, ranking, personalization.",
        "界面是视频；<strong>引擎</strong>决定现实——点击率、排序、个性化。",
    ),
    (
        "Social graph vs interest graph—the same loop later appears in LLM product feeds.",
        "关注图 vs 兴趣图——后来 LLM 产品信息流是同一套逻辑。",
    ),
    next_=(
        "2007 — GPUs become programmable: <strong>CUDA</strong> unlocks deep learning.",
        "2007 年——GPU 可编程了：<strong>CUDA</strong> 打开深度学习。",
    ),
)

NARRATIVE["cuda"] = note(
    "~1 min · ◆ The compute leg",
    (
        "Before CUDA, GPUs drew pixels. Researchers hacked shaders for general compute.",
        "CUDA 之前，GPU 主要画图。研究者靠 shader 变通做通用计算。",
    ),
    (
        "CUDA gave a normal <strong>C/C++ model</strong> for GPU programming—this is the compute leg of the deep-learning triad.",
        "CUDA 提供正常的 <strong>C/C++ 编程模型</strong>——这是深度学习三角里的算力那一腿。",
    ),
    (
        "Data plus compute plus model—CUDA meets ImageNet meets AlexNet in 2012.",
        "数据加算力加模型——2012 年 CUDA 遇上 ImageNet 再遇上 AlexNet。",
    ),
    next_=(
        "2009 — the dataset that made it practical: <strong>ImageNet</strong>.",
        "2009 年——让这一切可行的数据集：<strong>ImageNet</strong>。",
    ),
)

NARRATIVE["imagenet"] = note(
    "~1 min · ◆ The data leg",
    (
        "In 2006, vision researchers chased better models. Fei-Fei Li argued the missing piece was <strong>diverse, large-scale data</strong>.",
        "2006 年，视觉圈拼模型。李飞飞认为缺的是<strong>多样、大规模的数据</strong>。",
    ),
    (
        "WordNet ontology plus crowdsourced labels became a shared benchmark.",
        "WordNet 本体加众包标注，变成共享 benchmark。",
    ),
    (
        "No ImageNet, no AlexNet—say that clearly; this is the data leg of the triad.",
        "没有 ImageNet 就没有 AlexNet——把这句话说清楚；这是三角里的数据那一腿。",
    ),
    next_=(
        "September 2012 — the world notices: <strong>Deep Learning</strong> and AlexNet.",
        "2012 年 9 月——世界注意到了：<strong>深度学习</strong>与 AlexNet。",
    ),
)

NARRATIVE["deep-learning"] = note(
    "~1.5 min · ◆ The turning point",
    (
        "September 30, 2012: AlexNet wins ImageNet by <strong>9.8 points</strong>—the first widely acknowledged deep-learning breakthrough.",
        "2012 年 9 月 30 日：AlexNet 在 ImageNet 领先 <strong>9.8</strong> 个百分点——深度学习第一次被世界认真看待。",
    ),
    (
        "ImageNet data, CUDA GPUs, deep CNN—three pieces landed at once.",
        "ImageNet 数据、CUDA GPU、深层 CNN——三要素同时到位。",
    ),
    (
        "Hand-crafted features ended; the network learned edges, shapes, concepts by itself.",
        "手工特征时代结束；网络自己学边缘、形状、概念。",
    ),
    (
        "From here the story accelerates—representations, sequences, then one architecture changes language.",
        "从这里故事加速——表示、序列，然后一个架构改变语言。",
    ),
    next_=(
        "2013 — VAE: compress images into a latent map before generation scales.",
        "2013 年——VAE：在生成规模化之前，先把图像压进潜空间地图。",
    ),
)

NARRATIVE["vae"] = note(
    "~2 min · ◆ VAE = Variational Autoencoder",
    (
        "Full name on screen: <strong>VAE — Variational Autoencoder</strong>. Plain talk: not Fourier, not classic denoise.",
        "屏幕全拼：<strong>VAE — Variational Autoencoder</strong>。白话说：不是傅立叶，也不是传统降噪。",
    ),
    (
        "<strong>Fourier / FFT</strong> uses fixed math—split signal into frequencies, filter noise by hand. It does not learn what a cat or digit '2' should look like.",
        "<strong>傅立叶 / FFT</strong> 用固定公式——拆成频率、手工滤波；它不知道猫或数字「2」应该长什么样。",
    ),
    (
        "A <strong>VAE</strong> learns from data: Encoder → a <strong>cloud</strong> in latent space → sample a point → Decoder <strong>redraws</strong> the image (often slightly soft).",
        "<strong>VAE</strong> 从数据里学：编码器 → 潜空间里一片<strong>云</strong> → 采一个点 → 解码器<strong>重画</strong>（常略糊）。",
    ),
    (
        "Classic denoise cleans <strong>this</strong> noisy photo. VAE learns a <strong>neighborhood on a map</strong>—pick another point in the 'digit 2' area and you can draw a new 2.",
        "传统降噪是洗<strong>这一张</strong>脏图。VAE 学的是<strong>地图上的街区</strong>——在「2 号街区」再采点，能画新的 2。",
    ),
    (
        "Why it matters: <strong>Stable Diffusion</strong> runs diffusion in this smaller <strong>latent</strong> space—not on every pixel. Point at the diagram left → right.",
        "为什么重要：<strong>Stable Diffusion</strong> 在这个更小的 <strong>latent</strong> 空间里扩散——不对每个像素。指着图从左到右讲。",
    ),
    next_=(
        "2013 — words become vectors: <strong>Word2Vec</strong>.",
        "2013 年——词变成向量：<strong>Word2Vec</strong>。",
    ),
)

NARRATIVE["word2vec"] = note(
    "~1 min · ◆ Language as geometry",
    (
        "<strong>Word2Vec</strong> showed that meaning lives in geometry—king minus man plus woman equals queen.",
        "<strong>Word2Vec</strong> 说明意义可以活在几何里——king 减 man 加 woman 约等于 queen。",
    ),
    (
        "Static embeddings were a big step, but sentences need order—enter RNNs.",
        "静态词向量是大步，但句子需要顺序——RNN 登场。",
    ),
    next_=(
        "2013 — models that read sequences: <strong>RNN / LSTM</strong>.",
        "2013 年——读序列的模型：<strong>RNN / LSTM</strong>。",
    ),
)

NARRATIVE["rnn"] = note(
    "~1 min · ◆ Sequence memory",
    (
        "RNNs and LSTMs read text step by step and carry context—NLP finally had memory.",
        "RNN 和 LSTM 逐步读文本并携带上下文——NLP 终于有了记忆。",
    ),
    (
        "But they were hard to parallelize and still forgot long context.",
        "但它们难并行，长上下文还是会忘。",
    ),
    (
        "GANs and Seq2Seq push generation forward—we pass those quickly on the dial.",
        "GAN 和 Seq2Seq 推动生成——表盘上我们快速带过。",
    ),
    next_=(
        "2016 — AI beats the world champion: <strong>AlphaGo</strong>.",
        "2016 年——AI 击败世界冠军：<strong>AlphaGo</strong>。",
    ),
)

NARRATIVE["gan"] = note(
    "~20 sec",
    (
        "<strong>GANs</strong> pit generator against discriminator—realistic fakes without explicit density models.",
        "<strong>GAN</strong> 让生成器和判别器对抗——不用显式密度模型也能造逼真假图。",
    ),
    next_=("Seq2Seq — encoder-decoder for translation (quick).", "Seq2Seq——编码解码做翻译（快速）。"),
)

NARRATIVE["sequence-to-sequence"] = note(
    "~20 sec",
    (
        "<strong>Seq2Seq</strong> maps one sequence to another—machine translation's workhorse before Transformers.",
        "<strong>Seq2Seq</strong> 把一个序列映射到另一个——Transformer 之前翻译的主力。",
    ),
    next_=("2015 — smaller models from big teachers: Knowledge Distillation.", "2015 年——大模型教小模型：知识蒸馏。"),
)

NARRATIVE["knowledge-distillation"] = note(
    "~25 sec",
    (
        "<strong>Distillation</strong> transfers knowledge from a large teacher to a smaller student—efficiency before LoRA.",
        "<strong>蒸馏</strong>把大教师模型的知识传给小学生模型——LoRA 之前的效率路线。",
    ),
    next_=("2016 — AlphaGo.", "2016 年——AlphaGo。"),
)

NARRATIVE["alphago"] = note(
    "~1 min · ◆ AI in the public eye",
    (
        "March 2016: <strong>AlphaGo</strong> beats Lee Sedol—millions watched AI win at a game thought untouchable.",
        "2016 年 3 月：<strong>AlphaGo</strong> 击败李世石——数百万人看着 AI 赢下被认为不可战胜的棋类。",
    ),
    (
        "Deep networks plus search plus reinforcement learning—AI became a headline, not a lab curiosity.",
        "深度网络加搜索加强化学习——AI 上了头条，而不只是实验室好奇。",
    ),
    next_=(
        "2017 — two Junes: Digital Twin (brief), then the paper that rewired NLP: <strong>Transformer</strong>.",
        "2017 年——两个六月：数字孪生（略过），然后改写 NLP 的论文：<strong>Transformer</strong>。",
    ),
)

NARRATIVE["digital-twin"] = note(
    "~20 sec",
    (
        "A <strong>digital twin</strong> mirrors a physical asset in software—IoT plus simulation for operations.",
        "<strong>数字孪生</strong>在软件里镜像物理资产——物联网加仿真做运营。",
    ),
    next_=("2017 — Attention is all you need: <strong>Transformer</strong>.", "2017 年——Attention is all you need：<strong>Transformer</strong>。"),
)

NARRATIVE["transformer"] = note(
    "~1 min · ◆ The architecture shift",
    (
        "June 2017: <strong>Attention Is All You Need</strong>—parallel attention replaces slow recurrence for language.",
        "2017 年 6 月：<strong>Attention Is All You Need</strong>——并行注意力取代缓慢的循环结构处理语言。",
    ),
    (
        "Self-attention lets every token see every other token—train faster, scale bigger.",
        "自注意力让每个 token 看见其它 token——训练更快，规模更大。",
    ),
    (
        "Encoder-decoder for translation; later, decoder-only stacks become GPT; encoder-only becomes BERT.",
        "编码器-解码器做翻译；后来纯解码器栈变成 GPT，纯编码器变成 BERT。",
    ),
    (
        "Everything after 2017 in language models is, in some sense, a Transformer variant.",
        "2017 年之后语言模型的一切，某种意义上都是 Transformer 变体。",
    ),
    (
        "We now fast-forward through BERT, GPT-1, T5—stepping stones to scale.",
        "接下来快速经过 BERT、GPT-1、T5——通向规模的垫脚石。",
    ),
    next_=("2018 — BERT reads both directions (quick).", "2018 年——BERT 双向阅读（快速）。"),
)

# ── 2018–2020 bridge to LLM era ───────────────────────────────────────────

def _brief(ep_id: str, en_lines: list[str], zh_lines: list[str], nxt: tuple[str, str]) -> str:
    pairs = list(zip(en_lines, zh_lines))
    return note("~25 sec", *pairs, next_=nxt)


NARRATIVE["bert"] = _brief(
    "bert",
    ["<strong>BERT</strong> pre-trains bidirectional context—great for understanding, not generation."],
    ["<strong>BERT</strong> 预训练双向上下文——理解强，生成弱。"],
    ("GPT-1 — generative pre-training begins.", "GPT-1——生成式预训练开始。"),
)
NARRATIVE["gpt-1"] = note(
    "~1 min · ◆ GPT = Generative Pre-trained Transformer",
    (
        "Full name: <strong>GPT — Generative Pre-trained Transformer</strong>. Point at the timeline—<strong>Jun 11, 2018</strong> is the first dot on the GPT roadmap.",
        "全拼：<strong>GPT — Generative Pre-trained Transformer</strong>。指着时间线——<strong>2018 年 6 月 11 日</strong>是 GPT 路线图第一个圆点。",
    ),
    (
        "Unlike BERT (read both ways), GPT-1 is <strong>decoder-only</strong>: train on lots of text to predict the <strong>next token</strong>—like advanced autocomplete.",
        "不像 BERT 双向读，GPT-1 是<strong>纯 Decoder</strong>：在大文本上练<strong>预测下一个 token</strong>——像高级自动补全。",
    ),
    (
        "Recipe in 2018: <strong>unsupervised pre-train</strong>, then <strong>fine-tune</strong> on your task. Small by today's standards—but it started the OpenAI line you see on the chart.",
        "2018 年配方：<strong>无监督预训练</strong>，再对任务<strong>微调</strong>。按今天标准很小——但开启了图上这条 OpenAI 主线。",
    ),
    (
        "Don't read every later milestone now—just say: GPT-2 scales up, GPT-3/API, ChatGPT product, GPT-4—we will hit those slides later.",
        "别现在念完后面每个点——只说：GPT-2 放大、GPT-3/API、ChatGPT 产品、GPT-4——后面幻灯片会讲到。",
    ),
    next_=(
        "Responsible AI themes appear (RAI)—quick pass.",
        "负责任 AI 主题出现（RAI）——快速带过。",
    ),
)
NARRATIVE["rai"] = _brief(
    "rai",
    ["<strong>Responsible AI</strong>—fairness, safety, governance—enters product conversations early."],
    ["<strong>负责任 AI</strong>——公平、安全、治理——很早就进入产品讨论。"],
    ("T5 frames everything as text-to-text.", "T5 把一切都框成文本到文本。"),
)
NARRATIVE["t5"] = note(
    "~1.5 min · ◆ T5 = Text-to-Text Transfer Transformer",
    (
        "Read the green thesis first: <strong>one Transformer, one recipe</strong>—no swapping heads per task. That's why T5 still matters even though chat LLMs follow the GPT architecture.",
        "先读绿色论点：<strong>一个 Transformer、一套配方</strong>——不用每个任务换头。所以尽管聊天 LLM 走 GPT 架构，T5 仍然重要。",
    ),
    (
        "<strong>Why it matters</strong> (first row): GLUE/SQuAD each used custom output layers. T5 showed pretrain-once, fine-tune-as-strings for 80+ tasks.",
        "<strong>为何重要</strong>（第一行）：GLUE/SQuAD 各用不同输出层。T5 证明预训练一次、按字符串微调即可覆盖 80+ 任务。",
    ),
    (
        "<strong>T5 → Prompt</strong> (second row): task prefix <code>translate:</code> / <code>summarize:</code> <em>is</em> the instruction—no task-id. Modern prompting is the same trick in natural language.",
        "<strong>T5 → Prompt</strong>（第二行）：任务前缀 <code>translate:</code> / <code>summarize:</code> <em>就是</em>指令——没有 task-id。现代 Prompt 是同一招，只是用自然语言。",
    ),
    (
        "<strong>One model</strong> (third row): point at the figure—label <strong>not acceptable</strong>, score <strong>3.8</strong>, translation—all generated text. vs BERT heads; vs GPT continuation-only.",
        "<strong>一个模型</strong>（第三行）：指图——标签 <strong>not acceptable</strong>、分数 <strong>3.8</strong>、翻译——全是生成文本。对比 BERT 的分类头；对比 GPT 只能续写。",
    ),
    next_=(
        "2019 — Data Fabric connects siloed enterprise data.",
        "2019 年——Data Fabric 连接企业数据孤岛。",
    ),
)

NARRATIVE["data-fabric"] = note(
    "~1 min · ◆ Enterprise data mesh",
    (
        "<strong>Data Fabric</strong> weaves siloed sources into one logical layer—metadata, lineage, policy.",
        "<strong>Data Fabric</strong> 把孤岛数据源织成一层逻辑视图——元数据、血缘、策略。",
    ),
    (
        "Agents need governed data, not only prompts—this line meets Palantir and later RAG.",
        "Agent 需要受治理的数据，不只是 prompt——这条线和 Palantir、后来的 RAG 汇合。",
    ),
    next_=("GPT-2 shows scale scares people—release cautiously.", "GPT-2 展示规模让人害怕——发布要谨慎。"),
)

NARRATIVE["gpt-2"] = note(
    "~1 min · ◆ GPT-2 = Unsupervised Multitask Learners",
    (
        "Contrast with the <strong>GPT-1</strong> slide we saw: same <strong>decoder-only</strong> recipe, but OpenAI asks—what if we only <strong>scale</strong> params and data?",
        "对比前面的 <strong>GPT-1</strong>：同样是 <strong>纯 Decoder</strong> 配方，但 OpenAI 问——如果只<strong>放大</strong>参数和数据会怎样？",
    ),
    (
        "<strong>vs GPT-1</strong> (first row): ~117M → 1.5B; BooksCorpus → WebText. GPT-1 needed fine-tune per task; GPT-2 tests scale alone.",
        "<strong>对比 GPT-1</strong>（第一行）：~117M → 1.5B；BooksCorpus → WebText。GPT-1 要逐任务微调；GPT-2 只测放大。",
    ),
    (
        "<strong>Innovation</strong> (second row): <strong>zero-shot</strong>—no weight updates, just prompt + continue. Translation, QA, summarization emerge from one next-token objective.",
        "<strong>创新</strong>（第二行）：<strong>零样本</strong>——不改权重，提示 + 续写。翻译、QA、摘要从同一个 next-token 目标里「长」出来。",
    ),
    (
        "<strong>Why it mattered</strong> (third row): staged release over misuse fears—first mainstream AI safety debate. Point at the GPT series chart—this is the step before GPT-3.",
        "<strong>为何重要</strong>（第三行）：因滥用风险分期发布——第一次 mainstream AI 安全争论。指 GPT 系列图——这是 GPT-3 前的一步。",
    ),
    next_=(
        "2020 — Scaling Laws: bigger models, predictable gains.",
        "2020 年——Scaling Laws：更大模型，可预测收益。",
    ),
)

NARRATIVE["scaling-laws"] = note(
    "~1 min · ◆ Predictable scale",
    (
        "<strong>Scaling laws</strong> say loss improves smoothly with compute, data, and parameters—if you feed them.",
        "<strong>Scaling laws</strong> 说：算力、数据、参数上去，loss 平滑下降——前提是喂得够。",
    ),
    (
        "This gave labs a recipe: don't tweak forever—scale and measure.",
        "这给实验室一张配方：别 endless 调参——放大并测量。",
    ),
    next_=("April 2020 — the category name lands: <strong>LLM</strong>.", "2020 年 4 月——品类名字落地：<strong>LLM</strong>。"),
)

NARRATIVE["llm"] = note(
    "~1.5 min · ◆ Large Language Models",
    (
        "2020 names the category: <strong>Large Language Models</strong>—general-purpose text engines at scale.",
        "2020 年给品类命名：<strong>大语言模型</strong>——规模化通用文本引擎。",
    ),
    (
        "Pre-train on broad text, then adapt—one model, many tasks replaces the old one-task-one-model chimney.",
        "在大文本上预训练再适配——一个模型多种任务，取代旧的一任务一模型烟囱。",
    ),
    (
        "The thesis on screen is the contract for the next five years: scale, prompt, fine-tune, align.",
        "屏幕上的 thesis 是后五年的契约：规模、prompt、微调、对齐。",
    ),
    next_=("May 2020 — GPT-3: few-shot in context.", "2020 年 5 月——GPT-3：上下文里 few-shot。"),
)

NARRATIVE["gpt-3"] = note(
    "~1 min · ◆ Few-shot at scale",
    (
        "<strong>GPT-3</strong> showed examples in the prompt could steer behavior—no fine-tune required for many tasks.",
        "<strong>GPT-3</strong> 展示 prompt 里的例子就能引导行为——很多任务不必微调。",
    ),
    (
        "API access made LLMs a platform—developers plug in, products appear.",
        "API 让 LLM 成为平台——开发者接入，产品涌现。",
    ),
    next_=("Diffusion models — score-based generation (quick).", "扩散模型——基于分数的生成（快速）。"),
)

NARRATIVE["diffusion-models"] = note(
    "~1 min · ◆ Generative wave",
    (
        "<strong>Diffusion</strong> learns to denoise step by step—Stable Diffusion later brings open weights.",
        "<strong>扩散</strong> 逐步学去噪——后来 Stable Diffusion 带来开放权重。",
    ),
    (
        "Language and vision generative stacks now run in parallel in our story.",
        "语言与生成的视觉栈，在我们的故事里并行推进。",
    ),
    next_=("October 2020 — grounding models in facts: <strong>RAG</strong>.", "2020 年 10 月——把模型拴在事实上：<strong>RAG</strong>。"),
)

NARRATIVE["rag"] = note(
    "~1 min · ◆ Retrieve then generate",
    (
        "<strong>RAG</strong>: retrieve relevant documents, then generate—reduce hallucination, add fresh facts.",
        "<strong>RAG</strong>：先检索相关文档，再生成——减少幻觉，加入新事实。",
    ),
    (
        "Vectors meet enterprise knowledge—this bridge connects Word2Vec era to production agents.",
        "向量遇上企业知识——这座桥把 Word2Vec 时代连到生产级 Agent。",
    ),
    next_=("2021 — efficient adaptation: LoRA; multimodal: CLIP.", "2021 年——高效适配 LoRA；多模态 CLIP。"),
)

NARRATIVE["lora"] = note(
    "~1 min · ◆ Cheap fine-tunes",
    (
        "<strong>LoRA</strong> updates low-rank adapters—fine-tune big models without full weight copies.",
        "<strong>LoRA</strong> 更新低秩适配器——不用复制全量权重就能微调大模型。",
    ),
    (
        "Customization becomes affordable—important for enterprise and open models.",
        "定制变便宜——对企业和开源模型都很关键。",
    ),
    next_=("CLIP — images and text in one embedding space.", "CLIP——图像和文本进同一嵌入空间。"),
)

NARRATIVE["clip"] = note(
    "~1 min · ◆ Multimodal alignment",
    (
        "<strong>CLIP</strong> trains image and text encoders together—search and generate with shared semantics.",
        "<strong>CLIP</strong> 一起训练图像和文本编码器——用共享语义做检索和生成。",
    ),
    next_=("DALL·E and Switch Transformer — quick passes on the dial.", "DALL·E 与 Switch Transformer——表盘快速带过。"),
)

NARRATIVE["dall-e"] = _brief(
    "dall-e",
    ["<strong>DALL·E</strong> — text to images from GPT-style stacks."],
    ["<strong>DALL·E</strong>——GPT 式栈做文生图。"],
    ("Switch Transformer — sparse MoE for scale.", "Switch Transformer——稀疏 MoE 换规模。"),
)
NARRATIVE["switch-transformer"] = _brief(
    "switch-transformer",
    ["<strong>Switch Transformer</strong> routes tokens to expert layers—scale parameters, not every FLOP on every token."],
    ["<strong>Switch Transformer</strong> 把 token 路由到专家层——参数变大，不是每个 token 都算全量。"],
    ("July 2021 — Codex: code as a language.", "2021 年 7 月——Codex：代码也是一种语言。"),
)

NARRATIVE["codex"] = note(
    "~1.5 min · ◆ Code generation",
    (
        "<strong>Codex</strong> treats code like text—GitHub Copilot's engine shows LLMs pair-programming in IDEs.",
        "<strong>Codex</strong> 把代码当文本——GitHub Copilot 的引擎展示 LLM 在 IDE 里结对编程。",
    ),
    (
        "Software work becomes a dialogue—this foreshadows Claude Code and agent harnesses.",
        "软件工作变成对话——这预告 Claude Code 和 Agent harness。",
    ),
    next_=("2022 — align models to humans: RLHF.", "2022 年——让模型对齐人类：RLHF。"),
)

NARRATIVE["rlhf"] = note(
    "~1 min · ◆ Alignment loop",
    (
        "<strong>RLHF</strong> fine-tunes with human preferences—helpful, harmless, honest as product goals.",
        "<strong>RLHF</strong> 用人类偏好微调——有用、无害、诚实成为产品目标。",
    ),
    (
        "ChatGPT's polish comes from this loop—not raw pre-training alone.",
        "ChatGPT 的「 polish 」来自这个闭环——不只是裸预训练。",
    ),
    next_=("Chain-of-Thought — show your reasoning steps.", "Chain-of-Thought——展示推理步骤。"),
)

NARRATIVE["chain-of-thought"] = note(
    "~1 min · ◆ Think step by step",
    (
        "<strong>Chain-of-Thought</strong> prompts models to write intermediate steps—accuracy jumps on hard tasks.",
        "<strong>Chain-of-Thought</strong> 让模型写出中间步骤——难题准确率跳升。",
    ),
    (
        "Reasoning models later industrialize this idea—o1, R1, and friends.",
        "后来的推理模型把这条思路工业化——o1、R1 等。",
    ),
    next_=("DALL·E 2, Stable Diffusion, Whisper — quick generative/audio stops.", "DALL·E 2、Stable Diffusion、Whisper——生成/语音快速停留。"),
)

NARRATIVE["dall-e-2"] = _brief(
    "dall-e-2",
    ["<strong>DALL·E 2</strong> — higher fidelity text-to-image."],
    ["<strong>DALL·E 2</strong>——更高保真文生图。"],
    ("Stable Diffusion — open latent diffusion.", "Stable Diffusion——开放 latent 扩散。"),
)
NARRATIVE["stable-diffusion"] = note(
    "~1 min · ◆ Open diffusion",
    (
        "<strong>Stable Diffusion</strong> open-weights latent diffusion—creators run locally, ecosystems explode.",
        "<strong>Stable Diffusion</strong> 开放权重 latent 扩散——本地可跑，生态爆发。",
    ),
    next_=("Whisper — robust speech-to-text (quick).", "Whisper——稳健语音转文字（快速）。"),
)
NARRATIVE["whisper"] = _brief(
    "whisper",
    ["<strong>Whisper</strong> — robust open STT across accents and noise."],
    ["<strong>Whisper</strong>——跨口音噪声的开放语音识别。"],
    ("ReAct — reason and act in a loop.", "ReAct——推理与行动循环。"),
)

NARRATIVE["react"] = note(
    "~1 min · ◆ Tool loops",
    (
        "<strong>ReAct</strong> interleaves reasoning traces with actions—search, code, APIs in one loop.",
        "<strong>ReAct</strong> 把推理轨迹和动作交错——搜索、代码、API 在一个环里。",
    ),
    (
        "Agents are not magic—they are LLMs plus tools plus a control loop.",
        "Agent 不是魔法——是 LLM 加工具加控制循环。",
    ),
    next_=("November 2022 — the product the world felt: <strong>ChatGPT</strong>.", "2022 年 11 月——世界感受到的产品：<strong>ChatGPT</strong>。"),
)

NARRATIVE["chatgpt"] = note(
    "~1 min · ◆ The public LLM moment",
    (
        "November 2022: <strong>ChatGPT</strong>—chat UI, RLHF polish, hundred-million users in weeks.",
        "2022 年 11 月：<strong>ChatGPT</strong>——聊天界面、RLHF 打磨、几周内上亿用户。",
    ),
    (
        "AI left the lab and entered daily work—writing, coding, learning, support.",
        "AI 走出实验室，进入日常——写作、编程、学习、客服。",
    ),
    (
        "Everything after is 'how do we make this reliable, grounded, and agentic in the enterprise?'",
        "之后的一切都是：「怎么在企业里让它可靠、有依据、能当 Agent？」",
    ),
    next_=("Constitutional AI — principles in the loop (quick).", "Constitutional AI——原则进闭环（快速）。"),
)

NARRATIVE["constitutional-ai"] = note(
    "~1 min · ◆ Safer defaults",
    (
        "<strong>Constitutional AI</strong> trains models with written principles—safety without only human labels.",
        "<strong>Constitutional AI</strong> 用书面原则训练模型——不只靠人工标注做安全。",
    ),
    next_=("2023 — the agent wave begins; many product slides follow quickly.", "2023 年——Agent 浪潮开始；后面很多产品页快速带过。"),
)

# ── 2023 fast band + key stops ──────────────────────────────────────────────

NARRATIVE["agent-热潮"] = _brief(
    "agent-热潮",
    ["2023 headlines scream <strong>Agents</strong>—auto-GPT, plugins, 'AI employees'."],
    ["2023 年头条喊 <strong>Agent</strong>——Auto-GPT、插件、「AI 员工」。"],
    ("Claude 2, DPO, Perplexity — quick product passes.", "Claude 2、DPO、Perplexity——产品页快速带过。"),
)
NARRATIVE["claude-2"] = _brief("claude-2", ["<strong>Claude 2</strong> — longer context, safer assistant tier."], ["<strong>Claude 2</strong>——更长上下文、更安全助手档。"], ("DPO — preference optimization without full RL.", "DPO——不用完整 RL 做偏好优化。"))
NARRATIVE["dpo"] = _brief("dpo", ["<strong>DPO</strong> simplifies alignment vs classic RLHF pipelines."], ["<strong>DPO</strong> 比经典 RLHF 流水线更简单。"], ("Perplexity — search plus LLM answers.", "Perplexity——搜索加大模型回答。"))
NARRATIVE["perplexity"] = _brief("perplexity", ["<strong>Perplexity</strong> — citations-first 'answer engine'."], ["<strong>Perplexity</strong>——引用优先的「答案引擎」。"], ("Prompt Engineering — craft the interface.", "Prompt Engineering——设计接口。"))

NARRATIVE["prompt-engineering"] = note(
    "~1 min · ◆ The new UI",
    (
        "<strong>Prompt engineering</strong> is how teams steer models without retraining—system prompts, examples, guardrails.",
        "<strong>Prompt 工程</strong> 是不重训也能 steer 模型的方法——系统 prompt、示例、护栏。",
    ),
    next_=("RAG industrialization — from demo to pipeline.", "RAG 产业化——从 demo 到流水线。"),
)
NARRATIVE["rag-产业化"] = _brief(
    "rag-产业化",
    ["<strong>RAG</strong> moves from notebook to pipelines—chunking, eval, rerank, observability."],
    ["<strong>RAG</strong> 从 notebook 进流水线——切分、评测、重排、可观测。"],
    ("Tree of Thoughts — search over reasoning branches.", "Tree of Thoughts——在推理分支上搜索。"),
)
NARRATIVE["tree-of-thoughts"] = note(
    "~1 min · ◆ Search over thoughts",
    (
        "<strong>Tree of Thoughts</strong> explores multiple reasoning paths—branch, score, prune.",
        "<strong>Tree of Thoughts</strong> 探索多条推理路径——分支、打分、剪枝。",
    ),
    next_=("China LLM wave, hallucination, Llama — quick regional/open passes.", "中国大模型元年、幻觉、Llama——区域/开源快速带过。"),
)
NARRATIVE["中国大模型元年"] = note(
    "~1 min · ◆ China LLM Wave (2023)",
    (
        "Point at the <strong>panorama</strong> (left): three layers—closed-source on top, open weights in the middle, industry models at the bottom. This is what '100+ models' looks like.",
        "指左侧<strong>全景图</strong>：三层——上层闭源、中层开源权重、下层行业模型。这就是「100+ 大模型」长什么样。",
    ),
    (
        "<strong>2023 wave</strong> (first row): post-ChatGPT sprint—not one national model, but a cluster tuned for Chinese, compliance, and local API/weights.",
        "<strong>2023 浪潮</strong>（第一行）：ChatGPT 后的冲刺——不是一家独大，而是面向中文、合规、本地 API/权重的集群。",
    ),
    (
        "<strong>SuperCLUE</strong> (second row): how China ranks the field—2,194 Chinese prompts, AI judges, cross-checked with Chatbot Arena. Mention <a href='https://chinai.substack.com/p/chinai-264-superclue-april-2024-report'>ChinAI #264</a> if audience cares about methodology.",
        "<strong>SuperCLUE</strong>（第二行）：中国如何给大模型排名——2194 道中文题、AI 裁判、与 Chatbot Arena 交叉验证。若听众关心方法论可提 <a href='https://chinai.substack.com/p/chinai-264-superclue-april-2024-report'>ChinAI #264</a>。",
    ),
    (
        "<strong>Gap & strength</strong> (third row + right chart): GPT-4-Turbo still leads on Chinese prompts in Apr 2024—but Qwen/GLM/Baichuan open weights are competitive globally. Sets up next slides: hallucination, Llama.",
        "<strong>差距与优势</strong>（第三行 + 右图）：2024 年 4 月 GPT-4-Turbo 在中文任务仍领先——但 Qwen/GLM/Baichuan 开源权重已具全球竞争力。引出下一格：幻觉、Llama。",
    ),
    next_=("Hallucination — the trust tax on LLMs.", "幻觉——LLM 的信任税。"),
)
NARRATIVE["幻觉-hallucination"] = _brief("幻觉-hallucination", ["<strong>Hallucination</strong> — fluent but wrong; RAG and tools are part of the fix."], ["<strong>幻觉</strong>——流畅但错；RAG 和工具是解法的一部分。"], ("Llama — open weights shift the market.", "Llama——开放权重改变市场。"))
NARRATIVE["llama"] = _brief("llama", ["<strong>Llama</strong> open weights — fine-tune and deploy off-cloud."], ["<strong>Llama</strong> 开放权重——离云微调部署。"], ("March 2023 — GPT-4: multimodal, stronger reasoning.", "2023 年 3 月——GPT-4：多模态、更强推理。"))

NARRATIVE["gpt-4"] = note(
    "~1.5 min · ◆ Stronger general intelligence",
    (
        "<strong>GPT-4</strong> raised the ceiling—vision inputs, longer tasks, better exam scores.",
        "<strong>GPT-4</strong> 抬高天花板——视觉输入、更长任务、更好考试成绩。",
    ),
    (
        "Enterprises started serious pilots—Copilot products land the same season.",
        "企业开始认真试点——同期 Copilot 产品落地。",
    ),
    next_=("Microsoft 365 Copilot — LLM inside office work.", "Microsoft 365 Copilot——LLM 进办公流。"),
)

NARRATIVE["microsoft-copilot"] = note(
    "~1 min · ◆ LLM in the suite",
    (
        "<strong>Microsoft Copilot</strong> embeds LLMs in Word, Excel, Teams—where people already work.",
        "<strong>Microsoft Copilot</strong> 把 LLM 嵌进 Word、Excel、Teams——人们本来就在的地方。",
    ),
    next_=("Function Calling — models pick tools.", "Function Calling——模型选工具。"),
)

NARRATIVE["function-calling"] = note(
    "~1 min · ◆ Tools as APIs",
    (
        "<strong>Function calling</strong> lets models emit structured tool calls—APIs become hands.",
        "<strong>Function calling</strong> 让模型发出结构化工具调用——API 变成手。",
    ),
    next_=("Agent Sandbox — safe code execution (Code Interpreter).", "Agent Sandbox——安全代码执行（Code Interpreter）。"),
)

NARRATIVE["code-interpreter"] = note(
    "~1 min · ◆ Sandboxed execution",
    (
        "The <strong>Agent Sandbox</strong> runs code in isolation—analyze files, plot charts, without trusting the model blindly.",
        "<strong>Agent 沙箱</strong> 隔离跑代码——分析文件、画图，不必盲信模型。",
    ),
    next_=("SDXL, Mistral, inference infra, TTS — quick infra/product passes.", "SDXL、Mistral、推理基础设施、TTS——基础设施/产品快速带过。"),
)

NARRATIVE["stable-diffusion-xl"] = _brief("stable-diffusion-xl", ["SDXL — higher-res open diffusion."], ["SDXL——更高分辨率开放扩散。"], ("Mistral 7B — strong small open model.", "Mistral 7B——强小尺寸开源模型。"))
NARRATIVE["mistral-7b"] = _brief("mistral-7b", ["<strong>Mistral 7B</strong> — efficiency meets quality."], ["<strong>Mistral 7B</strong>——效率与质量兼得。"], ("Inference infrastructure — GPUs, vLLM, serving stacks.", "推理基础设施——GPU、vLLM、Serving 栈。"))
NARRATIVE["推理基础设施"] = _brief("推理基础设施", ["Serving LLMs at scale — batching, KV cache, specialized runtimes."], ["规模化 Serving LLM——批处理、KV cache、专用运行时。"], ("OpenAI TTS — speech as a product surface.", "OpenAI TTS——语音作为产品面。"))
NARRATIVE["openai-tts"] = _brief("openai-tts", ["Text-to-speech joins the multimodal product stack."], ["文本转语音加入多模态产品栈。"], ("Gemini — Google's multimodal family.", "Gemini——Google 多模态家族。"))

NARRATIVE["gemini"] = note(
    "~1 min · ◆ Google multimodal",
    (
        "<strong>Gemini</strong> — native multimodal models across text, code, image, audio from Google.",
        "<strong>Gemini</strong>——Google 原生多模态，跨文本、代码、图像、音频。",
    ),
    next_=("Suno — generative music (quick).", "Suno——生成音乐（快速）。"),
)
NARRATIVE["suno"] = _brief("suno", ["<strong>Suno</strong> — generative music for consumers."], ["<strong>Suno</strong>——面向消费者的生成音乐。"], ("Dify · Coze · n8n — compose agent workflows.", "Dify · Coze · n8n——编排 Agent 工作流。"))

NARRATIVE["dify"] = note(
    "~1 min · ◆ Workflow builders",
    (
        "<strong>Dify, Coze, n8n</strong> — visual stacks to chain models, tools, and data without writing everything from scratch.",
        "<strong>Dify、Coze、n8n</strong>——可视化栈，把模型、工具、数据串起来，不必从零写代码。",
    ),
    next_=("Sora, security, GraphRAG, CosyVoice — quick 2024 passes.", "Sora、安全治理、GraphRAG、CosyVoice——2024 快速带过。"),
)

NARRATIVE["sora"] = _brief("sora", ["<strong>Sora</strong> — long coherent video generation demo."], ["<strong>Sora</strong>——长连贯视频生成 demo。"], ("Security & governance — enterprise guardrails.", "安全与治理——企业护栏。"))
NARRATIVE["安全与治理"] = _brief("安全与治理", ["Security, privacy, compliance — non-optional for production agents."], ["安全、隐私、合规——生产 Agent 绕不开。"], ("GraphRAG — graphs meet retrieval.", "GraphRAG——图遇上检索。"))
NARRATIVE["graphrag"] = _brief("graphrag", ["<strong>GraphRAG</strong> — community summaries on knowledge graphs plus LLMs."], ["<strong>GraphRAG</strong>——知识图谱社区摘要加大模型。"], ("CosyVoice — open TTS (quick).", "CosyVoice——开放 TTS（快速）。"))
NARRATIVE["cosyvoice"] = _brief("cosyvoice", ["Open TTS stacks mature for localized voice products."], ["开放 TTS 栈成熟，支撑本地化语音产品。"], ("GPT-4o — omni modal live API.", "GPT-4o——全模态实时 API。"))

NARRATIVE["gpt-4o"] = note(
    "~1 min · ◆ Omni modal",
    (
        "<strong>GPT-4o</strong> — faster, cheaper omni modal API—voice and vision in one product surface.",
        "<strong>GPT-4o</strong>——更快更便宜的 omni modal API——语音和视觉在一个产品面。",
    ),
    next_=("Agent framework maturity — LangGraph, CrewAI, etc.", "Agent 框架成熟——LangGraph、CrewAI 等。"),
)

NARRATIVE["agent-框架成熟化"] = _brief(
    "agent-框架成熟化",
    ["Frameworks standardize state, tools, memory — agents become engineering, not demos."],
    ["框架标准化状态、工具、记忆——Agent 变成工程，不是 demo。"],
    ("Kling · Wanxiang · Kolors — China video/image gen.", "可灵 · 万相 · Kolors——中国视频/图像生成。"),
)

NARRATIVE["kling-wanxiang-kolors"] = note(
    "~1 min · ◆ Regional generative media",
    (
        "<strong>Kling, Wanxiang, Kolors</strong> — competitive text/image/video generation in Chinese ecosystems.",
        "<strong>可灵、万相、Kolors</strong>——中文生态里有竞争力的文/图/视频生成。",
    ),
    next_=("Multi-Agent — teams of specialized agents.", "Multi-Agent——专业化 Agent 组队。"),
)

NARRATIVE["multi-agent"] = _brief(
    "multi-agent",
    ["<strong>Multi-agent</strong> systems split roles—planner, coder, critic—coordinated workflows."],
    ["<strong>多 Agent</strong> 分角色——规划、编码、评审——协同工作流。"],
    ("Context Engineering — what goes in the window.", "Context Engineering——窗口里放什么。"),
)

NARRATIVE["context-engineering"] = note(
    "~1.5 min · ◆ The new systems design",
    (
        "<strong>Context engineering</strong> — curate what enters the model window: tools, memory, docs, policies.",
        "<strong>Context 工程</strong>——策划进模型窗口的内容：工具、记忆、文档、策略。",
    ),
    (
        "Prompting was step one; context design is how reliable agents are built.",
        "Prompt 是第一步；Context 设计才是可靠 Agent 的造法。",
    ),
    next_=("Harness Engineering — orchestrate loops and evals.", "Harness Engineering——编排循环与评测。"),
)

NARRATIVE["harness"] = note(
    "~1 min · ◆ Agent orchestration",
    (
        "<strong>Harness engineering</strong> — shells around models: retries, tests, human gates, telemetry.",
        "<strong>Harness 工程</strong>——模型外的壳：重试、测试、人工关卡、遥测。",
    ),
    next_=("Reasoning models — o1 thinks longer before answering.", "推理模型——o1 回答前先想更久。"),
)

NARRATIVE["openai-o1"] = note(
    "~1 min · ◆ Test-time compute",
    (
        "<strong>Reasoning models</strong> spend more compute at inference—chain longer, score better on hard math and code.",
        "<strong>推理模型</strong> 在推理时花更多算力——链更长，数学代码更难的任务更好。",
    ),
    next_=("Claude Computer Use — agents operate UIs.", "Claude Computer Use——Agent 操作界面。"),
)

NARRATIVE["claude-computer-use"] = _brief(
    "claude-computer-use",
    ["<strong>Computer use</strong> — agents click and type in real UIs."],
    ["<strong>Computer use</strong>——Agent 在真实界面里点按输入。"],
    ("Agent Skills — packaged capabilities.", "Agent Skills——打包能力。"),
)

NARRATIVE["skills"] = note(
    "~1 min · ◆ Packaged capabilities",
    (
        "<strong>Agent Skills</strong> — reusable bundles of tools and instructions agents can load on demand.",
        "<strong>Agent Skills</strong>——可复用的工具与指令包，Agent 按需加载。",
    ),
    next_=("November 2024 — MCP wires tools to models.", "2024 年 11 月——MCP 把工具接到模型。"),
)

NARRATIVE["mcp"] = note(
    "~1.5 min · ◆ The USB-C for tools",
    (
        "<strong>Model Context Protocol</strong> — one standard port for tools, data, and prompts across hosts.",
        "<strong>模型上下文协议 MCP</strong>——跨宿主连接工具、数据、prompt 的统一端口。",
    ),
    (
        "If you remember OWL and Palantir's ontology thread—MCP is the LLM-era wiring layer.",
        "若你记得 OWL 和 Palantir 的本体线——MCP 是 LLM 时代的接线层。",
    ),
    next_=("DeepSeek-V3 — strong open-weight baseline (quick).", "DeepSeek-V3——强开源基座（快速）。"),
)

NARRATIVE["deepseek-v3"] = _brief("deepseek-v3", ["<strong>DeepSeek-V3</strong> — competitive open-weights at lower cost."], ["<strong>DeepSeek-V3</strong>——更低成本的强开源权重。"], ("DeepSeek-R1 — open reasoning model.", "DeepSeek-R1——开放推理模型。"))

NARRATIVE["deepseek-r1"] = note(
    "~1 min · ◆ Open reasoning",
    (
        "<strong>DeepSeek-R1</strong> — open weights with visible reasoning traces—democratizes o1-style models.",
        "<strong>DeepSeek-R1</strong>——开放权重加可见推理轨迹——民主化 o1 式模型。",
    ),
    next_=("OpenAI o3 — next-gen reasoning (quick).", "OpenAI o3——下一代推理（快速）。"),
)

NARRATIVE["openai-o3"] = _brief("openai-o3", ["<strong>o3</strong> pushes test-time compute further on hard benchmarks."], ["<strong>o3</strong> 在难 benchmark 上进一步推测试时算力。"], ("Claude Code — agentic coding in the terminal.", "Claude Code——终端里的 Agent 编程。"))

NARRATIVE["claude-code"] = note(
    "~1.5 min · ◆ Agentic coding",
    (
        "<strong>Claude Code</strong> — an agent in your repo: read, edit, test, iterate with tool use.",
        "<strong>Claude Code</strong>——仓库里的 Agent：读、改、测、用工具迭代。",
    ),
    (
        "Codex started the arc; harness plus MCP make it production-shaped.",
        "Codex 开了头；harness 加 MCP 让它像生产系统。",
    ),
    next_=("Manus — general agent product hype cycle.", "Manus——通用 Agent 产品 hype。"),
)

NARRATIVE["manus"] = note(
    "~1 min · ◆ General agents",
    (
        "<strong>Manus</strong> — marketed general agent: plan, browse, code, deliver artifacts autonomously.",
        "<strong>Manus</strong>—— marketed 通用 Agent：规划、浏览、写代码、交付成果。",
    ),
    (
        "Treat hype carefully—measure tasks, gates, and failure modes.",
        "对 hype 保持冷静——量任务、设关卡、看失败模式。",
    ),
    next_=("A2A — agents talking to agents (quick).", "A2A——Agent 之间对话（快速）。"),
)

NARRATIVE["a2a"] = _brief("a2a", ["<strong>Agent-to-Agent</strong> protocols — inter-agent messages and delegation."], ["<strong>Agent 间协议</strong>——消息与委派。"], ("Llama 4 · Qwen3 · GLM-4.5 — open model race.", "Llama 4 · Qwen3 · GLM-4.5——开源模型竞赛。"))
NARRATIVE["llama-4-qwen3-glm-4-5-等"] = _brief("llama-4-qwen3-glm-4-5-等", ["Open model families keep pace—local, fine-tuned, sovereign deployments."], ["开源模型家族紧追——本地、微调、主权部署。"], ("AI PC — models on device.", "AI PC——模型上设备。"))
NARRATIVE["ai-pc"] = _brief("ai-pc", ["<strong>AI PC</strong> — NPUs and local inference for privacy and latency."], ["<strong>AI PC</strong>——NPU 与本地推理，换隐私和延迟。"], ("2026 — OpenClaw.", "2026 年——OpenClaw。"))

NARRATIVE["openclaw"] = note(
    "~1 min · ◆ Closing arc — open agents",
    (
        "<strong>OpenClaw</strong> — open agent stack in the current wave; compare to closed suites.",
        "<strong>OpenClaw</strong>——当前浪潮里的开放 Agent 栈；对比封闭套件。",
    ),
    next_=("Hermes Agent — orchestration experiment.", "Hermes Agent——编排实验。"),
)

NARRATIVE["hermes-agent"] = note(
    "~1.5 min · Closing",
    (
        "<strong>Hermes Agent</strong> — latest stop on our dial; orchestration and tool wiring keep evolving.",
        "<strong>Hermes Agent</strong>——时间轴上最新一站；编排与工具接线仍在演化。",
    ),
    (
        "We started with rules in 1956; we end with agents in 2026—the spine stayed: formalize, scale, align, act.",
        "我们从 1956 的规则出发，在 2026 的 Agent 收尾——脊柱没变：形式化、规模化、对齐、行动。",
    ),
    (
        "Thank you. Questions welcome—or scroll back to any ◆ for deeper discussion.",
        "谢谢。欢迎提问——或滚回任意 ◆ 里程碑深入讨论。",
    ),
)


def _fallback_note(ep: dict, nxt: tuple[str, str] | None) -> str:
    """Minimal narrative from epoch fields when id not in NARRATIVE."""
    hl = ep.get("headlineEn") or ep.get("titleEn") or ep.get("id", "")
    hl_zh = ep.get("headlineZh") or hl
    en = (ep.get("en") or "")[:200]
    zh = (ep.get("zh") or ep.get("problem") or "")[:200]
    tier = ep.get("tier") or "ref"
    timing = "~2 min" if ep.get("contentStatus") == "curated" or tier in ("core", "key") else "~25 sec"
    lines = [
        (
            f"Here: <strong>{esc(hl)}</strong>. {esc(en)}",
            f"这一格：<strong>{esc(hl_zh)}</strong>。{esc(zh) or esc(en)}",
        ),
    ]
    if ep.get("chainOut"):
        lines.append(
            (f"Chain out: {esc(ep['chainOut'][:120])}.", f"脉络：{esc(ep.get('chainOut', '')[:80])}。"),
        )
    return note(timing, *lines, next_=nxt)


def _next_epoch_hint(epochs: list[dict], i: int) -> tuple[str, str] | None:
    if i + 1 >= len(epochs):
        return None
    nxt = epochs[i + 1]
    hl = nxt.get("headlineEn") or nxt.get("titleEn") or ""
    hl_zh = nxt.get("headlineZh") or hl
    ym = nxt.get("ym", "")
    prefix = f"{ym} — " if ym and nxt.get("type") != "cover" else ""
    return (f"{prefix}<strong>{hl}</strong>.", f"{prefix}<strong>{hl_zh}</strong>。")


def apply_narrative_notes(epochs: list[dict]) -> list[dict]:
    out = []
    for i, ep in enumerate(epochs):
        row = dict(ep)
        eid = row.get("id", "")
        nxt = _next_epoch_hint(epochs, i)
        if eid in NARRATIVE:
            html_notes = NARRATIVE[eid]
            # ensure bridge unless closing slide already has one
            if nxt and "notes-bridge" not in html_notes and eid != "hermes-agent":
                html_notes += bridge(nxt[0], nxt[1])
        else:
            html_notes = _fallback_note(row, nxt)
        row["notes"] = html_notes
        out.append(row)
    return out


def main() -> None:
    epochs = json.loads(EPOCHS.read_text(encoding="utf-8"))
    updated = apply_narrative_notes(epochs)
    EPOCHS.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    covered = sum(1 for e in epochs if e.get("id") in NARRATIVE)
    print(f"Updated notes for {len(updated)} epochs ({covered} hand-crafted) → {EPOCHS}")


if __name__ == "__main__":
    main()
