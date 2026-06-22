#!/usr/bin/env python3
"""Run fetch → extract (traditional NLP, no LLM)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(script: str) -> None:
    print(f"\n=== {script} ===")
    subprocess.run([sys.executable, str(ROOT / script)], check=True, cwd=ROOT)


def main() -> None:
    run("01_fetch_corpus.py")
    run("02_extract_graph.py")
    run("03_export_merge_candidates.py")
    print("\nDone. Review: output/MERGE-CANDIDATES.md")
    print("Full extract: output/graph-extracted.json")
    print("Manual graph unchanged: ../graph.json")


if __name__ == "__main__":
    main()
