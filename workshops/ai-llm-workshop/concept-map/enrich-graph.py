#!/usr/bin/env python3
"""Validate graph.json; attach deckIndex from epochs-data.json."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSHOP = ROOT.parent
TIMELINE_DECK = WORKSHOP / "timeline-deck"
GRAPH = ROOT / "graph.json"
EPOCHS_JSON = TIMELINE_DECK / "epochs-data.json"

ERA_END = {
    "part-0": 2005.99,
    "part-1": 2016.99,
    "part-2": 2021.99,
    "part-3": 2023.99,
    "part-4": 2026.99,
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


def enrich(graph: dict) -> dict:
    graph.setdefault("eraEnds", ERA_END)
    if not EPOCHS_JSON.exists():
        print("warn: epochs-data.json missing; deckIndex not attached", file=sys.stderr)
    else:
        epochs = json.loads(EPOCHS_JSON.read_text(encoding="utf-8"))
        deck_by_id = {ep.get("id"): i for i, ep in enumerate(epochs) if ep.get("id")}
        for n in graph.get("nodes", []):
            ym = n.get("firstSeenYm")
            if ym and n.get("firstSeen") is None:
                n["firstSeen"] = ym_to_float(str(ym))
            if ym and not n.get("era"):
                n["era"] = era_from_ym(str(ym))
            did = n.get("deckId")
            if did:
                idx = deck_by_id.get(did)
                if idx is None:
                    print(
                        f"warn: deckId not in epochs-data: {n['id']} -> {did} (no slide jump)",
                        file=sys.stderr,
                    )
                else:
                    refs = {"deckId": did, "deckIndex": idx}
                    if n.get("deckAnchor") == "primary":
                        refs["deckAnchor"] = "primary"
                    n["refs"] = refs

    node_ids = {n["id"] for n in graph.get("nodes", [])}
    errors: list[str] = []
    for e in graph.get("edges", []):
        if e.get("from") not in node_ids:
            errors.append(f"edge from missing node: {e.get('from')}")
        if e.get("to") not in node_ids:
            errors.append(f"edge to missing node: {e.get('to')}")

    if errors:
        for msg in errors[:40]:
            print("error:", msg, file=sys.stderr)
        if len(errors) > 40:
            print(f"... and {len(errors) - 40} more", file=sys.stderr)
        raise SystemExit(1)

    primaries = [
        n for n in graph.get("nodes", []) if n.get("deckAnchor") == "primary"
    ]
    graph["stats"] = {
        "nodes": len(graph.get("nodes", [])),
        "edges": len(graph.get("edges", [])),
        "withDeck": sum(
            1 for n in graph["nodes"] if n.get("refs", {}).get("deckIndex") is not None
        ),
        "deckPrimaries": len(primaries),
    }
    return graph


def main() -> None:
    if not GRAPH.exists():
        print(f"Missing {GRAPH}; create or bootstrap from _archive/legacy-pipeline", file=sys.stderr)
        raise SystemExit(1)
    graph = json.loads(GRAPH.read_text(encoding="utf-8"))
    graph = enrich(graph)
    GRAPH.write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = graph["stats"]
    print(
        f"Updated {GRAPH.name}: {s['nodes']} nodes, {s['edges']} edges, "
        f"{s['withDeck']} with deckIndex, {s.get('deckPrimaries', 0)} primaries"
    )


if __name__ == "__main__":
    main()
