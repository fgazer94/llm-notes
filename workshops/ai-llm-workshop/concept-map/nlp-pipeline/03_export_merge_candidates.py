#!/usr/bin/env python3
"""Export high-confidence NLP candidates → MERGE-CANDIDATES.md for human review."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTRACTED = ROOT / "output" / "graph-extracted.json"
MANUAL = ROOT.parent / "graph.json"
OUT_MD = ROOT / "output" / "MERGE-CANDIDATES.md"
OUT_JSON = ROOT / "output" / "merge-candidates.json"

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_RE = re.compile(r"[A-Za-z]{2,}")

# Tutorial / API surface terms — not workshop key nouns
DENY_IDS = {
    "temperature",
    "top-p",
    "aimessage",
    "api-key",
    "batch-processing",
    "chain",
    "chunk",
    "humanmessage",
    "systemmessage",
    "usermessage",
    "json-mode",
    "structured-output",
    "l1",
    "l2",
    "l3",
    "5",
    "23",
    "24",
}

DENY_LABEL_SUBSTR = (
    "message",
    "batch processing",
    "api key",
    "example",
    "see:",
    "agent↔agent",
    "agentagent",
    "备料",
    "词条加长",
    "速查",
    "在栈中的位置",
    "工作流 +",
)

GLOSSARY_DOC = "ms-langchain-glossary"

# Manual hub ids for edge scoring
KNOWN_ACRONYMS = {
    "dpo",
    "rlhf",
    "sft",
    "mcp",
    "rag",
    "cot",
    "moe",
    "lora",
    "api",
    "gpu",
}

HUB_IDS = {
    "rag",
    "agent",
    "mcp",
    "transformer",
    "gpt-3",
    "chatgpt",
    "embedding",
    "function-calling",
    "langchain",
    "openai",
    "anthropic",
    "deepseek-r1",
    "test-time-compute",
    "harness",
}


def via_set(node: dict) -> set[str]:
    return {s.get("via", "") for s in node.get("sources", [])}


def is_key_noun_label(label: str) -> bool:
    if not label or not LATIN_RE.search(label):
        return False
    if re.search(r"[（(]\s*[MSA]\s*[）)]|（S）|（M）|（A）", label):
        return False
    if CJK_RE.search(label):
        return False
    low = label.lower()
    for bad in DENY_LABEL_SUBSTR:
        if bad in low:
            return False
    if len(label) > 40 and label.upper() not in {"DPO", "RLHF", "SFT", "MCP", "RAG"}:
        return False
    if len(label.replace("-", "")) < 3 and label.upper() not in {"DPO", "MCP", "RAG"}:
        return False
    if label.count(" ") > 4:
        return False
    if label.count("/") > 1:
        return False
    return True


def has_source_doc(node: dict, doc_id: str) -> bool:
    return any(s.get("doc") == doc_id for s in node.get("sources", []))


def score_node(n: dict, manual_ids: set[str]) -> tuple[int, list[str]]:
    if n["id"] in manual_ids or n["id"] in DENY_IDS:
        return -1, []
    lab = n.get("label") or n["id"]
    if not is_key_noun_label(lab):
        return -1, ["not_key_noun"]
    reasons: list[str] = []
    score = 0
    vias = via_set(n)
    if "glossary" in vias and has_source_doc(n, GLOSSARY_DOC):
        score += 50
        reasons.append("ms_glossary")
    elif "glossary" in vias:
        score += 5
        reasons.append("glossary_other")
    if "bold" in vias:
        score += 35
        reasons.append("coverage_bold")
    if n["id"] in KNOWN_ACRONYMS or (lab := n.get("label", "")) and lab.upper() in {
        "DPO",
        "RLHF",
        "SFT",
    }:
        score += 15
        reasons.append("known_acronym")
    if "phrase" in vias:
        score += 15
        reasons.append("phrase_lexicon")
    df = n.get("docFreq", 0)
    if df >= 4:
        score += 20
        reasons.append(f"docFreq={df}")
    elif df >= 2:
        score += 10
        reasons.append(f"docFreq={df}")
    if n.get("tfidf"):
        score += 8
        reasons.append("tfidf")
    if CJK_RE.search(lab) and not re.search(r"[A-Za-z]{3,}", lab):
        return -1, ["cjk_only"]
    return score, reasons


def score_edge(
    e: dict,
    manual_ids: set[str],
    by_id: dict[str, dict],
) -> tuple[int, list[str]]:
    fr, to = e["from"], e["to"]
    if fr not in by_id or to not in by_id:
        return -1, []
    if fr not in manual_ids and to not in manual_ids:
        return -1, ["both_new"]
    if fr in manual_ids and to in manual_ids:
        return -1, ["already_manual_pair"]
    w = e.get("weight", 0)
    if w < 2:
        return -1, ["low_cooccur"]
    other = to if fr in manual_ids else fr
    other_n = by_id[other]
    lab_o = other_n.get("label", other)
    if other in manual_ids:
        pass
    elif not is_key_noun_label(lab_o):
        return -1, ["endpoint_noise"]
    lab_m = by_id[fr if fr in manual_ids else to].get("label", "")
    score = w * 5
    reasons = [f"co-occur×{w}"]
    hub = fr if fr in manual_ids else to
    if hub in HUB_IDS:
        score += 15
        reasons.append("hub")
    if has_source_doc(other_n, GLOSSARY_DOC):
        score += 10
        reasons.append("ms_glossary_peer")
    return score, reasons


def tier(score: int) -> str:
    if score >= 50:
        return "A"
    if score >= 35:
        return "B"
    return "C"


def main() -> None:
    extracted = json.loads(EXTRACTED.read_text(encoding="utf-8"))
    manual = json.loads(MANUAL.read_text(encoding="utf-8"))
    manual_ids = {n["id"] for n in manual["nodes"]}
    manual_labels = {n["id"]: n.get("label", "") for n in manual["nodes"]}
    by_id = {n["id"]: n for n in extracted["nodes"]}

    node_rows: list[dict] = []
    for n in extracted["nodes"]:
        sc, reasons = score_node(n, manual_ids)
        min_score = 40
        if "phrase" in via_set(n) and n.get("docFreq", 0) >= 3:
            min_score = 35
        if sc < min_score:
            continue
        if len(n["id"]) > 36:
            continue
        node_rows.append(
            {
                "id": n["id"],
                "label": n.get("label", n["id"]),
                "score": sc,
                "tier": tier(sc),
                "docFreq": n.get("docFreq", 0),
                "reasons": reasons,
                "vias": sorted(via_set(n)),
            }
        )
    watchlist: list[dict] = []
    for n in extracted["nodes"]:
        if n["id"] in manual_ids:
            continue
        sc, reasons = score_node(n, manual_ids)
        if sc < 0 or sc >= 40:
            continue
        lab = n.get("label", n["id"])
        if not LATIN_RE.search(lab) or CJK_RE.search(lab):
            continue
        watchlist.append(
            {
                "id": n["id"],
                "label": lab,
                "score": sc,
                "docFreq": n.get("docFreq", 0),
                "reasons": reasons,
            }
        )
    watchlist.sort(key=lambda r: (-r["score"], r["id"]))

    node_rows.sort(key=lambda r: (-r["score"], r["id"]))
    accepted_ids = {r["id"] for r in node_rows}

    edge_rows: list[dict] = []
    for e in extracted.get("edges", []):
        sc, reasons = score_edge(e, manual_ids, by_id)
        if sc < 15:
            continue
        edge_rows.append(
            {
                "from": e["from"],
                "to": e["to"],
                "fromLabel": by_id.get(e["from"], {}).get("label", e["from"]),
                "toLabel": by_id.get(e["to"], {}).get("label", e["to"]),
                "type": e.get("type", "related"),
                "score": sc,
                "reasons": reasons,
                "weight": e.get("weight"),
            }
        )
    edge_rows.sort(key=lambda r: (-r["score"], r["from"], r["to"]))

    # Gaps: manual nodes never seen in corpus
    corpus_matched = {n["id"] for n in extracted["nodes"] if n.get("matchedManual")}
    missing_corpus = sorted(manual_ids - corpus_matched)

    payload = {
        "generated": str(date.today()),
        "nodes": node_rows,
        "edges": edge_rows,
        "watchlist": watchlist[:40],
        "stats": {
            "candidate_nodes": len(node_rows),
            "candidate_edges": len(edge_rows),
            "watchlist": len(watchlist),
            "manual_nodes": len(manual_ids),
            "manual_in_corpus": len(corpus_matched),
        },
    }
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Concept Map · 待合并清单（NLP 抽取）",
        "",
        f"> 生成：`python3 03_export_merge_candidates.py` · 日期 {date.today()}",
        "> **不自动写入** [`../graph.json`](../graph.json)。勾选后改 `rebuild-graph.py` 的 `KEEP_COVERAGE_IDS` 或手工编辑。",
        "",
        "## 统计",
        "",
        f"- 手工图节点：{len(manual_ids)} · 语料中命中：{len(corpus_matched)}",
        f"- **建议新增节点**：{len(node_rows)}（Tier A≥50 · B≥35）",
        f"- **建议新增边**：{len(edge_rows)}（一端已在手工图，共现≥2）",
        f"- 机器可读：`merge-candidates.json`",
        "",
        "### 分级",
        "",
        "| Tier | 含义 |",
        "|------|------|",
        "| **A** | Glossary 标题词 / 高置信术语 |",
        "| **B** | COVERAGE 粗体 + 多文档短语命中 |",
        "",
        "---",
        "",
        "## 1. 建议新增节点",
        "",
        "| ✓ | Tier | id | label | score | docFreq | 依据 |",
        "|---|------|-----|-------|-------|---------|------|",
    ]
    for r in node_rows:
        lines.append(
            f"| [ ] | {r['tier']} | `{r['id']}` | {r['label']} | {r['score']} | "
            f"{r['docFreq']} | {', '.join(r['reasons'])} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 2. 建议新增边（连到现有主线）",
            "",
            "| ✓ | from | to | type | weight | 说明 |",
            "|---|------|-----|------|--------|------|",
        ]
    )
    for r in edge_rows[:80]:
        fr_m = "✓" if r["from"] in manual_ids else "NEW"
        to_m = "✓" if r["to"] in manual_ids else "NEW"
        lines.append(
            f"| [ ] | `{r['from']}` ({fr_m}) | `{r['to']}` ({to_m}) | "
            f"{r['type']} | {r.get('weight', '')} | {', '.join(r['reasons'])} |"
        )
    if len(edge_rows) > 80:
        lines.append(f"\n*（另有 {len(edge_rows) - 80} 条，见 `merge-candidates.json`）*")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 3. 备选观察（语料命中、未达 Tier A/B 阈值）",
            "",
            "| id | label | score | docFreq |",
            "|-----|-------|-------|---------|",
        ]
    )
    for r in watchlist[:25]:
        lines.append(f"| `{r['id']}` | {r['label']} | {r['score']} | {r['docFreq']} |")
    if len(watchlist) > 25:
        lines.append(f"\n*（另有 {len(watchlist) - 25} 条见 `merge-candidates.json` → `watchlist`）*")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 4. 手工图未在语料出现的节点（供补语料或保留）",
            "",
            "```",
            ", ".join(missing_corpus[:40]),
            ("…" if len(missing_corpus) > 40 else ""),
            "```",
            "",
            "---",
            "",
            "## 5. 合并步骤",
            "",
            "1. 勾选上表要纳入的 `id`",
            "2. 写入 [`../rebuild-graph.py`](../rebuild-graph.py) → `KEEP_COVERAGE_IDS`",
            "3. `python3 ../rebuild-graph.py && python3 ../enrich-graph.py`",
            "4. 手工边可写入 `graph.json` 或扩展 `rebuild-graph.py` 的 `CLUSTER_EDGES`",
            "",
        ]
    )

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD.name}: {len(node_rows)} nodes, {len(edge_rows)} edges")
    print(f"Wrote {OUT_JSON.name}")


if __name__ == "__main__":
    main()
