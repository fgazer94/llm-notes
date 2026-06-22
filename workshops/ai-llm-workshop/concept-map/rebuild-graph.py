#!/usr/bin/env python3
"""Rebuild graph.json: English labels, storyline + ◆ + key-noun coverage only."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSHOP = ROOT.parent
GRAPH = ROOT / "graph.json"
STORYLINE_NODES = ROOT / "_archive/legacy-pipeline/knowledge/nodes.json"
STORYLINE_EDGES = ROOT / "_archive/legacy-pipeline/knowledge/edges.json"
CURATED = WORKSHOP / "timeline-deck" / "epochs-curated.json"

# Not key nouns for concept map (STORYLINE P0/P2 padding)
DROP_STORYLINE_IDS = {"business-digitalization", "web-search"}

APPENDIX_D_IDS = {
    "1956", "1976", "2012", "2013", "2015", "2017", "2020-scaling", "2020-gpt3",
    "2020-rag", "2021-clip", "2022-cot", "2022-sd", "2022-react", "2022-chatgpt",
    "2023-gpt4", "2023-tools", "2023-sandbox", "2024-4o", "2024-o1", "2024-mcp",
    "2025-r1", "2026-openclaw", "2026-hermes",
}

# COVERAGE: key nouns only (frameworks, models, techniques, products)
KEEP_COVERAGE_IDS = {
    "a2a",
    "agentic-rag",
    "ag2",
    "autogen",
    "chain-of-thought",
    "chatglm",
    "chroma",
    "claude",
    "claude-code",
    "claude-tool",
    "computer-use",
    "constitutional-ai",
    "coze",
    "crewai",
    "cursor",
    "deepseek-v3",
    "dify",
    "faiss",
    "gemini",
    "github-copilot",
    "glm",
    "graphrag",
    "hyde",
    "langchain",
    "langfuse",
    "langgraph",
    "langsmith",
    "llama",
    "llamaindex",
    "llamaindex-agents",
    "lora-qlora",
    "milvus",
    "mistral",
    "mixtral",
    "moe",
    "multi-query",
    "ollama",
    "ontology",
    "openai-agents",
    "openai-assistants",
    "palantir-foundry",
    "perplexity",
    "pgvector",
    "pinecone",
    "plan-and-execute",
    "qdrant",
    "query-rewriting",
    "qwen",
    "ragas",
    "sglang",
    "tgi",
    "vllm",
    "weaviate",
    "kg",
}

ORG_IDS = {
    "openai",
    "anthropic",
    "google",
    "alibaba",
    "baidu",
    "microsoft",
    "deepseek",
}

COVERAGE_EN: dict[str, tuple[str, str]] = {
    # id -> (label EN, labelZh)
    "chain-of-thought": ("Chain-of-Thought", "思维链 CoT"),
    "agentic-rag": ("Agentic RAG", "代理式 RAG"),
    "deepseek-v3": ("DeepSeek-V3", "DeepSeek V3"),
    "lora-qlora": ("LoRA / QLoRA", "LoRA/QLoRA"),
    "llamaindex-agents": ("LlamaIndex Agents", "LlamaIndex Agents"),
    "openai-assistants": ("OpenAI Assistants API", "Assistants API"),
    "openai-agents": ("OpenAI Agents SDK", "Agents SDK"),
    "claude-tool": ("Claude Tool Use", "Claude 工具调用"),
    "computer-use": ("Computer Use", "计算机使用"),
    "plan-and-execute": ("Plan-and-Execute", "规划-执行"),
    "constitutional-ai": ("Constitutional AI", "宪法 AI"),
    "query-rewriting": ("Query Rewriting", "查询改写"),
    "multi-query": ("Multi-Query", "多查询"),
    "kg": ("Knowledge Graph", "知识图谱"),
    "glm": ("GLM", "智谱 GLM"),
    "qwen": ("Qwen", "通义千问"),
    "chatglm": ("ChatGLM", "ChatGLM"),
}

DOMAIN_HUB: dict[str, list[str]] = {
    "模型与训练": ["gpt-3", "transformer", "open-weights"],
    "rag-与知识工程": ["rag", "embedding"],
    "agent-工具与协议": ["agent", "function-calling", "mcp"],
    "企业数据-本体与-palantir-线": ["kg", "rag"],
    "产品形态": ["chatgpt", "agent"],
    "基础设施与治理": ["harness", "open-weights"],
    "低代码-工作流与-auto-产品": ["rag", "agent"],
}

STORYLINE_APPENDIX_BRIDGE = [
    ("expert-system", "1976", "related"),
    ("deep-learning", "2012", "related"),
    ("embedding", "2013", "related"),
    ("transformer", "2017", "related"),
    ("scaling-laws", "2020-scaling", "related"),
    ("gpt-3", "2020-gpt3", "related"),
    ("rag", "2020-rag", "related"),
    ("chatgpt", "2022-chatgpt", "related"),
    ("react", "2022-react", "related"),
    ("function-calling", "2023-tools", "related"),
    ("openai-o1", "2024-o1", "related"),
    ("deepseek-r1", "2025-r1", "related"),
    ("mcp", "2024-mcp", "related"),
    ("openclaw", "2026-openclaw", "related"),
    ("test-time-compute", "2022-cot", "related"),
    ("chain-of-thought", "test-time-compute", "leads_to"),
    ("graphrag", "rag", "parallel"),
    ("agentic-rag", "rag", "part_of"),
    ("langgraph", "agent", "part_of"),
    ("crewai", "agent", "part_of"),
    ("langchain", "rag", "related"),
    ("llamaindex", "rag", "related"),
]

ORG_EDGES = [
    ("openai", "gpt-3", "part_of"),
    ("openai", "chatgpt", "part_of"),
    ("openai", "2020-gpt3", "related"),
    ("openai", "openai-assistants", "part_of"),
    ("openai", "openai-agents", "part_of"),
    ("openai", "openai-o1", "part_of"),
    ("anthropic", "claude", "part_of"),
    ("anthropic", "claude-tool", "part_of"),
    ("anthropic", "claude-code", "part_of"),
    ("anthropic", "constitutional-ai", "part_of"),
    ("anthropic", "skills", "related"),
    ("google", "gemini", "part_of"),
    ("alibaba", "qwen", "part_of"),
    ("deepseek", "deepseek-v3", "part_of"),
    ("deepseek", "deepseek-r1", "part_of"),
    ("deepseek", "2025-r1", "related"),
]

ORG_NODE_DEFS = [
    ("openai", "OpenAI", "OpenAI"),
    ("anthropic", "Anthropic", "Anthropic"),
    ("google", "Google", "谷歌"),
    ("alibaba", "Alibaba Cloud", "阿里云"),
    ("baidu", "Baidu", "百度"),
    ("microsoft", "Microsoft", "微软"),
    ("deepseek", "DeepSeek", "深度求索"),
]

CLUSTER_EDGES = [
    ("pinecone", "milvus", "related"),
    ("milvus", "qdrant", "related"),
    ("qdrant", "weaviate", "related"),
    ("chroma", "pgvector", "related"),
    ("faiss", "embedding", "related"),
    ("vllm", "ollama", "parallel"),
    ("autogen", "ag2", "related"),
    ("mistral", "mixtral", "related"),
]


def en_label(nid: str, fallback: str = "") -> tuple[str, str]:
    if nid in COVERAGE_EN:
        return COVERAGE_EN[nid]
    if fallback:
        en = fallback
    else:
        en = " ".join(w.capitalize() for w in nid.replace("-", " ").split())
    return en, ""


def load_storyline_nodes() -> list[dict]:
    raw = json.loads(STORYLINE_NODES.read_text(encoding="utf-8"))
    out = []
    for n in raw["nodes"]:
        if n["id"] in DROP_STORYLINE_IDS:
            continue
        node = {k: v for k, v in n.items() if k not in ("labelEn",)}
        node["label"] = n["label"]
        node["labelZh"] = n.get("labelZh", "")
        node["displayLabel"] = n["label"]
        out.append(node)
    return out


def load_appendix_nodes() -> list[dict]:
    curated = json.loads(CURATED.read_text(encoding="utf-8"))
    out = []
    for ep in curated:
        eid = ep.get("id", "")
        if eid not in APPENDIX_D_IDS:
            continue
        en = ep.get("headlineEn") or eid
        zh = ep.get("headlineZh") or ""
        ym = str(ep.get("ym", "2020"))
        out.append(
            {
                "id": eid,
                "label": en,
                "labelZh": zh,
                "displayLabel": en,
                "era": _era(ym),
                "firstSeenYm": ym,
                "tier": "core",
                "appendixD": True,
                "deckId": eid,
                "summary": (ep.get("en") or "")[:280],
            }
        )
    return out


def _era(ym: str) -> str:
    y = float(ym.split(".")[0]) if ym else 2020
    if y < 2006:
        return "part-0"
    if y < 2017:
        return "part-1"
    if y < 2022:
        return "part-2"
    if y < 2024:
        return "part-3"
    return "part-4"


def load_coverage_nodes(existing: dict[str, dict]) -> list[dict]:
    out = []
    for nid in sorted(KEEP_COVERAGE_IDS):
        base = existing.get(nid, {})
        pair = COVERAGE_EN.get(nid)
        en = (pair[0] if pair else None) or base.get("label") or en_label(nid)[0]
        if _is_cjk(en):
            en = en_label(nid)[0]
        zh = (pair[1] if pair else "") or base.get("labelZh") or ""
        out.append(
            {
                "id": nid,
                "label": en,
                "labelZh": zh,
                "displayLabel": en,
                "tier": "coverage",
                "coverageTier": "S",
                "domain": base.get("domain"),
                "summary": base.get("summary", ""),
            }
        )
    return out


def _is_cjk(s: str) -> bool:
    return any("\u4e00" <= c <= "\u9fff" for c in s)


def load_org_nodes() -> list[dict]:
    return [
        {
            "id": oid,
            "label": en,
            "labelZh": zh,
            "displayLabel": en,
            "tier": "org",
            "summary": "",
        }
        for oid, en, zh in ORG_NODE_DEFS
    ]


def add_edge(edges: list, seen: set, fr: str, to: str, typ: str, label: str, src: str) -> None:
    if fr == to:
        return
    k = (fr, to, typ)
    if k in seen:
        return
    seen.add(k)
    edges.append({"from": fr, "to": to, "type": typ, "label": label, "source": src})


def main() -> None:
    old = json.loads(GRAPH.read_text(encoding="utf-8"))
    by_id = {n["id"]: n for n in old["nodes"]}

    nodes = load_storyline_nodes() + load_appendix_nodes() + load_org_nodes()
    node_ids = {n["id"] for n in nodes}
    nodes += [n for n in load_coverage_nodes(by_id) if n["id"] not in node_ids]
    node_ids = {n["id"] for n in nodes}

    edges: list[dict] = []
    seen: set[tuple[str, str, str]] = set()

    raw_edges = json.loads(STORYLINE_EDGES.read_text(encoding="utf-8"))["edges"]
    for e in raw_edges:
        if e["from"] in DROP_STORYLINE_IDS or e["to"] in DROP_STORYLINE_IDS:
            continue
        if e["from"] not in node_ids or e["to"] not in node_ids:
            continue
        add_edge(edges, seen, e["from"], e["to"], e["type"], e.get("label", ""), "storyline")

    for fr, to, typ in STORYLINE_APPENDIX_BRIDGE:
        add_edge(edges, seen, fr, to, typ, "", "bridge")

    for fr, to, typ in ORG_EDGES:
        if fr in node_ids and to in node_ids:
            add_edge(edges, seen, fr, to, typ, "", "org")

    for fr, to, typ in CLUSTER_EDGES:
        if fr in node_ids and to in node_ids:
            add_edge(edges, seen, fr, to, typ, "", "cluster")

    by_dom: dict[str, list[str]] = {}
    for n in nodes:
        dom = n.get("domain")
        if n["id"] in KEEP_COVERAGE_IDS and dom:
            by_dom.setdefault(dom, []).append(n["id"])

    for n in nodes:
        if n["id"] not in KEEP_COVERAGE_IDS:
            continue
        dom = n.get("domain") or ""
        hubs = DOMAIN_HUB.get(dom, ["rag"])
        for hub in hubs[:2]:
            if hub in node_ids:
                add_edge(edges, seen, n["id"], hub, "related", "keyword→hub", "coverage-hub")

    # Fix: coverage nodes may lack domain in rebuilt — map by id prefix
    for nid in KEEP_COVERAGE_IDS:
        if nid not in node_ids:
            continue
        n = next(x for x in nodes if x["id"] == nid)
        if n.get("domain"):
            continue
        if nid in {"langchain", "llamaindex", "graphrag", "agentic-rag", "chroma", "pinecone"}:
            hub = "rag"
        elif nid in {"langgraph", "crewai", "autogen", "openai-agents"}:
            hub = "agent"
        elif nid in {"claude", "gemini", "qwen", "llama", "deepseek-v3"}:
            hub = "gpt-3"
        else:
            hub = "rag"
        if hub in node_ids:
            add_edge(edges, seen, nid, hub, "related", "keyword→hub", "coverage-hub")

    nodes.sort(key=lambda n: (n.get("firstSeenYm") or n.get("firstSeen") or "9999", n["id"]))

    g = {
        "version": 3,
        "source": "graph.json",
        "labelPolicy": "en-primary: label/displayLabel=English; labelZh=Chinese",
        "description": "Storyline + Appendix D + key-noun coverage + orgs",
        "nodes": nodes,
        "edges": edges,
        "stats": {"nodes": len(nodes), "edges": len(edges)},
    }
    GRAPH.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Rebuilt {len(nodes)} nodes, {len(edges)} edges")


if __name__ == "__main__":
    main()
