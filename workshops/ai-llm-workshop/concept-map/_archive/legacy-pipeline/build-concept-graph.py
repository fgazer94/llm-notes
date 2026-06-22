#!/usr/bin/env python3
"""Legacy graph builder (TIMELINE + COVERAGE auto-parse). Prefer graph.json + enrich-graph.py."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSHOP = ROOT.parent.parent.parent
TIMELINE_DECK = WORKSHOP / "timeline-deck"
sys.path.insert(0, str(TIMELINE_DECK))

from concept_timeline_parser import (  # noqa: E402
    CHAIN_OUT_RE,
    CHAIN_UP_RE,
    _slug,
    _split_title,
    load_timeline_entries,
)

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore

OUT = ROOT / "concept-graph.json"
EPOCHS_JSON = TIMELINE_DECK / "epochs-data.json"
COVERAGE_MD = WORKSHOP / "CONCEPT-COVERAGE.md"
CURATED_YAML = ROOT / "graph-curated.yaml"
ZH_TO_EN_YAML = ROOT / "zh_to_en.yaml"
KNOWLEDGE_NODES_JSON = ROOT / "knowledge" / "nodes.json"
KNOWLEDGE_EDGES_JSON = ROOT / "knowledge" / "edges.json"
KNOWLEDGE_NODES_YAML = ROOT / "knowledge" / "nodes.yaml"
KNOWLEDGE_EDGES_YAML = ROOT / "knowledge" / "edges.yaml"
TIMELINE_MD = WORKSHOP / "CONCEPT-TIMELINE.md"

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_RE = re.compile(r"[A-Za-z]{2,}")

ZH_TO_EN: dict[str, str] = {}


def load_zh_to_en() -> dict[str, str]:
    global ZH_TO_EN
    if ZH_TO_EN:
        return ZH_TO_EN
    mapping: dict[str, str] = {}
    if ZH_TO_EN_YAML.exists() and yaml:
        data = yaml.safe_load(ZH_TO_EN_YAML.read_text(encoding="utf-8")) or {}
        if isinstance(data, dict):
            mapping.update({str(k).strip(): str(v).strip() for k, v in data.items()})
    if CURATED_YAML.exists() and yaml:
        curated = yaml.safe_load(CURATED_YAML.read_text(encoding="utf-8")) or {}
        extra = curated.get("zh_to_en") or {}
        if isinstance(extra, dict):
            mapping.update({str(k).strip(): str(v).strip() for k, v in extra.items()})
    ZH_TO_EN = mapping
    return ZH_TO_EN


def id_to_english_label(nid: str) -> str:
    return " ".join(w.capitalize() for w in nid.replace("-", " ").split() if w)


def extract_en_zh(text: str) -> tuple[str, str]:
    text = strip_md(text)
    en_parts = re.findall(r"[A-Za-z][A-Za-z0-9\s./+-]*", text)
    en = " ".join(p.strip() for p in en_parts if len(p.strip()) >= 2)
    en = re.sub(r"\s+", " ", en).strip()
    if en:
        en = short_label(en, 48)
    zh = re.sub(r"[A-Za-z0-9\s./+()-]+", "", text).strip(" ·、，;")
    zh = short_label(zh, 40) if zh else ""
    return en, zh


def english_label(primary: str, zh_hint: str = "") -> tuple[str, str, str]:
    """Return (label_en, label_zh, displayLabel) — label_en must be Latin-only."""
    load_zh_to_en()
    primary = strip_md(primary)
    en, zh = extract_en_zh(primary)
    if zh_hint:
        zh_hint = short_label(strip_md(zh_hint), 40)
        if zh_hint and not zh:
            zh = zh_hint
    keys = [zh, primary, short_label(primary, 40)]
    if not en or CJK_RE.search(en):
        for k in keys:
            if k and k in ZH_TO_EN:
                en = ZH_TO_EN[k]
                break
        if not en or CJK_RE.search(en):
            for k in keys:
                if not k:
                    continue
                for zh_k, en_v in ZH_TO_EN.items():
                    if zh_k in k or k in zh_k:
                        en = en_v
                        zh = zh or k
                        break
                if en and not CJK_RE.search(en):
                    break
    if (not en or CJK_RE.search(en)) and primary in ZH_TO_EN:
        en = ZH_TO_EN[primary]
    if not zh and CJK_RE.search(primary):
        zh = short_label(primary, 40)
    if en == zh:
        zh = ""
    if not en or CJK_RE.search(en):
        en = ""
    return en, zh, en


def finalize_node_labels(node: dict) -> None:
    en, zh, disp = english_label(
        node.get("label") or "",
        node.get("labelZh") or "",
    )
    if not en or CJK_RE.search(en):
        en = id_to_english_label(node["id"])
        for k, v in load_zh_to_en().items():
            if normalize_key(k) == normalize_key(node["id"]) or normalize_key(v) == normalize_key(
                en
            ):
                en = v
                break
    if CJK_RE.search(en):
        en = id_to_english_label(node["id"])
    if not zh and node.get("labelZh"):
        cand = node["labelZh"]
        if CJK_RE.search(cand) and cand != en:
            zh = short_label(cand, 40)
    node["label"] = en
    node["labelZh"] = zh if zh and zh != en else ""
    node["displayLabel"] = en

COVERAGE_SECTION_RE = re.compile(r"^### 2\.\d+\s+(.+?)\s*（(§\d+)）", re.MULTILINE)
TABLE_ROW_RE = re.compile(r"^\|\s*(.+?)\s*\|\s*([^|]+?)\s*\|\s*$", re.MULTILINE)
TIER_RE = re.compile(r"\*\*([MSA])\*\*|（([MSA])）|\b([MSA])\b")
CHAIN_PAR_RE = re.compile(r"^-\s+\*\*↔[^*]*\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
HEADER_RE = re.compile(r"^####\s*(?:(◆|★|·)\s*)?(.+?)\s*$", re.MULTILINE)
# Name before colon, description after (fixes CNN vs long Chinese sentence as label)
SUB_LINE_RE = re.compile(
    r"^\s+-\s+\*\*子概念\s*·\s*([^*]+?)\*\*\s*[：:]\s*(.+?)\s*$",
    re.MULTILINE,
)
MD_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
SENTENCE_LIKE_RE = re.compile(r"[。；？！]|——|——")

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


def normalize_key(s: str) -> str:
    s = re.sub(r"[（(].*?[）)]", "", s)
    s = re.sub(r"[^\w\s\-/]", " ", s, flags=re.UNICODE)
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s


def parse_coverage_tier(cell: str) -> str:
    m = TIER_RE.search(cell or "")
    if not m:
        return "S"
    return (m.group(1) or m.group(2) or m.group(3) or "S").upper()


def strip_md(text: str) -> str:
    text = MD_BOLD_RE.sub(r"\1", text or "")
    return re.sub(r"\s+", " ", text).strip()


def is_sentence_like(text: str) -> bool:
    t = strip_md(text)
    if len(t) > 42:
        return True
    if SENTENCE_LIKE_RE.search(t):
        return True
    if t.count("，") >= 2 or t.count(",") >= 2:
        return True
    return False


def short_label(text: str, max_len: int = 32) -> str:
    t = strip_md(text)
    for sep in ("——", "—", "–", " - ", ":", "：", "·"):
        if sep in t:
            t = t.split(sep)[0].strip()
    if len(t) > max_len:
        t = t[: max_len - 1].rstrip() + "…"
    return t


def parse_sub_line(name_raw: str, desc_raw: str) -> dict:
    """Turn `子概念 · CNN：卷积神经网络——…` into keyword node fields."""
    name = strip_md(name_raw)
    desc = strip_md(desc_raw)
    zh_hint = ""
    if CJK_RE.search(desc):
        zh_hint = short_label(desc.split("——")[0].split("—")[0], 24)
    en, zh, disp = english_label(name, zh_hint)
    return {
        "id": concept_id_from_name(name) or _slug(en or name),
        "label": en,
        "labelZh": zh,
        "displayLabel": disp,
        "summary": desc[:320] if desc else "",
    }


def split_concept_cell(cell: str) -> list[str]:
    """Prefer **bold** keywords; drop sentence-like fragments."""
    bolds = [strip_md(m.group(1)) for m in MD_BOLD_RE.finditer(cell)]
    parts: list[str] = []
    if bolds:
        parts.extend(bolds)
    plain = strip_md(re.sub(r"（[^）]+）", "", cell))
    for chunk in re.split(r"[、，,；;|]", plain):
        chunk = chunk.strip()
        if not chunk or chunk in ("等", "vs") or chunk in parts:
            continue
        for sub in re.split(r"\s+vs\s+", chunk, flags=re.I):
            sub = sub.strip()
            if not sub or is_sentence_like(sub):
                continue
            for piece in re.split(r"\s*/\s*", sub):
                piece = short_label(piece.strip(), 36)
                if len(piece) >= 2 and piece not in parts and not is_sentence_like(piece):
                    parts.append(piece)
    out: list[str] = []
    for p in parts:
        p = short_label(p, 40)
        if len(p) < 2 or is_sentence_like(p):
            continue
        if p not in out:
            out.append(p)
    return out


def concept_id_from_name(name: str) -> str:
    """Stable ASCII id when possible (GPU 训练 → gpu-training)."""
    name = strip_md(name)
    ascii_tokens = re.findall(r"[A-Za-z][A-Za-z0-9-]*", name)
    if ascii_tokens:
        return _slug("-".join(ascii_tokens[:2]))
    s = _slug(name)
    if s and not re.search(r"[^\x00-\x7f]", s):
        return s
    return s or _slug(short_label(name, 16))


def resolve_deck_refs(
    timeline_id: str, headline: str, deck_by_id: dict[str, int], epochs: list[dict]
) -> dict:
    if timeline_id in deck_by_id:
        return {"deckIndex": deck_by_id[timeline_id], "deckId": timeline_id}
    hk = normalize_key(headline)
    for ep in epochs:
        eid = ep.get("id", "")
        if not eid:
            continue
        if _slug(ep.get("headlineEn", "")) == timeline_id:
            return {"deckIndex": deck_by_id[eid], "deckId": eid}
        if normalize_key(ep.get("headlineEn", "")) == hk:
            return {"deckIndex": deck_by_id[eid], "deckId": eid}
    return {}


def domain_slug(section_title: str, section_id: str) -> str:
    base = section_title.split("·")[0].strip()
    return _slug(base)[:32] or section_id.replace("§", "sec-")


def load_deck_index() -> tuple[dict[str, int], list[dict]]:
    data = json.loads(EPOCHS_JSON.read_text(encoding="utf-8"))
    by_id: dict[str, int] = {}
    for i, ep in enumerate(data):
        by_id[ep.get("id", "")] = i
    return by_id, data


def timeline_bodies() -> dict[str, str]:
    text = TIMELINE_MD.read_text(encoding="utf-8")
    if "# 附录 C" in text:
        text = text.split("# 附录 C")[0]
    bodies: dict[str, str] = {}
    chunks = re.split(r"(?=^#### )", text, flags=re.MULTILINE)
    for chunk in chunks:
        if not chunk.startswith("#### "):
            continue
        hm = HEADER_RE.match(chunk.strip().split("\n")[0])
        if not hm:
            continue
        headline_en, _, _ = _split_title(hm.group(2).strip())
        eid = _slug(headline_en or hm.group(2))
        bodies[eid] = chunk
    return bodies


def all_subs(body: str) -> list[dict]:
    out: list[dict] = []
    seen: set[str] = set()
    for m in SUB_LINE_RE.finditer(body):
        parsed = parse_sub_line(m.group(1), m.group(2))
        if parsed["id"] in seen:
            continue
        seen.add(parsed["id"])
        out.append(parsed)
    return out


class GraphBuilder:
    def __init__(self) -> None:
        self.nodes: dict[str, dict] = {}
        self.edges: list[dict] = []
        self.edge_keys: set[tuple[str, str, str]] = set()
        self.alias_to_id: dict[str, str] = {}
        self.deck_by_id, self.epochs = load_deck_index()

    def add_edge(
        self,
        fr: str,
        to: str,
        etype: str,
        label: str = "",
        source: str = "timeline",
    ) -> None:
        if fr not in self.nodes or to not in self.nodes or fr == to:
            return
        key = (fr, to, etype)
        if key in self.edge_keys:
            return
        self.edge_keys.add(key)
        e: dict = {"from": fr, "to": to, "type": etype, "source": source}
        if label:
            e["label"] = label[:120]
        self.edges.append(e)

    def register_aliases(self, nid: str, labels: list[str]) -> None:
        for lab in labels:
            if not lab:
                continue
            keys = {
                normalize_key(lab),
                _slug(lab),
                normalize_key(lab.split("—")[0]),
                normalize_key(lab.split("-")[0] if "-" in lab else lab),
            }
            for k in keys:
                if k and len(k) >= 2:
                    self.alias_to_id[k] = nid
            for tok in re.findall(r"[A-Za-z0-9]{3,}", lab):
                self.alias_to_id[tok.lower()] = nid

    def find_existing_id(self, label: str) -> str | None:
        """Exact alias match only — avoid merging distinct concepts."""
        keys = [
            normalize_key(label),
            _slug(label),
            concept_id_from_name(label),
            normalize_key(short_label(label, 24)),
        ]
        for k in keys:
            if k and k in self.alias_to_id:
                return self.alias_to_id[k]
        return None

    def upsert_node(self, node: dict) -> str:
        merge = self.find_existing_id(node.get("label", ""))
        if merge and merge != node.get("id"):
            node["id"] = merge
        nid = node["id"]
        if nid in self.nodes:
            cur = self.nodes[nid]
            for k, v in node.items():
                if v is None or v == "" or v == []:
                    continue
                if k == "coverageTier" and cur.get("coverageTier"):
                    continue
                if cur.get("anchor") and k in (
                    "label",
                    "labelZh",
                    "displayLabel",
                    "firstSeen",
                    "firstSeenYm",
                    "era",
                    "tier",
                    "refs",
                ):
                    continue
                if k == "refs" and cur.get("refs", {}).get("deckIndex") is not None:
                    if not (isinstance(v, dict) and v.get("deckIndex") is not None):
                        continue
                cur[k] = v
        else:
            self.nodes[nid] = node
        labels = [node.get("label", ""), node.get("labelZh", "")]
        self.register_aliases(nid, labels)
        return nid

    def resolve_text(self, text: str, src_id: str | None = None) -> list[str]:
        if not text:
            return []
        found: list[str] = []
        seen: set[str] = set()
        norm = normalize_key(text)
        if norm in self.alias_to_id and self.alias_to_id[norm] not in seen:
            found.append(self.alias_to_id[norm])
            seen.add(found[-1])

        years = re.findall(r"(?<!\d)(19\d{2}|20\d{2})(?!\d)", text)
        candidates = sorted(
            self.nodes.values(),
            key=lambda n: (
                -sum(1 for y in years if y in str(n.get("firstSeen", ""))),
                -len(n.get("label", "")),
            ),
        )
        fragments = re.split(r"[·,，、/|→↑↔⇄；;]", text)
        for frag in fragments:
            frag = re.sub(r"[◆★·\s]+", " ", frag).strip()
            if len(frag) < 3:
                continue
            fk = normalize_key(frag)
            if fk in self.alias_to_id and self.alias_to_id[fk] not in seen:
                seen.add(self.alias_to_id[fk])
                found.append(self.alias_to_id[fk])

        for node in candidates:
            if node["id"] in seen or (src_id and node["id"] == src_id):
                continue
            lab = normalize_key(node.get("label", ""))
            if len(lab) >= 4 and lab in norm:
                seen.add(node["id"])
                found.append(node["id"])
                continue
            for y in years:
                if y in str(node.get("firstSeen", "")) and (
                    lab[:6] in norm or norm[:6] in lab
                ):
                    seen.add(node["id"])
                    found.append(node["id"])
                    break
        return found[:6]

    def ingest_timeline(self) -> None:
        bodies = timeline_bodies()
        for ep in load_timeline_entries():
            eid = ep["id"]
            ym = ep["ym"]
            headline = ep.get("headlineEn") or eid
            zh_title = ep.get("headlineZh") or ""
            en, zh, disp = english_label(headline, zh_title)
            refs = resolve_deck_refs(eid, headline, self.deck_by_id, self.epochs)
            self.upsert_node(
                {
                    "id": eid,
                    "label": en,
                    "labelZh": zh,
                    "displayLabel": disp,
                    "firstSeen": ym_to_float(ym),
                    "firstSeenYm": ym,
                    "era": era_from_ym(ym),
                    "tier": ep.get("tier", "ref"),
                    "domain": "timeline",
                    "summary": (ep.get("en") or ep.get("zh") or "")[:280],
                    "refs": refs,
                    "source": "timeline",
                    "anchor": True,
                }
            )
            body = bodies.get(eid, "")
            for sub in all_subs(body):
                sid = sub["id"]
                if sid == eid or not sid:
                    continue
                self.upsert_node(
                    {
                        "id": sid,
                        "label": sub["label"],
                        "labelZh": sub.get("labelZh") or "",
                        "displayLabel": sub.get("displayLabel") or sub["label"],
                        "firstSeen": ym_to_float(ym),
                        "firstSeenYm": ym,
                        "era": era_from_ym(ym),
                        "tier": "sub",
                        "domain": "timeline",
                        "summary": sub.get("summary") or "",
                        "refs": refs if refs else {},
                        "source": "timeline-sub",
                    }
                )
                self.register_aliases(
                    sid,
                    [sub["label"], sub.get("labelZh", ""), sub.get("displayLabel", "")],
                )
                self.add_edge(sid, eid, "part_of", "子概念", source="timeline-sub")

            cu = CHAIN_UP_RE.search(body)
            co = CHAIN_OUT_RE.search(body)
            if cu:
                for tid in self.resolve_text(cu.group(1).strip(), eid):
                    self.add_edge(eid, tid, "depends_on", cu.group(1).strip()[:80])
            if co:
                for tid in self.resolve_text(co.group(1).strip(), eid):
                    self.add_edge(eid, tid, "leads_to", co.group(1).strip()[:80])
            for pm in CHAIN_PAR_RE.finditer(body):
                for tid in self.resolve_text(pm.group(1).strip(), eid):
                    self.add_edge(eid, tid, "parallel", pm.group(1).strip()[:80])

    def ingest_coverage(self) -> None:
        text = COVERAGE_MD.read_text(encoding="utf-8")
        idx = text.find("## 2. 总索引")
        if idx < 0:
            return
        block = text[idx : text.find("\n## 3.", idx)]
        sections = list(COVERAGE_SECTION_RE.finditer(block))
        for i, sm in enumerate(sections):
            title, sec_id = sm.group(1), sm.group(2)
            dom = domain_slug(title, sec_id)
            start = sm.end()
            end = sections[i + 1].start() if i + 1 < len(sections) else len(block)
            sec_text = block[start:end]
            for row in TABLE_ROW_RE.finditer(sec_text):
                concept_cell, tier_cell = row.group(1), row.group(2)
                if concept_cell.strip() in ("概念", "------"):
                    continue
                tier = parse_coverage_tier(tier_cell)
                pieces = split_concept_cell(concept_cell)
                row_ids: list[str] = []
                for piece in pieces:
                    existing_id = self.find_existing_id(piece)
                    nid = existing_id or _slug(piece)
                    if not nid:
                        continue
                    existing = self.nodes.get(nid)
                    refs = existing.get("refs", {}) if existing else {}
                    en, zh, disp = english_label(piece)
                    self.upsert_node(
                        {
                            "id": nid,
                            "label": en,
                            "labelZh": zh,
                            "displayLabel": disp,
                            "firstSeen": existing.get("firstSeen") if existing else None,
                            "firstSeenYm": existing.get("firstSeenYm") if existing else None,
                            "era": existing.get("era") if existing else None,
                            "tier": existing.get("tier", "coverage") if existing else "coverage",
                            "coverageTier": tier,
                            "domain": dom,
                            "summary": "",
                            "refs": refs,
                            "source": existing.get("source", "coverage")
                            if existing
                            else "coverage",
                        }
                    )
                    self.register_aliases(nid, [piece, en, zh])
                    row_ids.append(nid)
                for i, a in enumerate(row_ids):
                    for b in row_ids[i + 1 :]:
                        self.add_edge(a, b, "related", "同域索引", source="coverage-row")

    def _load_knowledge_file(self, json_path: Path, yaml_path: Path) -> dict:
        if json_path.exists():
            return json.loads(json_path.read_text(encoding="utf-8"))
        if yaml and yaml_path.exists():
            return yaml.safe_load(yaml_path.read_text(encoding="utf-8")) or {}
        return {}

    def ingest_knowledge(self) -> None:
        """Hand-maintained storyline spine — overrides auto nodes with same id."""
        data_n = self._load_knowledge_file(KNOWLEDGE_NODES_JSON, KNOWLEDGE_NODES_YAML)
        if data_n:
            for raw in data_n.get("nodes") or []:
                nid = (raw.get("id") or "").strip()
                if not nid:
                    continue
                label = strip_md(raw.get("label") or nid)
                deck_id = (raw.get("deckId") or "").strip()
                refs = (
                    resolve_deck_refs(deck_id, label, self.deck_by_id, self.epochs)
                    if deck_id
                    else self.nodes.get(nid, {}).get("refs", {})
                )
                ym = raw.get("firstSeenYm") or self.nodes.get(nid, {}).get("firstSeenYm")
                node: dict = {
                    "id": nid,
                    "label": label,
                    "labelZh": strip_md(raw.get("labelZh") or ""),
                    "displayLabel": label,
                    "firstSeen": ym_to_float(ym) if ym else None,
                    "firstSeenYm": ym,
                    "era": raw.get("era") or era_from_ym(ym or "2020.00"),
                    "tier": raw.get("tier") or "key",
                    "domain": "storyline",
                    "summary": strip_md(raw.get("summary") or "")[:320],
                    "refs": refs or {},
                    "source": "knowledge",
                    "storyline": raw.get("storyline"),
                    "showByDefault": True,
                }
                self.nodes[nid] = node
                self.register_aliases(
                    nid, [label, node["labelZh"], node.get("displayLabel", "")]
                )
        data_e = self._load_knowledge_file(KNOWLEDGE_EDGES_JSON, KNOWLEDGE_EDGES_YAML)
        if data_e:
            for raw in data_e.get("edges") or []:
                fr = (raw.get("from") or "").strip()
                to = (raw.get("to") or "").strip()
                if not fr or not to:
                    continue
                self.add_edge(
                    fr,
                    to,
                    raw.get("type") or "related",
                    strip_md(raw.get("label") or ""),
                    source="knowledge",
                )

    def apply_curated(self) -> None:
        if not CURATED_YAML.exists():
            return
        raw = CURATED_YAML.read_text(encoding="utf-8")
        data: dict = {}
        if yaml:
            data = yaml.safe_load(raw) or {}
        else:
            # minimal: skip if no PyYAML
            return
        for nid, aliases in (data.get("aliases") or {}).items():
            if nid in self.nodes:
                self.register_aliases(nid, aliases if isinstance(aliases, list) else [])
        for edge in data.get("edges") or []:
            self.add_edge(
                edge.get("from", ""),
                edge.get("to", ""),
                edge.get("type", "related"),
                edge.get("label", ""),
                source="curated",
            )

    def link_deck_orphans(self) -> None:
        """Attach deckIndex to coverage nodes that match epoch headlines."""
        by_label: dict[str, str] = {}
        for ep in self.epochs:
            eid = ep.get("id", "")
            for key in (
                normalize_key(ep.get("headlineEn", "")),
                normalize_key(ep.get("sub", "")),
                _slug(ep.get("headlineEn", "")),
            ):
                if key:
                    by_label[key] = eid
        for node in self.nodes.values():
            if node.get("refs", {}).get("deckIndex") is not None:
                continue
            keys = [normalize_key(node["label"]), node["id"]]
            for k in keys:
                if k in by_label:
                    eid = by_label[k]
                    node["refs"] = {
                        "deckIndex": self.deck_by_id.get(eid),
                        "deckId": eid,
                    }
                    break

    def normalize_all_english(self) -> None:
        load_zh_to_en()
        for node in self.nodes.values():
            finalize_node_labels(node)
            self.register_aliases(
                node["id"],
                [node["label"], node.get("labelZh", ""), node.get("displayLabel", "")],
            )

    def prune_and_flag(self) -> None:
        degree: dict[str, int] = {nid: 0 for nid in self.nodes}
        for e in self.edges:
            degree[e["from"]] = degree.get(e["from"], 0) + 1
            degree[e["to"]] = degree.get(e["to"], 0) + 1
        drop: list[str] = []
        for nid, node in self.nodes.items():
            node["degree"] = degree.get(nid, 0)
            if node.get("source") == "knowledge" or node.get("storyline"):
                node["showByDefault"] = True
                continue
            if node.get("anchor") or node.get("tier") in ("core", "key", "sub"):
                node["showByDefault"] = True
                continue
            if degree.get(nid, 0) > 0:
                node["showByDefault"] = True
                continue
            if node.get("coverageTier") == "M":
                node["showByDefault"] = True
                continue
            if is_sentence_like(node.get("label", "")):
                drop.append(nid)
                continue
            node["showByDefault"] = False
        for nid in drop:
            del self.nodes[nid]
        self.edges = [
            e
            for e in self.edges
            if e["from"] in self.nodes and e["to"] in self.nodes
        ]

    def build(self) -> dict:
        self.ingest_timeline()
        self.ingest_coverage()
        self.apply_curated()
        self.ingest_knowledge()
        self.link_deck_orphans()
        self.normalize_all_english()
        self.prune_and_flag()
        nodes = sorted(self.nodes.values(), key=lambda n: (n.get("firstSeen") or 9999, n["id"]))
        return {
            "version": 1,
            "generatedBy": "build-concept-graph.py",
            "eraEnds": ERA_END,
            "nodes": nodes,
            "edges": self.edges,
            "stats": {
                "nodes": len(nodes),
                "edges": len(self.edges),
                "withDeck": sum(
                    1 for n in nodes if n.get("refs", {}).get("deckIndex") is not None
                ),
            },
        }


def main() -> None:
    graph_path = ROOT.parent.parent / "graph.json"
    if graph_path.exists():
        print(
            "graph.json is the single source of truth. "
            "Run: python3 enrich-graph.py",
            file=sys.stderr,
        )
        raise SystemExit(0)
    g = GraphBuilder().build()
    OUT.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT.name}: {g['stats']['nodes']} nodes, "
        f"{g['stats']['edges']} edges, "
        f"{g['stats']['withDeck']} with deckIndex"
    )


if __name__ == "__main__":
    main()
