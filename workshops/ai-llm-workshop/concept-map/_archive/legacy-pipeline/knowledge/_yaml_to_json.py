#!/usr/bin/env python3
"""One-off: sync knowledge/*.yaml → *.json (stdlib). Run after editing YAML."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def parse_nodes_yaml(text: str) -> list[dict]:
    nodes: list[dict] = []
    block: dict[str, str] = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("- id:"):
            if block.get("id"):
                nodes.append(block)
            block = {"id": s.split(":", 1)[1].strip()}
            continue
        if ":" in s and not s.startswith("-"):
            k, v = s.split(":", 1)
            block[k.strip()] = v.strip().strip('"')
    if block.get("id"):
        nodes.append(block)
    return nodes


def parse_edges_yaml(text: str) -> list[dict]:
    edges: list[dict] = []
    pat = re.compile(
        r"\{\s*from:\s*([^,]+),\s*to:\s*([^,]+),\s*type:\s*([^,}]+)"
        r"(?:,\s*label:\s*([^}]+))?\s*\}"
    )
    for m in pat.finditer(text):
        edges.append(
            {
                "from": m.group(1).strip(),
                "to": m.group(2).strip(),
                "type": m.group(3).strip(),
                **({"label": m.group(4).strip()} if m.group(4) else {}),
            }
        )
    return edges


def main() -> None:
    ny = (ROOT / "nodes.yaml").read_text(encoding="utf-8")
    ey = (ROOT / "edges.yaml").read_text(encoding="utf-8")
    data_n = {"version": 1, "scope": "storyline-main", "nodes": parse_nodes_yaml(ny)}
    data_e = {"version": 1, "scope": "storyline-main", "edges": parse_edges_yaml(ey)}
    (ROOT / "nodes.json").write_text(
        json.dumps(data_n, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "edges.json").write_text(
        json.dumps(data_e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"nodes.json: {len(data_n['nodes'])} · edges.json: {len(data_e['edges'])}")


if __name__ == "__main__":
    main()
