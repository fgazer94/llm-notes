#!/usr/bin/env python3
"""One-time bootstrap: storyline + appendix D ◆ + COVERAGE-S → graph.json."""
from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONCEPT_MAP = ROOT.parent.parent
WORKSHOP = CONCEPT_MAP.parent
TIMELINE_DECK = WORKSHOP / "timeline-deck"

_spec = importlib.util.spec_from_file_location(
    "build_concept_graph",
    ROOT / "build-concept-graph.py",
)
bc = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(bc)

CURATED = TIMELINE_DECK / "epochs-curated.json"
STORYLINE_NODES = ROOT / "knowledge" / "nodes.json"
STORYLINE_EDGES = ROOT / "knowledge" / "edges.json"
OUT = CONCEPT_MAP / "graph.json"

APPENDIX_D_IDS = {
    "1956", "1976", "2012", "2013", "2015", "2017", "2020-scaling", "2020-gpt3",
    "2020-rag", "2021-clip", "2022-cot", "2022-sd", "2022-react", "2022-chatgpt",
    "2023-gpt4", "2023-tools", "2023-sandbox", "2024-4o", "2024-o1", "2024-mcp",
    "2025-r1", "2026-openclaw", "2026-hermes",
}

CHAIN_ID_RE = re.compile(
    r"◆\s*(\d{4}(?:-[a-z0-9]+)?)|\b(20\d{2}(?:-[a-z0-9]+)?)\b",
    re.I,
)


def node_from_storyline(raw: dict) -> dict:
    en, zh, disp = bc.english_label(raw.get("label", ""), raw.get("labelZh", ""))
    ym = raw.get("firstSeenYm")
    n = {
        "id": raw["id"],
        "label": en,
        "labelZh": zh,
        "displayLabel": disp,
        "era": raw.get("era"),
        "firstSeenYm": ym,
        "firstSeen": bc.ym_to_float(ym) if ym else None,
        "tier": raw.get("tier", "key"),
        "storyline": raw.get("storyline"),
        "deckId": raw.get("deckId"),
        "coverageTier": raw.get("coverageTier"),
        "summary": raw.get("summary", ""),
    }
    return {k: v for k, v in n.items() if v is not None and v != ""}


def node_from_curated(ep: dict) -> dict:
    en = ep.get("headlineEn") or ep["id"]
    zh = ep.get("headlineZh") or ""
    en, zh, disp = bc.english_label(en, zh)
    ym = str(ep.get("ym", "2020.00"))
    return {
        "id": ep["id"],
        "label": en,
        "labelZh": zh,
        "displayLabel": disp,
        "era": bc.era_from_ym(ym),
        "firstSeenYm": ym,
        "firstSeen": bc.ym_to_float(ym),
        "tier": "core",
        "appendixD": True,
        "deckId": ep["id"],
        "summary": (ep.get("en") or ep.get("zh") or "")[:280],
    }


def coverage_s_nodes() -> list[dict]:
    bc.load_zh_to_en()
    text = bc.COVERAGE_MD.read_text(encoding="utf-8")
    idx = text.find("## 2. 总索引")
    block = text[idx : text.find("\n## 3.", idx)]
    nodes: list[dict] = []
    seen: set[str] = set()
    for sm in bc.COVERAGE_SECTION_RE.finditer(block):
        start, end = sm.end(), block.find("\n### 2.", sm.end())
        if end < 0:
            end = len(block)
        sec = block[start:end]
        dom = bc.domain_slug(sm.group(1), sm.group(2))
        for row in bc.TABLE_ROW_RE.finditer(sec):
            cell, tier_cell = row.group(1), row.group(2)
            if cell.strip() in ("概念", "------"):
                continue
            if bc.parse_coverage_tier(tier_cell) != "S":
                continue
            for piece in bc.split_concept_cell(cell):
                en, zh, disp = bc.english_label(piece)
                nid = bc.concept_id_from_name(piece) or bc._slug(en or piece)
                if not nid or nid in seen:
                    continue
                seen.add(nid)
                nodes.append(
                    {
                        "id": nid,
                        "label": en,
                        "labelZh": zh,
                        "displayLabel": disp,
                        "tier": "coverage",
                        "coverageTier": "S",
                        "domain": dom,
                        "summary": "",
                    }
                )
    return nodes


def first_chain_target(text: str, known: set[str]) -> str | None:
    if not text:
        return None
    for m in CHAIN_ID_RE.finditer(text):
        cand = (m.group(1) or m.group(2) or "").lower()
        if cand in known:
            return cand
    return None


def appendix_d_edges(epochs: list[dict], known: set[str]) -> list[dict]:
    out: list[dict] = []
    seen: set[tuple[str, str, str]] = set()
    for ep in epochs:
        eid = ep.get("id", "")
        if eid not in APPENDIX_D_IDS:
            continue
        up = first_chain_target(ep.get("chainUp", ""), known)
        if up and up != eid:
            key = (up, eid, "depends_on")
            if key not in seen:
                seen.add(key)
                out.append(
                    {
                        "from": up,
                        "to": eid,
                        "type": "depends_on",
                        "label": "Appendix D chain",
                        "source": "appendix-d",
                    }
                )
        down = first_chain_target(ep.get("chainOut", ""), known)
        if down and down != eid:
            key = (eid, down, "leads_to")
            if key not in seen:
                seen.add(key)
                out.append(
                    {
                        "from": eid,
                        "to": down,
                        "type": "leads_to",
                        "label": "Appendix D chain",
                        "source": "appendix-d",
                    }
                )
    return out


def main() -> None:
    by_id: dict[str, dict] = {}

    if STORYLINE_NODES.exists():
        data = json.loads(STORYLINE_NODES.read_text(encoding="utf-8"))
        for raw in data.get("nodes", []):
            n = node_from_storyline(raw)
            by_id[n["id"]] = n

    curated = json.loads(CURATED.read_text(encoding="utf-8"))
    for ep in curated:
        eid = ep.get("id", "")
        if eid == "cover" or eid not in APPENDIX_D_IDS:
            continue
        n = node_from_curated(ep)
        if eid in by_id:
            prev = by_id[eid]
            prev.update({k: v for k, v in n.items() if k != "id"})
            prev["appendixD"] = True
        else:
            by_id[eid] = n

    for n in coverage_s_nodes():
        if n["id"] not in by_id:
            by_id[n["id"]] = n

    known = set(by_id)
    edges: list[dict] = []
    if STORYLINE_EDGES.exists():
        edges = list(
            json.loads(STORYLINE_EDGES.read_text(encoding="utf-8")).get("edges", [])
        )
    edge_keys = {(e["from"], e["to"], e["type"]) for e in edges}
    for e in edges:
        e.setdefault("source", "knowledge")
    for ae in appendix_d_edges(curated, known):
        k = (ae["from"], ae["to"], ae["type"])
        if k not in edge_keys:
            edges.append(ae)
            edge_keys.add(k)

    out = {
        "version": 2,
        "source": "graph.json",
        "description": "Single source for concept map. Edit nodes and edges here only.",
        "eraEnds": bc.ERA_END,
        "nodes": sorted(
            by_id.values(),
            key=lambda n: (n.get("firstSeen") or 9999, n["id"]),
        ),
        "edges": edges,
        "stats": {"nodes": len(by_id), "edges": len(edges)},
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT.name}: {out['stats']['nodes']} nodes, "
        f"{out['stats']['edges']} edges"
    )


if __name__ == "__main__":
    main()
