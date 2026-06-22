#!/usr/bin/env python3
"""
Traditional NLP extraction → graph-extracted.json (review only; does not overwrite graph.json).

Methods:
- Glossary heading parse (### Term)
- Markdown **bold** term harvest (filtered)
- Phrase lexicon + TF-IDF keyword ranking
- Paragraph co-occurrence → related edges
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

from lib_text import (
    CJK_RE,
    GLOSSARY_HEADING_RE,
    cooccurrence_edges,
    extract_bold_terms,
    extract_glossary_terms,
    find_phrases_in_text,
    html_to_text,
    is_sentence_like,
    slugify,
    split_paragraphs,
    tf_idf_top_terms,
)

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "corpus" / "raw"
OUT = ROOT / "output"
GRAPH_MANUAL = ROOT.parent / "graph.json"
EXTRACTED = OUT / "graph-extracted.json"
TERMS_JSON = OUT / "terms-ranked.json"


def load_manual_vocab() -> dict[str, str]:
    """id -> English label from curated graph.json."""
    if not GRAPH_MANUAL.exists():
        return {}
    g = json.loads(GRAPH_MANUAL.read_text(encoding="utf-8"))
    return {n["id"]: n.get("label") or n["id"] for n in g.get("nodes", [])}


def canonical_id(term: str, vocab: dict[str, str]) -> str:
    sid = slugify(term)
    if sid in vocab:
        return sid
    low = term.lower()
    for vid, lab in vocab.items():
        if lab.lower() == low or low in lab.lower():
            return vid
    return sid


def load_documents() -> list[dict]:
    docs: list[dict] = []
    for path in sorted(RAW.glob("*.txt")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        if path.name.endswith(".html") or "<html" in raw[:500].lower():
            text = html_to_text(raw)
        elif raw.lstrip().startswith("<"):
            text = html_to_text(raw)
        else:
            text = raw
        docs.append({"id": path.stem, "text": text, "path": str(path)})
    return docs


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    if not RAW.exists() or not any(RAW.glob("*.txt")):
        raise SystemExit("Run 01_fetch_corpus.py first")

    vocab = load_manual_vocab()
    docs = load_documents()
    paragraphs: list[str] = []
    para_terms: list[set[str]] = []

    term_meta: dict[str, dict] = {}
    term_doc_freq: dict[str, set[str]] = defaultdict(set)

    def register(term: str, source: str, doc_id: str, snippet: str = "") -> str:
        tid = canonical_id(term, vocab)
        if tid not in term_meta:
            term_meta[tid] = {
                "id": tid,
                "label": term if term[0].isascii() else vocab.get(tid, term),
                "labelZh": "",
                "displayLabel": term,
                "tier": "extracted",
                "sources": [],
                "count": 0,
            }
        term_meta[tid]["count"] += 1
        term_meta[tid]["sources"].append({"doc": doc_id, "via": source})
        term_doc_freq[tid].add(doc_id)
        return tid

    all_para_texts: list[str] = []

    for doc in docs:
        text = doc["text"]
        doc_id = doc["id"]

        if "glossary" in doc_id or GLOSSARY_HEADING_RE.search(text):
            for g in extract_glossary_terms(text):
                register(g["term"], "glossary", doc_id, g.get("snippet", ""))

        # TIMELINE bold is mostly narrative noise; only harvest from COVERAGE index
        if doc_id == "concept-coverage":
            for bold in extract_bold_terms(text):
                if bold[0].isascii() and not is_sentence_like(bold):
                    register(bold, "bold", doc_id)

        for para in split_paragraphs(text):
            paragraphs.append(para)
            all_para_texts.append(para)
            phrases = find_phrases_in_text(para)
            ids = {register(p, "phrase", doc_id) for p in phrases}
            para_terms.append(ids)

    tfidf = tf_idf_top_terms(all_para_texts, top_k=50)
    for tok, score in tfidf:
        if len(tok) < 4:
            continue
        tid = register(tok, "tfidf", "corpus")
        term_meta[tid]["tfidf"] = round(score, 4)

    def is_noise_term(tid: str, lab: str) -> bool:
        if is_sentence_like(lab):
            return True
        if re.match(r"^\d{1,4}$", tid) or re.match(r"^\d", lab):
            return True
        if re.search(r"\d{2,4}[-/]", tid) or re.search(r"min$|课时|周-poc|现象|冬天|原则", tid):
            return True
        if CJK_RE.search(lab) and not re.search(r"[A-Za-z]{2,}", lab):
            return True
        if len(lab) < 3 or len(tid) < 3:
            return True
        if tid in vocab:
            return False
        # Keep only glossary/phrase/bold/tfidf with decent ASCII label
        if not re.search(r"[A-Za-z]{2,}", lab):
            return True
        return False

    # Filter: keep terms seen in >=1 doc and not sentence-like label
    nodes: list[dict] = []
    for tid, meta in term_meta.items():
        lab = meta.get("displayLabel") or tid
        if is_noise_term(tid, lab):
            continue
        if len(term_doc_freq[tid]) < 1:
            continue
        if tid in vocab:
            meta["label"] = vocab[tid]
            meta["displayLabel"] = vocab[tid]
            meta["matchedManual"] = True
        meta["docFreq"] = len(term_doc_freq[tid])
        meta.pop("count", None)
        nodes.append(meta)

    # Rebuild paragraph term ids after full register
    para_ids: list[set[str]] = []
    for para in paragraphs:
        phrases = find_phrases_in_text(para)
        ids = {canonical_id(p, vocab) for p in phrases}
        para_ids.append(ids)

    id_to_label = {n["id"]: n["label"] for n in nodes}
    raw_pairs = cooccurrence_edges(paragraphs, para_ids, min_count=2)
    edges: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for a, b, cnt in sorted(raw_pairs, key=lambda x: -x[2]):
        if a not in id_to_label or b not in id_to_label:
            continue
        key = (a, b) if a < b else (b, a)
        if key in seen:
            continue
        seen.add(key)
        edges.append(
            {
                "from": key[0],
                "to": key[1],
                "type": "related",
                "label": f"co-occur×{cnt}",
                "source": "nlp-cooccurrence",
                "weight": cnt,
            }
        )

    nodes.sort(key=lambda n: (-n.get("docFreq", 0), n["id"]))
    graph = {
        "version": 1,
        "generatedBy": "nlp-pipeline/02_extract_graph.py",
        "labelPolicy": "en-primary (extracted); review before merge",
        "description": "Auto-extracted from corpus; NOT authoritative until human review",
        "stats": {
            "nodes": len(nodes),
            "edges": len(edges),
            "docs": len(docs),
            "matchedManual": sum(1 for n in nodes if n.get("matchedManual")),
        },
        "nodes": nodes,
        "edges": edges,
    }

    EXTRACTED.write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    TERMS_JSON.write_text(
        json.dumps(
            {
                "tfidf": [{"term": t, "score": s} for t, s in tfidf],
                "top_nodes": [{"id": n["id"], "label": n["label"], "docFreq": n["docFreq"]} for n in nodes[:40]],
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        f"Wrote {EXTRACTED.name}: {graph['stats']['nodes']} nodes, "
        f"{graph['stats']['edges']} edges, "
        f"{graph['stats']['matchedManual']} matched manual graph"
    )


if __name__ == "__main__":
    main()
