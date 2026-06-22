#!/usr/bin/env python3
"""Ensure English-primary labels. Prefer: python3 rebuild-graph.py for full reset."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRAPH = ROOT / "graph.json"
STORYLINE_NODES = ROOT / "_archive/legacy-pipeline/knowledge/nodes.json"

CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def storyline_en_map() -> dict[str, tuple[str, str]]:
    raw = json.loads(STORYLINE_NODES.read_text(encoding="utf-8"))
    return {n["id"]: (n["label"], n.get("labelZh", "")) for n in raw["nodes"]}


def main() -> None:
    en_map = storyline_en_map()
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    for n in g["nodes"]:
        sid = n["id"]
        if sid in en_map:
            en, zh = en_map[sid]
            n["label"] = en
            n["displayLabel"] = en
            n["labelZh"] = zh
        elif CJK_RE.search(n.get("label") or "") and not CJK_RE.search(n.get("labelZh") or ""):
            n["labelZh"] = n["label"]
            n["label"] = " ".join(w.capitalize() for w in sid.split("-"))
            n["displayLabel"] = n["label"]
        else:
            n["displayLabel"] = n.get("label") or sid
        n.pop("labelEn", None)
    g["labelPolicy"] = "en-primary: label/displayLabel=English; labelZh=Chinese"
    GRAPH.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Normalized labels on {len(g['nodes'])} nodes")


if __name__ == "__main__":
    main()
