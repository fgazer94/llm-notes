#!/usr/bin/env python3
"""Export graph.json → CONCEPT-GRAPH-REVIEW.md for human review."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRAPH = ROOT / "graph.json"
OUT = ROOT / "CONCEPT-GRAPH-REVIEW.md"

TYPE_ZH = {
    "depends_on": "依赖 ↑",
    "leads_to": "引出 →",
    "parallel": "并列 ↔",
    "part_of": "子概念 ⊂",
    "related": "相关",
}

ERA_TITLES = {
    "part-0": "Part 0 · 1950s—2005",
    "part-1": "Part 1 · 2006—2016",
    "part-2": "Part 2 · 2017—2021",
    "part-3": "Part 3 · 2022—2023",
    "part-4": "Part 4 · 2024—2026",
    "no-era": "未标注时代（多为 COVERAGE 词条）",
}

ORDER_TIER = {"core": 0, "key": 1, "sub": 2, "coverage": 3}


def norm(s: str) -> str:
    s = re.sub(r"[^\w]+", " ", (s or "").lower())
    return " ".join(s.split())


def concept_line(n: dict) -> str:
    en = (n.get("label") or n.get("displayLabel") or "").strip()
    zh = (n.get("labelZh") or "").strip()
    if re.search(r"[\u4e00-\u9fff]", en) and n.get("displayLabel"):
        en = n["displayLabel"]
    title = f"**{en or n['id']}**"
    if zh and zh != en:
        title += f" · {zh}"
    meta: list[str] = []
    if n.get("firstSeenYm"):
        meta.append(str(n["firstSeenYm"]))
    if n.get("era"):
        meta.append(n["era"])
    if n.get("tier"):
        meta.append(n["tier"])
    if n.get("coverageTier"):
        meta.append(f"cov-{n['coverageTier']}")
    refs = n.get("refs") or {}
    if refs.get("deckId"):
        meta.append(f"deck:{refs['deckId']}")
    if n.get("domain") and n["domain"] != "timeline":
        meta.append(n["domain"])
    suffix = f" (`{' · '.join(meta)}`)" if meta else ""
    sid = f" `{n['id']}`" if n["id"] not in (en, zh) else ""
    return title + suffix + sid


def short_node(n: dict) -> str:
    en = (n.get("label") or n.get("displayLabel") or n["id"]).strip()
    zh = (n.get("labelZh") or "").strip()
    if zh and zh != en:
        return f"{en} · {zh}"
    return en


def find_dup_hints(nodes: list[dict]) -> list[tuple[str, list[str]]]:
    by_norm: dict[str, list[str]] = defaultdict(list)
    for n in nodes:
        for key in filter(
            None,
            [norm(n.get("label")), norm(n.get("labelZh")), norm(n.get("displayLabel"))],
        ):
            if len(key) >= 3:
                by_norm[key].append(n["id"])
    out: list[tuple[str, list[str]]] = []
    seen: set[tuple[str, ...]] = set()
    for key, ids in sorted(by_norm.items(), key=lambda x: -len(x[1])):
        uniq = sorted(set(ids))
        if len(uniq) < 2:
            continue
        tup = tuple(uniq)
        if tup in seen:
            continue
        seen.add(tup)
        out.append((key, uniq))
    return out


def main() -> None:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    node_list = g["nodes"]
    nodes = {n["id"]: n for n in node_list}
    edges = g["edges"]

    groups: dict[str, list[dict]] = defaultdict(list)
    for n in node_list:
        groups[n.get("era") or "no-era"].append(n)
    for era in groups:
        groups[era].sort(
            key=lambda n: (
                ORDER_TIER.get(n.get("tier"), 9),
                n.get("firstSeen") or 9999,
                n.get("label", ""),
            )
        )

    lines: list[str] = [
        "# AI / LLM 概念图谱 · Review 清单",
        "",
        "> **用途**：供维护者 Review 当前 `graph.json` 的节点与边。",
        "> **原则**：`label` / 图谱显示 **仅英文**；中文只在 `·` 后作对照（同一事物不拆两节点）。",
        "> **生成**：`python3 concept-map/export-graph-review.py`",
        "",
        f"- **节点**：{len(nodes)} · **边**：{len(edges)} · **可跳转年表**：{g.get('stats', {}).get('withDeck', '?')}",
        "",
        "---",
        "",
        "## 图例",
        "",
        "| 边类型 | 含义 |",
        "|--------|------|",
    ]
    for t, z in TYPE_ZH.items():
        lines.append(f"| `{t}` | {z} |")
    lines.extend(
        [
            "",
            "| 节点标记 | 含义 |",
            "|----------|------|",
            "| `core` / `key` / `sub` | 年表 ◆ / ★ / 子概念 |",
            "| `cov-M/S/A` | CONCEPT-COVERAGE 分级 |",
            "| `deck:…` | 双击可跳转年表页 |",
            "",
        ]
    )

    dups = find_dup_hints(node_list)
    if dups:
        lines.extend(["## ⚠️ 疑似重复（同义多 id，Review 时建议合并）", ""])
        for i, (key, uniq) in enumerate(dups[:50]):
            labels = [
                f"`{nid}` ({nodes[nid].get('label', '')}/{nodes[nid].get('labelZh', '')})"
                for nid in uniq[:5]
            ]
            lines.append(f"- **{key}**: {', '.join(labels)}")
        if len(dups) > 50:
            lines.append(f"- … 另有 {len(dups) - 50} 组")
        lines.append("")

    lines.extend(["---", "", "## 一、概念节点（按时代）", ""])
    for era_key in ["part-0", "part-1", "part-2", "part-3", "part-4", "no-era"]:
        if era_key not in groups:
            continue
        lines.append(f"### {ERA_TITLES.get(era_key, era_key)}")
        lines.append("")
        for n in groups[era_key]:
            lines.append(f"- {concept_line(n)}")
        lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## 二、关系边（全量）",
            "",
            "| 从（英 · 中） | 关系 | 到（英 · 中） | 说明 |",
            "|----------------|------|----------------|------|",
        ]
    )
    for e in sorted(edges, key=lambda x: (x["type"], x["from"], x["to"])):
        fr, to = nodes.get(e["from"]), nodes.get(e["to"])
        if not fr or not to:
            continue
        rel = TYPE_ZH.get(e["type"], e["type"])
        note = (e.get("label") or "")[:80]
        lines.append(f"| {short_node(fr)} | {rel} | {short_node(to)} | {note} |")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.name} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
