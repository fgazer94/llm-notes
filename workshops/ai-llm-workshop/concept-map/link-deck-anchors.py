#!/usr/bin/env python3
"""
Attach a primary concept-map anchor to every timeline-deck epoch (non-cover).

- Sets deckId = epochs-data.json id on the chosen node (deckAnchor=primary).
- Clears deckId/refs on legacy duplicate nodes (year-slug aliases).
- Creates minimal stub nodes when no suitable graph node exists.

Run from concept-map/:
  python3 link-deck-anchors.py && python3 enrich-graph.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSHOP = ROOT.parent
GRAPH = ROOT / "graph.json"
EPOCHS_JSON = WORKSHOP / "timeline-deck" / "epochs-data.json"

# epoch id -> graph node id (overrides auto match)
ANCHOR_BY_EPOCH: dict[str, str] = {
    "artificial-intelligence": "1956",
    "expert-system": "expert-system",
    "knowledge-graph": "kg",
    "palantir": "palantir-foundry",
    "owl-web-ontology-language": "ontology",
    "deep-learning": "2012",
    "word2vec": "2013",
    "knowledge-distillation": "2015",
    "transformer": "transformer",
    "scaling-laws": "scaling-laws",
    "gpt-3": "gpt-3",
    "rag": "rag",
    "lora": "lora-qlora",
    "clip": "2021-clip",
    "react": "react",
    "chatgpt": "chatgpt",
    "stable-diffusion": "2022-sd",
    "chain-of-thought": "chain-of-thought",
    "function-calling": "function-calling",
    "code-interpreter": "2023-sandbox",
    "gpt-4": "2023-gpt4",
    "gpt-4o": "2024-4o",
    "openai-o1": "openai-o1",
    "deepseek-r1": "deepseek-r1",
    "openclaw": "openclaw",
    "hermes-agent": "2026-hermes",
    "rag-产业化": "agentic-rag",
    "agent-框架成熟化": "langgraph",
    "multi-agent": "crewai",
    "microsoft-copilot": "github-copilot",
    "推理基础设施": "sglang",
    "llama-4-qwen3-glm-4-5-等": "llama",
    "switch-transformer": "moe",
    "stable-diffusion": "2022-sd",
}


def ym_to_float(ym: str) -> float:
    parts = str(ym).split(".")
    y = int(parts[0])
    mo = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
    return y + mo / 12.0


def era_from_ym(ym: str) -> str:
    y = ym_to_float(ym)
    if y < 2006:
        return "part-0"
    if y < 2017:
        return "part-1"
    if y < 2022:
        return "part-2"
    if y < 2024:
        return "part-3"
    return "part-4"


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def pick_anchor_node_id(epoch: dict, node_ids: set[str]) -> str | None:
    eid = epoch["id"]
    if eid in ANCHOR_BY_EPOCH:
        return ANCHOR_BY_EPOCH[eid]
    if eid in node_ids:
        return eid
    sub = norm(epoch.get("sub") or "")
    headline = norm(epoch.get("headlineEn") or "")
    for nid in node_ids:
        if norm(nid) == sub or norm(nid) == headline:
            return nid
    return None


def stub_from_epoch(epoch: dict) -> dict:
    label = epoch.get("headlineEn") or epoch.get("sub") or epoch["id"]
    zh = epoch.get("headlineZh") or ""
    ym = str(epoch.get("ym") or "")
    tier = epoch.get("tier") or "key"
    if tier not in ("core", "key", "ref", "sub"):
        tier = "key"
    summary = (epoch.get("en") or epoch.get("scenarioEn") or "")[:280]
    return {
        "id": epoch["id"],
        "label": label,
        "labelZh": zh,
        "displayLabel": label,
        "era": era_from_ym(ym) if ym else "part-4",
        "firstSeenYm": ym,
        "firstSeen": ym_to_float(ym) if ym else None,
        "tier": tier,
        "deckId": epoch["id"],
        "deckAnchor": "primary",
        "storyline": "deck-sync",
        "summary": summary,
    }


def main() -> None:
    if not GRAPH.exists() or not EPOCHS_JSON.exists():
        print("Missing graph.json or epochs-data.json", file=sys.stderr)
        raise SystemExit(1)

    graph = json.loads(GRAPH.read_text(encoding="utf-8"))
    epochs = json.loads(EPOCHS_JSON.read_text(encoding="utf-8"))
    nodes: list[dict] = graph.setdefault("nodes", [])
    node_by_id = {n["id"]: n for n in nodes}
    node_ids = set(node_by_id)

    epoch_rows = [(i, ep) for i, ep in enumerate(epochs) if ep.get("type") != "cover"]
    primary_node_for_epoch: dict[str, str] = {}
    created = 0

    used_anchor_nodes: dict[str, str] = {}

    for _i, ep in epoch_rows:
        eid = ep["id"]
        anchor_nid = pick_anchor_node_id(ep, node_ids)
        if anchor_nid and anchor_nid not in node_by_id:
            anchor_nid = None
        if anchor_nid and anchor_nid in used_anchor_nodes:
            print(
                f"warn: node {anchor_nid} already anchors {used_anchor_nodes[anchor_nid]}; "
                f"stub for {eid}",
                file=sys.stderr,
            )
            anchor_nid = None
        if not anchor_nid:
            if eid in node_by_id:
                anchor_nid = eid
            else:
                stub = stub_from_epoch(ep)
                nodes.append(stub)
                node_by_id[stub["id"]] = stub
                node_ids.add(stub["id"])
                anchor_nid = stub["id"]
                created += 1
        primary_node_for_epoch[eid] = anchor_nid
        used_anchor_nodes[anchor_nid] = eid

    cleared = 0
    for n in nodes:
        n.pop("refs", None)
        had = n.pop("deckId", None)
        n.pop("deckAnchor", None)
        if had:
            cleared += 1

    for eid, anchor_nid in primary_node_for_epoch.items():
        n = node_by_id[anchor_nid]
        n["deckId"] = eid
        n["deckAnchor"] = "primary"
        ym = n.get("firstSeenYm")
        ep = next(ep for _i, ep in epoch_rows if ep["id"] == eid)
        if not ym and ep.get("ym"):
            n["firstSeenYm"] = str(ep["ym"])
        if n.get("firstSeen") is None and n.get("firstSeenYm"):
            n["firstSeen"] = ym_to_float(str(n["firstSeenYm"]))
        if not n.get("era") and n.get("firstSeenYm"):
            n["era"] = era_from_ym(str(n["firstSeenYm"]))

    graph["deckAnchorPolicy"] = (
        "One primary node per epoch: deckId = epochs-data.json id; "
        "run enrich-graph.py for refs.deckIndex."
    )
    GRAPH.write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"link-deck-anchors: {len(primary_node_for_epoch)} epochs anchored, "
        f"{created} stubs created, cleared {cleared} old deckId fields"
    )
    print("Next: python3 enrich-graph.py")


if __name__ == "__main__":
    main()
