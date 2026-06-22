#!/usr/bin/env python3
"""Expand graph.json: domain hubs + intra-domain semantic clusters (option C)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRAPH = ROOT / "graph.json"

# Primary storyline / milestone hubs per COVERAGE domain
DOMAIN_HUBS: dict[str, list[str]] = {
    "模型与训练": ["gpt-3", "transformer", "chatgpt", "open-weights", "sft"],
    "企业数据-本体与-palantir-线": ["rag", "embedding", "kg"],
    "llm-使用层": ["token", "context-window", "prompt-engineering", "chatgpt"],
    "rag-与知识工程": ["rag", "embedding", "chunking", "hybrid-search"],
    "agent-工具与协议": ["agent", "function-calling", "react", "mcp"],
    "推理与-thinking": ["test-time-compute", "openai-o1", "deepseek-r1"],
    "低代码-工作流与-auto-产品": ["agent", "rag", "harness"],
    "产品形态": ["chatgpt", "agent", "openclaw"],
    "基础设施与治理": ["harness", "open-weights", "l3-deployment-tiers"],
}

# Intra-domain clusters (peer concepts → related mesh + optional hub)
DOMAIN_CLUSTERS: dict[str, list[tuple[str, list[str]]]] = {
    "rag-与知识工程": [
        ("vectordb", ["pinecone", "milvus", "qdrant", "weaviate", "chroma", "pgvector", "faiss"]),
        ("framework", ["langchain", "llamaindex"]),
        ("retrieval-tech", ["hyde", "multi-query", "query-rewriting"]),
        ("eval", ["ragas", "llm-as-judge", "黄金集"]),
        ("doc-pipeline", ["pdf", "表格", "扫描件", "文档质量", "csv-text-to-sql"]),
    ],
    "agent-工具与协议": [
        ("framework", ["langgraph", "crewai", "autogen", "ag2", "openai-agents", "swarm"]),
        ("openai-stack", ["openai-assistants", "threads", "runs", "runnable", "lcel"]),
        ("planning", ["plan-and-execute", "规划器-执行器", "workflow"]),
        ("tools", ["claude-tool", "computer-use", "rpa"]),
        ("interop", ["a2a"]),
    ],
    "模型与训练": [
        ("frontier", ["claude", "gemini", "qwen", "chatglm", "glm", "mistral", "mixtral"]),
        ("open", ["llama", "meta", "deepseek-v3"]),
        ("train", ["lora-qlora", "全参微调", "领域微调", "蒸馏", "constitutional-ai"]),
        ("arch", ["moe", "多模态", "长上下文"]),
    ],
    "产品形态": [
        ("ide", ["cursor", "windsurf", "github-copilot", "cody", "claude-code", "cli-agent"]),
        ("assistant", ["perplexity", "microsoft-copilot", "m365"]),
        ("china-channel", ["企业微信-智能助手", "微信渠道", "钉钉", "飞书"]),
        ("gateway", ["openclaw-gateway"]),
    ],
    "企业数据-本体与-palantir-线": [
        ("palantir", ["palantir-foundry", "gotham", "aip", "ontology", "object", "link", "action"]),
        ("kg", ["kg", "graphrag"]),
    ],
    "低代码-工作流与-auto-产品": [
        ("platform", ["dify", "coze", "fastgpt", "bisheng", "maxkb", "ragflow"]),
        ("automation", ["n8n", "zapier", "make-ai", "企业选型"]),
    ],
    "基础设施与治理": [
        ("inference", ["vllm", "ollama", "tgi", "sglang"]),
        ("observability", ["langfuse", "langsmith", "langfuse-langsmith"]),
        ("safety", ["guardrails", "llama-guard", "安全护栏", "合规", "等保", "行业监管"]),
        ("ops", ["成本归因", "本地跑开源权重"]),
    ],
    "llm-使用层": [
        ("sampling", ["temperature", "top-p"]),
        ("output", ["structured-output", "json-mode"]),
        ("risk", ["prompt-injection", "越狱", "pii"]),
        ("reasoning", ["chain-of-thought-cot"]),
    ],
}

# Extra semantic bridges (not pure timeline)
EXTRA_EDGES: list[tuple[str, str, str, str]] = [
    ("测试时计算", "test-time-compute", "parallel", "同义节点"),
    ("o3", "openai-o1", "related", "OpenAI 推理线"),
    ("claude", "chatgpt", "parallel", "闭源旗舰"),
    ("gemini", "chatgpt", "parallel", "闭源旗舰"),
    ("qwen", "open-weights", "part_of", "开源/国产权重"),
    ("deepseek-v3", "gpt-3", "related", "规模模型"),
    ("perplexity", "rag", "related", "搜索+RAG 产品"),
    ("microsoft-copilot", "chatgpt", "related", "企业助手"),
    ("dify", "rag", "depends_on", "低代码 RAG"),
    ("ragflow", "rag", "depends_on", "RAG 工作流"),
    ("langgraph", "agent", "part_of", "Agent 编排"),
    ("crewai", "agent", "part_of", "多 Agent"),
    ("vllm", "open-weights", "depends_on", "本地推理"),
    ("langfuse", "harness", "related", "可观测 ≠ Harness"),
    ("ontology", "embedding", "related", "结构化 vs 向量"),
    ("kg", "graphrag", "related", "图检索栈"),
]


def edge_key(fr: str, to: str, typ: str) -> tuple[str, str, str]:
    return (fr, to, typ)


def add_edge(
    seen: set[tuple[str, str, str]],
    edges: list[dict],
    fr: str,
    to: str,
    typ: str,
    label: str,
    source: str,
    node_ids: set[str],
) -> bool:
    if fr == to or fr not in node_ids or to not in node_ids:
        return False
    k = edge_key(fr, to, typ)
    if k in seen:
        return False
    seen.add(k)
    edges.append(
        {"from": fr, "to": to, "type": typ, "label": label, "source": source}
    )
    return True


def clique_edges(
    seen: set,
    edges: list,
    ids: list[str],
    typ: str,
    label: str,
    source: str,
    node_ids: set[str],
) -> int:
    n = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            if add_edge(seen, edges, ids[i], ids[j], typ, label, source, node_ids):
                n += 1
    return n


def main() -> None:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    node_ids = {n["id"] for n in g["nodes"]}
    by_id = {n["id"]: n for n in g["nodes"]}
    edges = list(g.get("edges", []))
    seen = {edge_key(e["from"], e["to"], e["type"]) for e in edges}
    added = 0

    # 1) Domain → storyline hub stars
    for n in g["nodes"]:
        dom = n.get("domain")
        if not dom or dom not in DOMAIN_HUBS:
            continue
        for hub in DOMAIN_HUBS[dom]:
            if add_edge(
                seen,
                edges,
                n["id"],
                hub,
                "related",
                f"§{dom[:8]}… → 主线",
                "domain-hub",
                node_ids,
            ):
                added += 1

    # 2) Intra-domain cluster cliques
    for dom, clusters in DOMAIN_CLUSTERS.items():
        for _name, members in clusters:
            present = [m for m in members if m in node_ids]
            added += clique_edges(
                seen,
                edges,
                present,
                "related",
                "同簇关联",
                "domain-cluster",
                node_ids,
            )

    # 3) Full intra-domain mesh among COVERAGE nodes (peer related)
    by_dom: dict[str, list[str]] = {}
    for n in g["nodes"]:
        dom = n.get("domain")
        if dom:
            by_dom.setdefault(dom, []).append(n["id"])
    for dom, ids in by_dom.items():
        added += clique_edges(
            seen,
            edges,
            sorted(ids),
            "related",
            "同域共现",
            "domain-mesh",
            node_ids,
        )

    # 4) Extra semantic bridges
    for fr, to, typ, label in EXTRA_EDGES:
        if add_edge(seen, edges, fr, to, typ, label, "semantic-bridge", node_ids):
            added += 1

    g["edges"] = edges
    GRAPH.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Added {added} edges; total {len(edges)}")


if __name__ == "__main__":
    main()
