#!/usr/bin/env python3
"""Fetch local + remote sources into corpus/raw/."""
from __future__ import annotations

import json
import shutil
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "sources.yaml"
RAW = ROOT / "corpus" / "raw"
META = ROOT / "corpus" / "manifest.json"


def load_sources() -> dict:
    text = SOURCES.read_text(encoding="utf-8")
    return _parse_yaml_lite(text)


def _parse_yaml_lite(text: str) -> dict:
    import re

    local: list[dict] = []
    remote: list[dict] = []
    cur: dict | None = None
    mode = None
    for line in text.splitlines():
        if line.strip() == "local:":
            mode = "local"
            cur = None
            continue
        if line.strip() == "remote:":
            mode = "remote"
            cur = None
            continue
        if line.strip().startswith("- id:"):
            cur = {"id": line.split(":", 1)[1].strip()}
            (local if mode == "local" else remote).append(cur)
            continue
        if cur is None or ":" not in line:
            continue
        k, v = line.split(":", 1)
        cur[k.strip()] = v.strip()
    return {"local": local, "remote": remote}


def fetch_url(url: str, timeout: int = 60) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "unified-onto-workshop-nlp/1.0 (research; local)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    spec = load_sources()
    manifest: list[dict] = []

    for item in spec["local"]:
        src = (ROOT / item["path"]).resolve()
        dst = RAW / f"{item['id']}.txt"
        if not src.exists():
            print("warn: missing", src)
            continue
        shutil.copyfile(src, dst)
        manifest.append(
            {"id": item["id"], "kind": "local", "path": str(dst), "bytes": dst.stat().st_size}
        )
        print("local", item["id"], dst.stat().st_size)

    for item in spec["remote"]:
        dst = RAW / f"{item['id']}.txt"
        try:
            raw = fetch_url(item["url"])
        except Exception as e:
            print("fail", item["id"], e)
            continue
        dst.write_text(raw, encoding="utf-8")
        manifest.append(
            {
                "id": item["id"],
                "kind": item.get("kind", "remote"),
                "url": item["url"],
                "path": str(dst),
                "bytes": len(raw.encode("utf-8")),
            }
        )
        print("remote", item["id"], len(raw))

    META.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("manifest ->", META)


if __name__ == "__main__":
    main()
