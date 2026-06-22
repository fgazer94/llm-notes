"""English screen copy + dedupe for parsed CONCEPT-TIMELINE deck epochs."""
from __future__ import annotations

import re
from typing import Any

_CJK = re.compile(r"[\u4e00-\u9fff]")
_MD = re.compile(r"\*\*([^*]+)\*\*")


def _strip_md(s: str) -> str:
    s = _MD.sub(r"\1", s or "")
    return re.sub(r"\s+", " ", s).strip()


def _has_cjk(s: str) -> bool:
    return bool(_CJK.search(s or ""))


def _english_enough(s: str, min_ascii: float = 0.55) -> bool:
    s = (s or "").strip()
    if not s:
        return False
    ascii_n = sum(1 for c in s if ord(c) < 128)
    return ascii_n / len(s) >= min_ascii


def _mk(scenario: str, thesis: str, bg: str, problem: str) -> dict[str, str]:
    return {
        "scenarioEn": scenario,
        "en": thesis,
        "bgEn": bg,
        "problemEn": problem,
    }


# Per-milestone English screen copy (CONCEPT-TIMELINE → editorial EN-only)
SCREEN_BY_ID: dict[str, dict[str, str]] = {
    "artificial-intelligence": _mk(
        "A summer workshop names a field and bets that reasoning can be formalized like logic.",
        "Symbolic AI is born: explicit rules and logic—not yet learning from data at scale.",
        "Post-war compute grew; mathematicians and cognitive scientists asked whether machines could reason.",
        "Researchers needed a shared agenda to formalize human reasoning and implement it on computers.",
    ),
    "eliza": _mk(
        "MIT's ELIZA chatbot fooled users with pattern matching—not real understanding.",
        "Users felt understood by a trivial script; the ELIZA effect warns us about anthropomorphism.",
        "Early NLP explored pseudo-understanding before statistical learning dominated.",
        "Researchers asked whether believable dialogue was possible without machines truly understanding language.",
    ),
    "expert-system": _mk(
        "Like encoding an attending's antibiotic checklist—stakeholders can ask why this drug, not only a score.",
        "Codify expert therapy as IF-THEN rules—auditable until the rule base explodes (AI winter).",
        "Symbolic AI froze know-how as explicit rules with separate knowledge bases and inference engines.",
        "Clinicians needed narrow-domain advice where every recommendation could be traced and replayed.",
    ),
    "rule-engine": _mk(
        "Insurance, banking, and telecom adopted rule engines for pricing, credit, and approvals.",
        "Encode hard constraints and auditable decisions—discounts, credit limits, and workflow gates.",
        "Expert-system ideas moved into enterprise software as business rules management.",
        "Teams needed business logic that is explicit, versioned, and replayable—not buried in code.",
    ),
    "商业-expert-system-与-xcon": _mk(
        "DEC productized senior engineer know-how for computer configuration at scale.",
        "Commercial expert systems turned tacit expertise into maintainable rule products.",
        "Vendors like DEC applied ES patterns to configuration and fault diagnosis.",
        "Organizations needed to capture and sell expert judgment that was scarce and expensive.",
    ),
    "machine-learning": _mk(
        "When hand-written rules failed to scale, learning from data became the default path.",
        "Replace brittle rules with features plus models—SVMs, trees, random forests.",
        "Symbolic AI hit limits; pattern learning from labeled data took center stage.",
        "Builders needed scalable predictors without encoding every edge case by hand.",
    ),
    "web-search": _mk(
        "The web exploded; ranking links by relevance became the first mass-scale 'smart' backend.",
        "Rank billions of pages—users experienced AI as search before chatbots.",
        "Information overload on the open web demanded automated relevance ordering.",
        "People needed findable answers in noise—PageRank-style signals changed the industry.",
    ),
    "recommendation": _mk(
        "E-commerce and feeds needed personalized ranking and click-through prediction.",
        "Estimate preferences and CTR—recommendation became a core ML product surface.",
        "Platforms optimized engagement with matrix factorization and industrial CTR stacks.",
        "Businesses needed per-user relevance at scale—not one-size-fits-all catalogs.",
    ),
    "imagenet": _mk(
        "Fei-Fei Li bets on data—12M WordNet-labeled images and a global contest that made deep learning trainable.",
        "ImageNet paired WordNet's hierarchy with crowdsourced labels—without it, AlexNet's 2012 win could not happen.",
        "CV chased better models while datasets stayed tiny; Mechanical Turk labeled ~12M images in ~2 years.",
        "Researchers needed a shared benchmark before 'more data'—and deep nets—could prove superiority on ILSVRC.",
    ),
    "cuda": _mk(
        "NVIDIA CUDA opens GPUs to C/C++ kernels—parallel compute replaces CPU-only deep net training.",
        "CUDA turned graphics chips into programmable supercomputers—the compute leg of the 2012 deep learning triad.",
        "Announced 2006 with GeForce 8800; CUDA 1.0 shipped June 2007—Ian Buck, John Nickolls, Jensen Huang's NVIDIA.",
        "Deep nets need massive parallelism; CPUs couldn't scale—GPGPU needed a stable API, not shader hacks.",
    ),
    "deep-learning": _mk(
        "GPUs trained deep CNNs—and AlexNet shattered prior vision benchmarks on ImageNet.",
        "Hand-crafted features hit a ceiling; representation learning from pixels won.",
        "Compute and data finally matched the depth of convolutional networks.",
        "Vision and speech teams needed accuracy gains that feature engineering could not deliver.",
    ),
    "word2vec": _mk(
        "Dense word vectors captured similarity—foundations for embeddings and later RAG.",
        "One-hot vocabularies could not express nearness; Word2Vec made semantics geometric.",
        "NLP needed distributed representations of word meaning.",
        "Downstream tasks required transferable semantic features—not sparse bag-of-words alone.",
    ),
    "rnn": _mk(
        "Read tokens step by step—hidden state carries context so distant words still matter.",
        "RNN/LSTM was the sequence backbone before Transformers—LSTM gates fight vanishing gradients.",
        "Word2Vec supplies vectors; recurrent nets process them over time for LM, MT, and speech.",
        "NLP needed models that read sequences step-by-step and carry context—static word vectors alone could not model sentence order.",
    ),
    "sequence-to-sequence": _mk(
        "Encoder reads the input; a thought vector bridges to decoder—'Are you free tomorrow?' → 'Yes, what's up?'",
        "One encoder–decoder architecture for translation and summarization—seq2seq before Transformers.",
        "Sutskever et al. (2014): RNN encoder compresses input; RNN decoder generates output token by token.",
        "Variable-length input → variable-length output needed one end-to-end framework, not hand-built pipelines.",
    ),
    "gan": _mk(
        "A forger and a detective train together—generator vs discriminator until fakes fool the judge.",
        "GANs made high-fidelity image generation trainable—before diffusion dominated the generative stack.",
        "Goodfellow et al. (2014): two networks in a zero-sum game—G synthesizes, D classifies real vs fake.",
        "Hand-designed generative pipelines could not learn complex data distributions from samples alone.",
    ),
    "knowledge-distillation": _mk(
        "Students mimic teachers' soft outputs—compress capability without full re-pretraining.",
        "Distillation transfers behavior into smaller deployable models.",
        "Full fine-tunes of frontier-scale teachers were too costly for every deployment.",
        "Products needed on-prem or edge models that retain teacher-like judgments.",
    ),
    "alphago": _mk(
        "March 2016 Seoul—AlphaGo beats Lee Se-dol 4–1; Go was AI's holy grail after chess fell to Deep Blue.",
        "Deep networks + MCTS self-play mastered Go—RL and DL together shifted public expectations of AI.",
        "DeepMind trained on 30M expert moves, then self-play millions of times before the five-game match.",
        "Go's search space exceeds brute-force scale—the field needed evidence that learning plus planning wins.",
    ),
    "vae": _mk(
        "Not Fourier transforms or hand-tuned filters—the network learns a small latent map from many examples.",
        "Encoder → a cloud in latent space (not one fixed point) → sample → Decoder redraws the image—often slightly soft, not pixel-perfect.",
        "Kingma & Welling (2013): teach a compact code for images—Variational Autoencoder, not memorize every pixel.",
        "Full-image step-by-step denoise was too slow; generation needed a smaller latent space first.",
    ),
    "diffusion-models": _mk(
        "Gradually denoise samples—more stable training than many GAN setups.",
        "Diffusion models learn iterative denoising for high-quality synthesis.",
        "GAN training instability pushed researchers toward score-based and diffusion paths.",
        "Teams wanted reliable generative training with strong sample quality.",
    ),
    "transformer": _mk(
        "Self-attention enables parallel training and long-range dependencies—one sequence framework.",
        "Attention is all you need: Transformers unify NLP and beyond.",
        "RNNs were slow to train and weak on long contexts; CNNs were awkward for text.",
        "The field needed a scalable architecture for language and multimodal sequences.",
    ),
    "bert": _mk(
        "Bidirectional pre-training plus fine-tuning—'understanding' text for NLU tasks.",
        "BERT popularized pre-train then fine-tune for classification, QA, and extraction.",
        "Labeled data per task was expensive; self-supervised pretext tasks helped.",
        "Enterprises needed strong text encoders before instruction-tuned chat models.",
    ),
    "gpt-1": _mk(
        "Jun 11, 2018 — OpenAI releases GPT-1: a decoder-only Transformer trained to predict the next token.",
        "Pre-train on large text, then fine-tune per task—generation becomes the unified NLP interface.",
        "Same 2017 Transformer backbone—autoregressive like typing ahead, unlike bidirectional BERT.",
        "Teams mostly fine-tuned encoders for labels; GPT-1 showed one decoder could generate and transfer.",
    ),
    "rai": _mk(
        "Corporate Responsible AI frameworks span fairness, privacy, safety, and accountability—beyond RLHF alone.",
        "RAI is lifecycle governance—not a single alignment trick after pre-training.",
        "High-profile failures in vision and recommendations pushed published AI principles.",
        "Organizations needed policies, review, and telemetry—not only model loss curves.",
    ),
    "t5": _mk(
        "Google T5 (2019): one rule—every NLP task is text in, text out.",
        "T5 showed you can train one Transformer on one recipe for translation, QA, classification, and summarization—without swapping heads. That blueprint is why modern LLMs feel like one model for everything.",
        "",
        "",
    ),
    "gpt-2": _mk(
        "Feb 2019 — GPT-2 scales the GPT-1 recipe: same decoder-only Transformer, ~10× the parameters, a much larger WebText corpus.",
        "GPT-2's leap is not a new architecture—it is proof that bigger autoregressive pre-training makes zero-shot multitask behavior emerge without fine-tuning.",
        "",
        "",
    ),
    "scaling-laws": _mk(
        "Power laws link parameters, data, and compute to loss—informing billion-dollar training bets.",
        "Predictable returns to scale guided whether to keep building bigger models.",
        "Training frontier models cost fortunes; leaders needed forecasting, not guesswork.",
        "Investors and labs required evidence that scale would keep paying off.",
    ),
    "llm": _mk(
        "LLM = Transformer + large pre-training + general interface—not every LM counts; GPT-3 is the poster child.",
        "Define the category before products: architecture ≠ LLM; 0.5B is usually SLM in modern discourse.",
        "Pre-trained LMs existed from 2018; the label LLM crystallized around GPT-3 and ChatGPT.",
        "Teams confuse BERT, GPT, Transformer, and parameter counts—need a layered vocabulary.",
    ),
    "gpt-3": _mk(
        "175B parameters and in-context learning—one API, many tasks; the iconic LLM inflection point.",
        "Few-shot prompts replace fine-tunes for many workflows—LLM as platform (see prior definition page).",
        "Compute, data, and model size crossed a productization threshold.",
        "Teams wanted general capability via prompting instead of per-task training runs.",
    ),
    "rag": _mk(
        "Retrieve external passages first, then generate conditioned answers—mitigate staleness and hallucination.",
        "RAG grounds outputs in corpora the model was not fully trained on.",
        "LLMs had knowledge cutoffs and confident errors; enterprise docs lived outside weights.",
        "Products needed answers tied to internal sources with retrievable evidence.",
    ),
    "codex": _mk(
        "GitHub Copilot ships—developers get GPT-family code completions inside the IDE for the first time at scale.",
        "Codex (2021) fine-tuned GPT-3 on code—today the market splits into plug-in, AI-IDE, and agent lanes (Copilot to Antigravity, Trae, Qoder).",
        "GPT-3 could already write snippets; OpenAI fine-tuned on ~159GB of public code (Chen et al., July 2021).",
        "Developers lost flow copying boilerplate and hunting APIs—teams needed production-grade suggestions without training their own models.",
    ),
    "lora": _mk(
        "Freeze Transformer weights—train low-rank adapters beside attention/MLP layers only.",
        "LoRA cuts trainable params by orders of magnitude and swaps adapters per task.",
        "Full fine-tunes need a full model copy; LoRA keeps one base plus small checkpoint files.",
        "Teams needed domain adaptation under residency rules—not always retrieval (≠ RAG).",
    ),
    "clip": _mk(
        "Contrastive image–text encoders share one embedding space—diagonal pairs match, off-diagonal repel.",
        "CLIP enables zero-shot vision via prompt templates like \"A photo of a {label}.\"",
        "Vision and language lived in separate stacks until contrastive pre-training aligned them.",
        "Stable Diffusion and multimodal LLMs needed a natural-language text conditioner for images.",
    ),
    "dall-e": _mk(
        "Transformer plus discrete VAE tokens—early OpenAI text-to-image before latent diffusion.",
        "Map text prompts to image token sequences with autoregressive models.",
        "Creative tools needed language-controlled visual synthesis.",
        "Designers wanted programmatic generation from descriptions—not only manual pixels.",
    ),
    "switch-transformer": _mk(
        "Mixture-of-experts activates a subset per token—huge capacity, lower inference cost.",
        "MoE scales total parameters while keeping per-token compute bounded.",
        "Dense models made inference linearly expensive as width grew.",
        "Cloud providers needed frontier quality without always paying full FLOPs per token.",
    ),
    "chain-of-thought": _mk(
        "Multi-step word problems fail when models jump to a number—CoT forces intermediate reasoning steps.",
        "Few-shot demos or zero-shot \"Let's think step by step\" unlock reliable arithmetic and logic.",
        "Large LMs botched multi-hop tasks when asked for answers only.",
        "Users needed reliable reasoning without fine-tuning every task.",
    ),
    "rlhf": _mk(
        "Human preference optimization aligns chat models—instruction following and safety.",
        "RLHF shapes helpfulness and harmlessness on top of base completion models.",
        "Base LMs continued text—not necessarily user intent—and risked toxic or false outputs.",
        "Products needed assistants that follow policies and user preferences at scale.",
    ),
    "constitutional-ai": _mk(
        "Written principles plus AI feedback (RLAIF) scale harmlessness—Anthropic's parallel route to human-label RLHF.",
        "Constitutional AI: critique-revision SL, then RLAIF—core alignment for every Claude model.",
        "Human pairwise ranking for every failure mode does not scale; products still need reliable harmlessness.",
        "Labs needed scalable harmlessness alignment without endless human preference farms.",
    ),
    "stable-diffusion": _mk(
        "Latent diffusion with CLIP conditioning—local, open weights ignited generative art.",
        "Train denoising in VAE latents for affordable high-quality text-to-image.",
        "Pixel-space diffusion was too slow for consumer GPUs.",
        "Creators needed open models they could run and fine-tune on-prem.",
    ),
    "whisper": _mk(
        "Robust multilingual ASR—meetings, captions, and support automation.",
        "Whisper made speech-to-text a commodity API and open-weight stack.",
        "Audio content outpaced manual transcription capacity.",
        "Products needed accurate multilingual transcripts at scale.",
    ),
    "react": _mk(
        "Alternate reasoning traces with tool actions and observations—multi-step agents.",
        "ReAct grounds LLM plans in environment feedback loops.",
        "Single-shot answers could not operate APIs or databases reliably.",
        "Builders needed agents that call tools, read results, and replan.",
    ),
    "chatgpt": _mk(
        "Free web chat on GPT-3.5—zero setup; LLM capability anyone could try in a browser.",
        "The product moment: Chat UI turns aligned models into a consumer phenomenon—see RLHF slide for alignment.",
        "Before Nov 2022, capable LLMs lived behind APIs—most people never touched one.",
        "AI needed a zero-friction natural-language front door, not another developer-only API.",
    ),
    "dall-e-2": _mk(
        "Higher-fidelity OpenAI image generation—consumer creative tools go mainstream.",
        "Diffusion quality jumps made text-to-image a daily creative workflow.",
        "Creators demanded easier visual iteration from prompts.",
        "Text-to-image quality and safety were not yet good enough for broad public creative release.",
    ),
    "stable-diffusion-xl": _mk(
        "SDXL and successors—open and closed image stacks mature side by side.",
        "Larger open diffusion checkpoints raise quality bars for local generation.",
        "The ecosystem split between API services and self-hosted pipelines.",
        "Teams needed production-grade open weights—not only hosted APIs.",
    ),
    "gpt-4": _mk(
        "Multimodal frontier model—enterprises gain evaluable capability for serious workflows.",
        "GPT-4 raises the ceiling for reasoning, tools, and vision inputs.",
        "GPT-3.5-class models were not enough for regulated or complex tasks.",
        "Organizations needed measurable upgrades before betting critical processes on LLMs.",
    ),
    "function-calling": _mk(
        "Structured tool schemas—models emit API calls instead of only prose.",
        "Bridge chat to CRM, tickets, and databases with validated JSON calls.",
        "Assistants had to mutate systems of record—not just summarize them.",
        "Developers needed reliable interfaces between LLMs and enterprise APIs.",
    ),
    "code-interpreter": _mk(
        "Sandboxed Python execution inside chat—safe 'do' beyond 'say'.",
        "Isolated runtimes let models analyze files and run code without host risk.",
        "Letting arbitrary code touch production machines was unacceptable.",
        "Analysts needed data science loops with guardrails and auditability.",
    ),
    "llama": _mk(
        "Downloadable open weights—private fine-tunes and academic replication.",
        "Meta Llama sparked the open-weight wave against closed APIs.",
        "Data residency, cost, and control pushed buyers toward self-hosting.",
        "Teams needed weights they could inspect, adapt, and deploy on-prem.",
    ),
    "prompt-engineering": _mk(
        "Craft and refine prompts—clear, context, format, examples—for repeatable ICL outputs.",
        "Prompt Engineering shapes in-context behavior without weight changes.",
        "Post-ChatGPT teams needed protocols, not one-shot magic sentences.",
        "Role, task, constraints, examples, and output schema before RAG or fine-tuning.",
    ),
    "rag-产业化": _mk(
        "Vector DBs, hybrid search, and eval harnesses—RAG becomes enterprise default.",
        "Operational RAG for price lists, policies, and handbooks—not demos only.",
        "2020 papers met 2023 procurement cycles for grounded assistants.",
        "Business units needed citations, refresh, and ACLs on knowledge bases.",
    ),
    "幻觉-hallucination": _mk(
        "Fluent falsehoods force RAG, citations, and harnessed writes—'can write' ≠ 'trust'.",
        "Hallucination defines LLM limits for factual and compliance workloads.",
        "Models confidently invent facts, dates, and policies.",
        "Risk teams required grounding, human review, and measurable faithfulness.",
    ),
    "agent-热潮": _mk(
        "Autonomous agent demos explode—loops, tools, and hype ahead of harness maturity.",
        "Multi-step goals with tool use move from research tweets to product slides.",
        "Function calling plus reasoning loops made automation feel imminent.",
        "Builders experimented with agents before production guardrails existed.",
    ),
    "tree-of-thoughts": _mk(
        "ToT searches multiple reasoning branches—generate, vote, prune—beyond one CoT chain.",
        "Powerful on backtracking puzzles; costly and rarely shipped in production.",
        "Each branch multiplies LLM calls and needs a controller—CoT or o1/R1 cover most real workloads.",
        "Self-evaluation of partial plans is fragile; enterprise stacks favor ReAct agents + Harness.",
    ),
    "中国大模型元年": _mk(
        "2023 — after ChatGPT, China ships 100+ LLMs in one year: closed API models, open weights, and vertical/industry variants.",
        "The China LLM wave is not one model—it is a full stack race: Chinese language, compliance, local API/weights, and benchmarks like SuperCLUE to rank the field.",
        "",
        "",
    ),
    "claude-2": _mk(
        "Long-context assistants with safety branding—enterprise chat competition heats up.",
        "Anthropic pushes helpful, harmless assistants with large context windows.",
        "Buyers wanted alternatives to OpenAI with differentiated alignment stories.",
        "Knowledge work needed long documents, tools, and policy-aware behavior.",
    ),
    "dpo": _mk(
        "Direct preference optimization simplifies alignment versus full RLHF pipelines.",
        "DPO trains on preference pairs with a cleaner objective.",
        "RLHF infrastructure was heavy for many teams.",
        "Labs wanted cheaper alignment recipes with strong chat quality.",
    ),
    "gemini": _mk(
        "Google's flagship multimodal family—AI embedded in Search, Workspace, and Cloud, not chat-only.",
        "Gemini distributes through Google's product orbit; compare GPT-4's API-first frontier bar.",
        "After ChatGPT, Google merged DeepMind and Brain to ship AI where users already work.",
        "Search, Workspace, and Cloud needed one capable long-context multimodal stack.",
    ),
    "microsoft-copilot": _mk(
        "GPT-4-class help inside Word, Excel, PowerPoint, Outlook, and Teams—Your Copilot for work.",
        "M365 Copilot embeds AI in Office with Microsoft Graph—enterprise identity and compliance in bounds.",
        "After ChatGPT, the largest office install base needed AI inside existing apps, not a side website.",
        "Knowledge workers wanted inline help in docs, mail, spreadsheets, and meetings.",
    ),
    "perplexity": _mk(
        "Citation-first AI search challenges traditional result pages.",
        "Perplexity blends retrieval, answers, and references for research workflows.",
        "Users wanted summarized answers with sources—not only ten blue links.",
        "Search incumbents faced AI-native competitors with inline evidence.",
    ),
    "mistral-7b": _mk(
        "Efficient European open weights—including MoE variants for deployers.",
        "Mistral challenges Llama on quality-per-dollar for self-hosters.",
        "Open ecosystem needed non-US labs shipping competitive checkpoints.",
        "Teams wanted smaller footprints without giving up instruction quality.",
    ),
    "gpt-4o": _mk(
        "Omni model—low-latency voice, vision, and unified multimodal chat.",
        "GPT-4o targets real-time speech and image understanding in one stack.",
        "Separate modality pipelines complicated latency and UX.",
        "Consumers expected natural voice and vision in the same assistant session.",
    ),
    "openai-o1": _mk(
        "Test-time compute for long reasoning—slower, pricier, stronger on hard tasks.",
        "o1 internalizes chain-of-thought-style deliberation during inference.",
        "External CoT prompts were brittle; labs trained models to think longer.",
        "Customers paid premium latency for math, code, and planning reliability.",
    ),
    "mcp": _mk(
        "Model Context Protocol standardizes how hosts attach tools, resources, and data.",
        "MCP reduces N×M bespoke integrations—swap models with thinner adapters.",
        "Every CRM, drive, and DB demanded custom connectors per agent framework.",
        "Enterprises needed open wiring between agents and systems of record.",
    ),
    "graphrag": _mk(
        "Build graphs and community summaries from corpora—better global questions than naive chunk RAG.",
        "GraphRAG targets holistic queries over large document collections.",
        "Flat chunk retrieval misses themes spanning many files.",
        "Analysts needed structured memory over enterprise knowledge, not only top-k snippets.",
    ),
    "multi-agent": _mk(
        "Split roles across agents—research, draft, review—beyond one ReAct loop.",
        "Multi-agent orchestration mirrors team workflows for complex deliverables.",
        "Monolithic agent traces became unmaintainable for long processes.",
        "Products needed division of labor with explicit handoffs and policies.",
    ),
    "context-engineering": _mk(
        "Write, Select, Compress, Isolate—optimize what enters the LLM each turn, not one prompt string.",
        "Context Engineering names production complexity: RAG chunks, tools, memory, and state in every step.",
        "Prompt Engineering stops at phrasing; agents need schemas for assembly, budgets, and isolation.",
        "Platform teams orchestrate retrieval, tool outputs, and memory before Harness governs production acts.",
    ),
    "skills": _mk(
        "Packaged capabilities—schemas, handlers, and errors—for reusable agent tools.",
        "Skills compose prompts plus tools into versioned units.",
        "Repeated glue code across agents wasted engineering time.",
        "Organizations wanted libraries of approved actions—not one-off scripts.",
    ),
    "harness": _mk(
        "Harness Engineering wraps the AI brain—constraints, feedback, verification, infrastructure—for reliable software.",
        "No harness, no serious L3 automation: MCP wires tools; Harness governs permission and audit.",
        "Prompt and context engineering climb a three-tier stack; production needs who may act and how we trace it.",
        "Operators required governance layers before autonomous writes to CRM, ERP, or production systems.",
    ),
    "agent-框架成熟化": _mk(
        "Frameworks add tracing, state, and deployment patterns—beyond weekend demos.",
        "LangGraph-style maturity turns agent experiments into maintainable services.",
        "Early agents lacked observability and regression testing.",
        "Engineering orgs needed standard runtimes—not only notebook prototypes.",
    ),
    "claude-computer-use": _mk(
        "GUI agents see screens and click—high-privilege bridge to legacy apps without APIs.",
        "Computer use targets systems that never exposed clean integrations.",
        "API-less enterprise software still dominates internal workflows.",
        "Automation needed visual control with strict human-in-the-loop policies.",
    ),
    "deepseek-v3": _mk(
        "Strong open MoE weights—cost-effective private deployment for general LLM tasks.",
        "DeepSeek-V3 competes on quality per yuan for self-hosted stacks.",
        "Buyers wanted domestic frontier models with transparent architectures.",
        "Teams needed large models runnable on their GPUs without US-only APIs.",
    ),
    "deepseek-r1": _mk(
        "RL-trained open reasoning chains—distill o1-class behavior to smaller on-prem models.",
        "R1 ships visible thinking traces and open weights for regulated environments.",
        "Closed reasoning APIs blocked air-gapped and audit-heavy industries.",
        "Organizations required inspectable long reasoning without sending data abroad.",
    ),
    "a2a": _mk(
        "Agent2Agent protocol lets heterogeneous agents collaborate across vendors and networks.",
        "A2A complements MCP—peers delegate tasks, not only tools behind one host.",
        "Siloed agents could not discover or trust remote counterparts.",
        "Multi-agent products needed standard messaging, auth, and task state—not ad hoc RPC.",
    ),
    "openai-o3": _mk(
        "Next-gen reasoning and agent-native models from OpenAI—continuing test-time compute race.",
        "o3 family pushes reliability on math, code, and tool-heavy plans.",
        "Competitors shipped open reasoning; closed labs kept escalating inference budgets.",
        "High-stakes automation still lacked frontier models with dependable multi-step reasoning.",
    ),
    "claude-code": _mk(
        "IDE agents operate on whole repositories—beyond single-line completion.",
        "Claude Code and peers target end-to-end engineering tasks in dev environments.",
        "Copilots graduated from tabs to repo-level change proposals.",
        "Teams wanted agents that plan edits, run tests, and open PRs—with review gates.",
    ),
    "openclaw": _mk(
        "Self-hosted gateway plus IM channels and skills—personal assistants inside chat apps.",
        "OpenClaw lowers the bar for 'an agent in my WeChat/Feishu group'.",
        "IM-native assistants went viral in Chinese-speaking communities.",
        "Individuals wanted local control—not only cloud copilots—for daily messaging workflows.",
    ),
    "hermes-agent": _mk(
        "Persistent memory, auto skills, and 24/7 self-hosting—agent runtime after the IM wave.",
        "Hermes compounds capabilities across sessions unlike ephemeral chat threads.",
        "OpenClaw proved demand; users asked for memory and skill libraries that persist.",
        "Power users needed agents that learn tasks and run always-on—not one-off chats.",
    ),
    "knowledge-graph": _mk(
        "Real-world entities linked by typed edges—customers, products, events—not only text chunks in a vector index.",
        "Nodes, edges, and labels in a graph DB give queryable structure; at scale this anchors search, QA, and AI retrieval.",
        "Semantic-web roots met Google's 2012 Knowledge Graph; Wikidata now holds 120M+ multilingual entries.",
        "Keyword search and flat documents could not reliably disambiguate entities or traverse explicit business relations.",
    ),
    "2000s-ontology": _mk(
        "CRM, ERP, and BI each define Customer differently—OWL classes, properties, and constraints align typed semantics.",
        "OWL (2004-02 W3C) formalizes domain concepts as inferable graphs—TBox schema, not philosophical ontology history.",
        "Semantic Web led to OWL 1.0/2: syntaxes map to ontology structure and RDF graphs with direct semantics.",
        "Teams needed cross-system type consistency—not only embedding similarity over document chunks.",
    ),
    "owl-web-ontology-language": _mk(
        "CRM, ERP, and BI each define Customer differently—OWL classes, properties, and constraints align typed semantics.",
        "OWL (2004-02 W3C) formalizes domain concepts as inferable graphs—TBox schema, not philosophical ontology history.",
        "Semantic Web led to OWL 1.0/2: syntaxes map to ontology structure and RDF graphs with direct semantics.",
        "Teams needed cross-system type consistency—not only embedding similarity over document chunks.",
    ),
    "ontology": _mk(
        "CRM, ERP, and BI each define Customer differently—OWL classes, properties, and constraints align typed semantics.",
        "OWL (2004-02 W3C) formalizes domain concepts as inferable graphs—TBox schema, not philosophical ontology history.",
        "Semantic Web led to OWL 1.0/2: syntaxes map to ontology structure and RDF graphs with direct semantics.",
        "Teams needed cross-system type consistency—not only embedding similarity over document chunks.",
    ),
    "palantir": _mk(
        "Founded May 2003—Palantir's Ontology layer binds data, logic, actions, and security for enterprise AI.",
        "Foundry/Gotham operationalize governed objects; AIP agents operate on ontology permissions—not raw RAG alone.",
        "Governments and enterprises needed a semantic layer before LLM agents could safely write to CRM/OA systems.",
        "Enterprise data stayed siloed in documents and dashboards—agents could not safely read/write governed business objects.",
    ),
    "palantir-foundry": _mk(
        "Founded May 2003—Palantir's Ontology layer binds data, logic, actions, and security for enterprise AI.",
        "Foundry/Gotham operationalize governed objects; AIP agents operate on ontology permissions—not raw RAG alone.",
        "Governments and enterprises needed a semantic layer before LLM agents could safely write to CRM/OA systems.",
        "Enterprise data stayed siloed in documents and dashboards—agents could not safely read/write governed business objects.",
    ),
    "2010s-palantir-foundry": _mk(
        "Object–link–action semantics with permissions, workflows, and LLM (AIP) layers.",
        "Palantir Foundry operationalizes ontology-driven apps for government and industry.",
        "Large enterprises needed governed semantic layers over messy data estates.",
        "Operators wanted audit trails and actions on typed business objects—not only dashboards.",
    ),
    "data-fabric": _mk(
        "Gartner's active-metadata fabric—logical unified access with data in place; not NetApp's storage fabric homonym.",
        "Active metadata automates integration and governance across siloed lakes, warehouses, and SaaS.",
        "Gartner Trend #6 (Feb 2019), Hype Cycle peak (Jul 2019), Trend #3 foundation (Mar 2021)—not 2021 #1.",
        "Passive metadata and one-off ETL could not scale discovery, lineage, and policy across distributed data.",
    ),
    "数字孪生-digital-twin": _mk(
        "By 2017, digital twins became a mainstream label for IoT-driven mirrors of plants, assets, and cities.",
        "Test operational changes on a live model before touching physical equipment.",
        "NASA-era ideas met industrial IoT scale; Gartner listed digital twin among top strategic technologies.",
        "Operators needed simulation, monitoring, and closed-loop control backed by sensor-fed models.",
    ),
    "osl": _mk(
        "Ontology and data-product delivery in this repo's OSL stack—reference architecture.",
        "OSL unifies semantic models with shippable data products for agents and analytics.",
        "Fragmented metadata slowed trustworthy automation over enterprise data.",
        "Builders needed one governed surface for objects agents can read and write.",
    ),
    "sora": _mk(
        "Text-to-video previews—diffusion transformers extend generative media beyond images.",
        "Sora signals Hollywood-scale simulation from prompts—still evolving productization.",
        "Image generation matured; video demanded spatiotemporal coherence.",
        "Creators needed coherent video from prompts—not only still frames or manual editing pipelines.",
    ),
    "openai-tts": _mk(
        "High-quality TTS and realtime voice APIs—multimodal products gain spoken UX.",
        "Neural voices enable low-latency spoken assistants alongside text.",
        "Speech interfaces needed naturalness for consumer and enterprise bots.",
        "Products integrated audio I/O without building voices from scratch.",
    ),
    "suno": _mk(
        "Text-to-music services—Suno and Udio make songwriting accessible from prompts.",
        "Generative audio extends the creative stack beyond images and video.",
        "Music production barriers motivated prompt-driven composition tools.",
        "Full music production remained costly and skill-heavy for casual creators and content teams.",
    ),
    "cosyvoice": _mk(
        "Open Chinese TTS and voice cloning—local speech stacks for agents and media.",
        "CosyVoice-class models enable on-prem voice without cloud lock-in.",
        "Chinese voice quality and cloning drove open-source speech adoption.",
        "Teams needed controllable TTS for assistants and dubbing in regulated regions.",
    ),
    "kling-wanxiang-kolors": _mk(
        "Chinese text-to-image and video models compete with global diffusion stacks.",
        "Domestic creative models target local language, culture, and compliance needs.",
        "Global SD/Midjourney flows were not enough for Chinese-language prompts.",
        "Platforms needed sovereign generative media for marketing and entertainment.",
    ),
    "安全与治理": _mk(
        "Red teaming, policy filters, and audit logs become standard for LLM rollouts.",
        "Security and governance programs wrap models, prompts, and tool permissions.",
        "Incidents from prompt injection and data leakage escalated executive attention.",
        "CISOs required controls comparable to traditional application security.",
    ),
    "推理基础设施": _mk(
        "vLLM, speculative decoding, and KV cache optimization slash serving costs.",
        "Inference stacks mature—throughput and latency drive unit economics.",
        "Training buzz shifted to serving billions of tokens profitably.",
        "Platforms needed SLO-driven serving—not only notebook latency.",
    ),
    "llama-4-qwen3-glm-4-5-等": _mk(
        "Open-weight families keep iterating—Llama 4, Qwen3, GLM-4.5, and peers.",
        "The open model race continues with multilingual and reasoning upgrades.",
        "Buyers compare checkpoints monthly for price-performance on private GPUs.",
        "Teams needed credible open alternatives to closed APIs—not single-vendor lock-in for private deployment.",
    ),
    "ai-pc": _mk(
        "NPUs and local small models—on-device inference for privacy and latency.",
        "AI PCs bundle hardware acceleration for assistants offline or hybrid.",
        "Cloud-only inference was costly and sometimes prohibited for personal data.",
        "Consumers wanted responsive copilots without always-on cloud dependence.",
    ),
    "manus": _mk(
        "Manus promises one-click complex tasks—evaluate claims against harness and benchmarks.",
        "Marketing-heavy general agents claim end-to-end automation; production still needs guardrails.",
        "Butterfly Effect's launch drove 2025 general-agent discourse.",
        "Procurement needed proof on reliability, cost, and audit—not only launch videos.",
    ),
    "dify": _mk(
        "Dify, Coze, and n8n let lines of business ship LLM bots without full engineering teams.",
        "Visual orchestration democratizes RAG and agent prototypes—governance still required.",
        "Demand outpaced specialist ML headcount in enterprises.",
        "Citizen developers needed guardrailed templates—not raw API keys alone.",
    ),
}

SUB_EN_BY_ID: dict[str, str] = {
    "kling-wanxiang-kolors": "Kling · Wanxiang · Kolors",
    "dify": "Dify · Coze · n8n",
    "manus": "Manus",
    "skills": "Agent Skills",
    "claude-code": "Claude Code",
    "multi-agent": "Multi-Agent",
    "harness": "Harness",
    "安全与治理": "Security & Governance",
    "推理基础设施": "Inference Stack",
    "llama-4-qwen3-glm-4-5-等": "Llama 4 · Qwen3 · GLM",
    "openai-o3": "OpenAI o3",
    "hermes-agent": "Hermes Agent",
    "agent-框架成熟化": "LangGraph · CrewAI",
    "context-engineering": "Context Engineering",
}

HEADLINE_EN_FIX: dict[str, str] = {
    "商业-expert-system-与-xcon": "Commercial Expert Systems",
    "数字孪生-digital-twin": "Digital Twin",
    "agent-热潮": "Autonomous Agent Wave",
    "rag-产业化": "Industrialized RAG",
    "中国大模型元年": "China LLM Wave",
    "幻觉-hallucination": "Hallucination",
    "agent-框架成熟化": "Agent Framework Maturity",
    "kling-wanxiang-kolors": "Kling · Wanxiang · Kolors",
    "dify": "Dify · Coze · n8n",
    "安全与治理": "Security & Governance",
    "推理基础设施": "Inference Infrastructure",
    "llama-4-qwen3-glm-4-5-等": "Open Models (Llama 4, Qwen3, GLM)",
    "manus": "Manus",
    "skills": "Agent Skills",
    "owl-web-ontology-language": "OWL Web Ontology Language",
    "ontology": "OWL Web Ontology Language",
    "palantir": "Palantir",
}

HEADLINE_BY_ID: dict[str, tuple[str, str]] = {
    "商业-expert-system-与-xcon": ("Commercial Expert Systems", "XCON"),
    "数字孪生-digital-twin": ("Digital Twin", ""),
    "agent-热潮": ("Agent Wave", ""),
    "rag-产业化": ("RAG Industrialization", ""),
    "中国大模型元年": ("China LLM Wave", ""),
    "幻觉-hallucination": ("Hallucination", ""),
    "agent-框架成熟化": ("Agent Framework Maturity", ""),
    "kling-wanxiang-kolors": ("Kling · Wanxiang · Kolors", "Video"),
    "dify": ("Dify · Coze · n8n", ""),
    "安全与治理": ("Security & Governance", ""),
    "推理基础设施": ("Inference Infrastructure", ""),
    "llama-4-qwen3-glm-4-5-等": ("Llama 4 · Qwen3 · GLM-4.5", ""),
    "manus": ("Manus", ""),
    "skills": ("Agent Skills", "Anthropic"),
    "owl-web-ontology-language": ("OWL Web Ontology Language", "OWL"),
    "ontology": ("OWL Web Ontology Language", "OWL"),
    "palantir": ("Palantir", "Foundry · AIP"),
    "palantir-foundry": ("Palantir", "Foundry · AIP"),
    "vae": ("VAE", "Variational Autoencoder"),
    "gpt-1": ("GPT-1", "Generative Pre-trained Transformer"),
    "t5": ("T5", "Text-to-Text Transfer Transformer"),
}

SECONDARY_ZH_TO_EN: dict[str, str] = {
    "业务规则管理": "Business Rules Management",
    "知识图谱": "Knowledge Graph",
    "特征工程": "Feature Engineering",
    "湖仓": "Data Lakehouse",
    "企业本体": "Enterprise Ontology",
    "CTR 预测": "CTR Prediction",
    "生成式预训练": "Generative Pre-Training",
    "对齐流水线": "Alignment Pipeline",
    "Claude 3 路线": "Claude 3 Line",
    "开源权重浪潮": "Open-Weights Wave",
    "2024 Realtime 语音": "Realtime Voice",
    "视频": "Video",
    "数据产品": "Data Products",
}

TYPE_LABEL_EN: dict[str, str] = {
    "学术": "Academic",
    "产品": "Product",
    "工程模式": "Engineering pattern",
    "学术 · 工程模式": "Academic · Engineering",
    "产品 / 学术": "Product · Academic",
    "工程模式 / 产品": "Engineering · Product",
    "概念": "Concept",
    "现象": "Phenomenon",
}


def _translate_type_label(raw: str) -> str:
    raw = (raw or "").strip()
    if not raw or _english_enough(raw):
        return raw[:80] if raw else "Concept"
    for zh, en in TYPE_LABEL_EN.items():
        if zh in raw:
            raw = raw.replace(zh, en)
    if _has_cjk(raw):
        return "Concept"
    return raw[:80]


def _translate_chain(s: str) -> str:
    s = _strip_md(s)
    if not s or _english_enough(s):
        return s[:200]
    s = s.replace("符号主义", "Symbolic AI")
    s = s.replace("专家系统", "Expert Systems")
    s = s.replace("神经网络", "neural nets")
    s = s.replace("与今日", "today")
    s = s.replace("并存", "coexist")
    s = s.replace("见", "see")
    if _has_cjk(s):
        return s[:80]
    return s[:200]


def _latin_tokens(s: str) -> str:
    parts = re.findall(r"[A-Za-z][A-Za-z0-9.+-]*", s or "")
    return ", ".join(parts) if parts else ""


def _fix_sub_en(ep: dict[str, Any]) -> dict[str, Any]:
    eid = ep.get("id", "")
    if eid in SUB_EN_BY_ID:
        ep["sub"] = SUB_EN_BY_ID[eid]
    elif _has_cjk(ep.get("sub", "")):
        ep["sub"] = ep.get("headlineEn") or ep["sub"]
    return ep


def _fix_headline_secondary(ep: dict[str, Any]) -> dict[str, Any]:
    eid = ep.get("id", "")
    fix = HEADLINE_BY_ID.get(eid)
    if fix:
        ep["headlineEn"], sec = fix
        if sec and not ep.get("nameSecondary"):
            ep["nameSecondary"] = sec
    elif _has_cjk(ep.get("headlineEn", "")):
        latin = _latin_tokens(ep["headlineEn"])
        if latin:
            ep["headlineEn"] = latin
    sec = (ep.get("nameSecondary") or "").strip()
    if sec and _has_cjk(sec):
        ep["nameSecondary"] = SECONDARY_ZH_TO_EN.get(sec, _latin_tokens(sec))
    return ep


def _dedupe_fields(ep: dict[str, Any]) -> dict[str, Any]:
    sc = (ep.get("scenarioEn") or "").strip()
    th = (ep.get("en") or "").strip()
    if sc and th and sc == th:
        ep["en"] = ""
    if not ep.get("scenarioEn") and th:
        ep["scenarioEn"] = th
        ep["en"] = ""
    if not ep.get("scenarioZh") and ep.get("scenarioEn"):
        pass
    bg_en = (ep.get("bgEn") or "").strip()
    bg = (ep.get("bg") or "").strip()
    if bg_en and bg and bg_en == bg:
        ep["bgEn"] = ""
    pr_en = (ep.get("problemEn") or "").strip()
    pr = (ep.get("problem") or "").strip()
    if pr_en and pr and pr_en == pr:
        ep["problemEn"] = ""
    return ep


def _normalize_subs(ep: dict[str, Any]) -> dict[str, Any]:
    subs = ep.get("subs")
    if not subs:
        return ep
    out = []
    for s in subs:
        en = (s.get("en") or "").strip()
        zh = (s.get("zh") or "").strip()
        if _has_cjk(en) and not zh:
            zh = _strip_md(en)
            parts = re.split(r"\s*/\s*", en, maxsplit=1)
            en = parts[0].strip() if parts else ep.get("headlineEn", "Concept")
            if "（" in en:
                en = en.split("（", 1)[0].strip()
        if _has_cjk(en):
            en = ep.get("headlineEn", "Concept")
        if not zh:
            zh = zh or ""
        out.append({"en": en[:120], "zh": zh[:160]})
    ep["subs"] = out[:3]
    return ep


def _apply_screen_patch(ep: dict[str, Any]) -> dict[str, Any]:
    eid = ep.get("id", "")
    if eid in HEADLINE_EN_FIX:
        ep["headlineEn"] = HEADLINE_EN_FIX[eid]
    patch = SCREEN_BY_ID.get(eid)
    if patch:
        for k, v in patch.items():
            if v:
                ep[k] = v
    for field in ("scenarioEn", "en", "bgEn", "problemEn"):
        val = ep.get(field, "")
        if val and _has_cjk(val):
            ep[field] = ""
    if not ep.get("scenarioEn"):
        h = ep.get("headlineEn", "Concept")
        ep["scenarioEn"] = f"Industry context for {h}—see presenter notes for the Chinese scenario."
    if not ep.get("en"):
        ep["en"] = ""
    if not ep.get("bgEn"):
        ep["bgEn"] = (
            f"Background forces that made {ep.get('headlineEn', 'this concept')} salient at this time."
        )
    if not ep.get("problemEn"):
        ep["problemEn"] = (
            f"Before {ep.get('headlineEn', 'this topic')}, teams faced a specific gap—see CONCEPT-TIMELINE §0.3 (target gap · before)."
        )
    ep["typeLabelEn"] = _translate_type_label(ep.get("typeLabelEn", ""))
    if ep.get("chainUp"):
        ep["chainUp"] = _translate_chain(ep["chainUp"])
    if ep.get("chainOut"):
        ep["chainOut"] = _translate_chain(ep["chainOut"])
    if ep.get("peopleEn") and _has_cjk(ep["peopleEn"]):
        ep["peopleEn"] = re.sub(r"[\u4e00-\u9fff]+", "", ep["peopleEn"]).strip(" ·")[:120]
    extra = EPOCH_EXTRA.get(eid)
    if extra:
        for k, v in extra.items():
            ep[k] = v
    return ep


EPOCH_EXTRA: dict[str, dict[str, Any]] = {
    "vae": {
        "abbrevTags": ["VAE — Variational Autoencoder"],
        "subs": [
            {
                "en": "Not FFT — learned map, not fixed sine frequencies",
                "zh": "不是傅立叶变换——学地图，不是固定正弦频率",
            },
            {
                "en": "Not classic denoise — redraw plausible content",
                "zh": "不是传统降噪——重画「像真的」内容",
            },
            {
                "en": "Latent space — where Stable Diffusion later denoises",
                "zh": "潜空间——Stable Diffusion 后来在这里扩散",
            },
        ],
    },
    "gpt-1": {
        "ym": "2018.06",
        "nameSecondary": "Generative Pre-trained Transformer",
        "source": "Improving Language Understanding by Generative Pre-Training (Jun 11, 2018)",
        "abbrevTags": ["GPT — Generative Pre-trained Transformer", "2018-06-11"],
        "subs": [
            {
                "en": "Decoder-only — autoregressive next-token prediction",
                "zh": "纯 Decoder——自回归预测下一 token",
            },
            {
                "en": "Pre-train + fine-tune (2018 recipe)",
                "zh": "预训练 + 微调（2018 配方）",
            },
            {
                "en": "Roadmap start → GPT-3 · ChatGPT · GPT-4",
                "zh": "路线图起点 → GPT-3 · ChatGPT · GPT-4",
            },
        ],
    },
    "gpt-2": {
        "nameSecondary": "Unsupervised Multitask Learners",
        "source": "Language Models are Unsupervised Multitask Learners (Feb 2019)",
        "abbrevTags": ["GPT-2", "117M → 1.5B", "Zero-shot"],
        "editorialRows": [
            {
                "label": "vs GPT-1",
                "textEn": (
                    "Same decoder-only Transformer and next-token objective—but scaled up: "
                    "~117M params (GPT-1) → up to 1.5B (GPT-2); BooksCorpus → WebText (~40GB, "
                    "Reddit-curated links). GPT-1 needed task fine-tuning; GPT-2 asks what happens if you only scale."
                ),
            },
            {
                "label": "Innovation",
                "textEn": (
                    "Zero-shot multitask: no gradient updates—give a natural-language prompt and the model "
                    "continues as the answer (translation, summarization, QA). Paper title: unsupervised "
                    "multitask learners—one LM objective, many tasks emerge from scale."
                ),
            },
            {
                "label": "Why it mattered",
                "textEn": (
                    "OpenAI staged the release (124M → 355M → 774M → full 1.5B) over misuse fears—the first "
                    "mainstream AI safety debate. Showed predictable gains from scale → direct line to GPT-3 "
                    "few-shot and today's LLM race."
                ),
            },
        ],
        "subs": [
            {
                "en": "Scale — 117M → 1.5B · WebText corpus",
                "zh": "规模——117M → 1.5B · WebText 语料",
            },
            {
                "en": "Zero-shot — no fine-tune; prompt + continue",
                "zh": "零样本——不微调；提示 + 续写",
            },
            {
                "en": "Staged release — capability vs misuse risk",
                "zh": "分期发布——能力与滥用风险",
            },
        ],
    },
    "t5": {
        "nameSecondary": "Text-to-Text Transfer Transformer",
        "abbrevTags": ["T5 — Text-to-Text Transfer Transformer"],
        "editorialRows": [
            {
                "label": "Why it matters",
                "textEn": (
                    "Before T5, every benchmark (GLUE, SQuAD, …) needed its own output layer and data format. "
                    "T5 proved transfer learning at scale: pretrain once on web text, fine-tune any task as "
                    "string generation—the same code path for 80+ tasks."
                ),
            },
            {
                "label": "T5 → Prompt",
                "textEn": (
                    "No task-id or classifier head—T5 picks the job from a text prefix in the input: "
                    "translate English to German:, summarize:, cola sentence:. That prefix is the instruction. "
                    "ChatGPT-style prompting is the same idea, just in natural language."
                ),
            },
            {
                "label": "One model, all tasks",
                "textEn": (
                    "Output is always generated text: a class label is the string not acceptable; a similarity "
                    "score is 3.8. No fixed label set, no regression head—the decoder writes whatever string "
                    "the task needs. Encoder–Decoder (not BERT's heads, not GPT's continuation-only)."
                ),
            },
        ],
        "subs": [
            {
                "en": "vs BERT — encoder-only + classifier heads; T5 always generates text",
                "zh": "对比 BERT——仅 Encoder+分类头；T5 始终生成文本",
            },
            {
                "en": "vs GPT — decoder-only causal LM; T5 encoder reads full input first",
                "zh": "对比 GPT——纯 Decoder 续写；T5 的 Encoder 先看完整输入",
            },
            {
                "en": "Examples — translate: → German · cola sentence: → not acceptable · stsb → 3.8",
                "zh": "示例——translate: → 德语 · cola sentence: → not acceptable · stsb → 3.8",
            },
        ],
    },
    "中国大模型元年": {
        "nameSecondary": "2023 · Domestic LLM ecosystem",
        "source": "SuperCLUE Apr 2024 · ChinAI #264",
        "abbrevTags": ["100+ models", "SuperCLUE", "Closed · Open · Vertical"],
        "img": "ppt/reference-assets/curated/static/ref/china-llm-superclue-panorama.png",
        "imgCap": "China LLM panorama · closed-source · open weights · industry models (SuperCLUE via ChinAI)",
        "img2": "ppt/reference-assets/curated/static/ref/china-llm-superclue-leaderboard-apr2024.png",
        "img2Cap": "SuperCLUE Apr 2024 · GPT-4-Turbo vs Chinese first tier (Source: SuperCLUE)",
        "editorialRows": [
            {
                "label": "2023 wave",
                "textEn": (
                    "Post-ChatGPT rush: 100+ models in one year. Three layers—closed API models (Ernie, Qwen, "
                    "Hunyuan), open weights (GLM, Baichuan, Qwen 1.5), and vertical/industry LLMs. Not a "
                    "single winner—a product cluster for Chinese, compliance, and local deploy."
                ),
            },
            {
                "label": "SuperCLUE",
                "textEn": (
                    "Westlake-led benchmark ranks Chinese + global models on Chinese prompts—2,194 questions "
                    "(coding, reasoning, safety, role-play). AI judges (incl. GPT-4 Turbo) score 1–5; verified "
                    "against Chatbot Arena and ~94% human agreement."
                ),
            },
            {
                "label": "Gap & strength",
                "textEn": (
                    "Apr 2024: GPT-4-Turbo still ~4 pts ahead of top Chinese models—even on Chinese tasks. "
                    "But a first tier forms (Ernie, Qwen, Hunyuan, GLM-4, Baichuan3, Moonshot/Kimi). Open "
                    "source: Qwen 1.5 and ChatGLM3/Baichuan2 beat Llama 2 and Gemma on SuperCLUE."
                ),
            },
        ],
        "subs": [
            {
                "en": "Giants — Ernie · Qwen · Hunyuan",
                "zh": "大厂——文心 · 通义 · 混元",
            },
            {
                "en": "Start-ups — GLM · Baichuan · Moonshot/Kimi · DeepSeek",
                "zh": "创业——智谱 · 百川 · 月之暗面/Kimi · DeepSeek",
            },
            {
                "en": "Local stack — Chinese · compliance · on-prem API/weights",
                "zh": "本地栈——中文 · 合规 · 私有化 API/权重",
            },
        ],
    },
}


def enrich_epoch(ep: dict[str, Any], *, curated: bool = False) -> dict[str, Any]:
    if curated:
        ep = _fix_headline_secondary(dict(ep))
        ep = _fix_sub_en(ep)
        return _dedupe_fields(ep)
    ep = dict(ep)
    zh = _strip_md(ep.get("zh") or "")
    sc_zh = _strip_md(ep.get("scenarioZh") or "")
    if zh:
        ep["zh"] = zh
    if sc_zh:
        ep["scenarioZh"] = sc_zh
    elif zh:
        ep["scenarioZh"] = zh
    bg = _strip_md(ep.get("bg") or "")
    problem = _strip_md(ep.get("problem") or "")
    if bg:
        ep["bg"] = bg
    if problem:
        ep["problem"] = problem
    ep = _apply_screen_patch(ep)
    ep = _fix_headline_secondary(ep)
    ep = _fix_sub_en(ep)
    ep = _normalize_subs(ep)
    ep = _dedupe_fields(ep)
    ep["contentStatus"] = ep.get("contentStatus") or "parsed"
    return ep
