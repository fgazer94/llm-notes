"""Parse CONCEPT-TIMELINE.md #### entries into epoch JSON-shaped dicts."""
from __future__ import annotations

import re
from pathlib import Path

TIMELINE_PATH = Path(__file__).resolve().parent.parent / "CONCEPT-TIMELINE.md"
STOP_BEFORE = "# 附录 C"

# Headings without a year (or bad default) → workshop timeline position
YM_BY_SLUG: dict[str, str] = {
    "data-fabric": "2019.02",  # Gartner Top 10 D&A Trends 2019 — Trend #6 Data Fabric (Feb 2019)
    "digital-twin": "2017.06",  # Gartner 2017 strategic trend; industrial IoT scale
    "数字孪生-digital-twin": "2017.06",
    "osl": "2026.00",
    "ontology": "2004.02",  # OWL 1.0 W3C Recommendation (Feb 2004)
    "owl-web-ontology-language": "2004.02",
    "palantir": "2003.05",  # Palantir Technologies founded May 2003
    "alphago": "2016.03",  # AlphaGo vs Lee Se-dol match series (Mar 2016)
    "rnn": "2013.06",  # LSTM era in deep NLP; between Word2Vec and Seq2Seq
    "diffusion-models": "2020.06",  # DDPM (Ho et al., NeurIPS 2020)
    "palantir-foundry": "2003.05",
    "skills": "2024.10",
    "multi-agent": "2024.06",
    "harness": "2024.08",
    "中国文生图": "2024.06",
    "dify": "2024.02",
    "manus": "2025.03",
    "openclaw": "2025.12",
    "ai-pc": "2025.06",
    "stable-diffusion-xl": "2023.07",
    "suno": "2023.12",
    "knowledge-graph": "1995.00",
    "dall-e-2": "2022.04",
    "claude-code": "2025.02",
    "claude-computer-use": "2024.10",
    "graphrag": "2024.04",
    "agent-框架成熟化": "2024.06",
    "context-engineering": "2024.07",
    "cosyvoice": "2024.05",
    "安全与治理": "2024.03",
    "推理基础设施": "2023.09",
    "llama-4-qwen3-glm-4-5-等": "2025.04",
    "gpt-1": "2018.06",
    "openai-o3": "2025.01",
}

IMG_RE = re.compile(
    r"!\[[^\]]*\]\((\.?\.?/?ppt/reference-assets/[^)\s]+)\)"
)
HEADER_RE = re.compile(
    r"^####\s*(?:(◆|★|·)\s*)?(.+?)\s*$",
    re.MULTILINE,
)
DATE_YM_RE = re.compile(
    r"(?:(\d{4})(?:[—–-](\d{4}))?|(\d{4})s|(\d{4})(?:-(\d{2}))?)"
)
BULLET_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
SUB_RE = re.compile(r"^\s+-\s+\*\*子概念[^*]*\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
ONE_LINER_RE = re.compile(r"^>\s*\*\*一句话\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
CHAIN_UP_RE = re.compile(r"^-\s+\*\*↑\s*依赖\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
CHAIN_OUT_RE = re.compile(r"^-\s+\*\*→\s*引出\*\*[：:]\s*(.+)\s*$", re.MULTILINE)
SCENARIO_RE = re.compile(r"^-\s+\*\*场景[^*]*\*\*[：:]\s*(.+)\s*$", re.MULTILINE)


def _slug(s: str) -> str:
    s = re.sub(r"[（(].*$", "", s)
    s = re.sub(r"[^\w]+", "-", s, flags=re.UNICODE)
    s = re.sub(r"-+", "-", s).strip("-").lower()
    return s[:48] or "concept"


def _parse_ym(header_rest: str) -> str:
    md = re.search(r"(\d{4})-(\d{2})(?:-\d{2})?", header_rest)
    if md:
        mo = int(md.group(2))
        if 1 <= mo <= 12:
            return f"{int(md.group(1))}.{md.group(2)}"

    dec = re.search(r"(\d{4})s\b", header_rest)
    if dec:
        return f"{int(dec.group(1)) + 5}.00"

    rng = re.search(r"(\d{4})s?\s*[—–-]\s*(\d{4})s?", header_rest)
    if rng:
        y1, y2 = int(rng.group(1)), int(rng.group(2))
        if re.search(rf"{rng.group(1)}s", header_rest):
            y1 += 5
        if re.search(rf"{rng.group(2)}s", header_rest):
            y2 += 5
        # Span without month → anchor mid-year (07); prefer explicit YYYY-MM in #### title.
        return f"{(y1 + y2) // 2}.07"

    m = DATE_YM_RE.search(header_rest)
    if not m:
        if "备查" in header_rest:
            return "2026.00"
        return "2000.00"
    if m.group(1):
        y = int(m.group(1))
        if m.group(2):
            return f"{(y + int(m.group(2))) // 2}.07"
        if m.group(5):
            mo = int(m.group(5))
            if 1 <= mo <= 12:
                return f"{y}.{m.group(5)}"
            return f"{y}.07"
        return f"{y}.00"
    if m.group(3):
        return f"{int(m.group(3)) + 5}.00"
    if m.group(4):
        y = int(m.group(4))
        mo = m.group(5) or "00"
        if mo != "00" and not (1 <= int(mo) <= 12):
            mo = "07"
        return f"{y}.{mo}"
    return "2000.00"


def _split_title(header_rest: str) -> tuple[str, str, str]:
    """Return (headline_en, headline_zh, name_secondary)."""
    title = re.sub(r"^[◆★·]\s*", "", header_rest.strip())
    title = re.sub(r"^\d{4}s[—–-]+\s*·\s*", "", title)
    title = re.sub(r"^\d{4}s(?:[—–-]\d{4})?s?\s*·\s*", "", title)
    title = re.sub(r"^\d{4}s[—–-]\s*·\s*", "", title)
    title = re.sub(r"^\d{4}(?:[—–-]\d{4})?(?:-\d{2}){0,2}\s*·\s*", "", title)
    title = title.strip()
    zh = ""
    if "（" in title:
        en_part, zh_part = title.split("（", 1)
        zh = zh_part.rstrip("）").strip()
        title = en_part.strip()
    parts = [p.strip() for p in re.split(r"\s*/\s*", title) if p.strip()]
    headline = parts[0] if parts else title
    secondary = parts[1] if len(parts) > 1 else ""
    if not zh and "（" in header_rest:
        zm = re.search(r"（([^）]+)）", header_rest)
        if zm:
            zh = zm.group(1)
    return headline, zh, secondary


def _normalize_ppt_asset_path(path: str) -> str:
    """Return path relative to timeline-deck/ (ppt/reference-assets/…)."""
    if path.startswith("./"):
        path = path[2:]
    elif path.startswith("../"):
        path = path[3:]
    return path


def _first_img(body: str) -> tuple[str, str]:
    imgs = _imgs(body)
    return imgs[0] if imgs else ("", "")


def _imgs(body: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for m in IMG_RE.finditer(body):
        path = _normalize_ppt_asset_path(m.group(1))
        cap = ""
        alt = re.search(r"!\[([^\]]*)\]", m.group(0))
        if alt and alt.group(1).strip():
            cap = alt.group(1).strip()
        out.append((path, cap))
    return out


def _subs(body: str, limit: int = 3) -> list[dict]:
    out = []
    for line in SUB_RE.finditer(body):
        raw = line.group(1).strip()
        if "子概念" in raw:
            continue
        en = raw
        zh = ""
        if "（" in raw and "）" in raw:
            en = raw.split("（", 1)[0].strip()
            zh = raw.split("（", 1)[1].rstrip("）").strip()
        elif "·" in raw:
            bits = [b.strip() for b in raw.split("·", 1)]
            en, zh = bits[0], bits[1] if len(bits) > 1 else ""
        out.append({"en": en, "zh": zh or en})
        if len(out) >= limit:
            break
    return out


def _has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text or ""))


def _sentence_en(text: str, headline: str) -> str:
    """Return text only when already mostly English; else empty (filled by enrich)."""
    text = (text or "").strip()
    if not text:
        return ""
    if _has_cjk(text):
        return ""
    ascii_ratio = sum(1 for c in text if ord(c) < 128) / max(len(text), 1)
    if ascii_ratio > 0.45:
        return text
    return ""


def parse_sections(text: str) -> list[dict]:
    if STOP_BEFORE in text:
        text = text.split(STOP_BEFORE)[0]
    chunks = re.split(r"(?=^#### )", text, flags=re.MULTILINE)
    entries: list[dict] = []
    seen_ids: set[str] = set()

    for chunk in chunks:
        if not chunk.startswith("#### "):
            continue
        hm = HEADER_RE.match(chunk.strip().split("\n")[0])
        if not hm:
            continue
        tier_mark, header_rest = hm.group(1) or "", hm.group(2).strip()
        headline_en, headline_zh, secondary = _split_title(header_rest)
        ym = _parse_ym(header_rest)
        body = chunk[chunk.find("\n") + 1 :] if "\n" in chunk else ""

        bullets = {m.group(1).strip(): m.group(2).strip() for m in BULLET_RE.finditer(body)}
        one = ONE_LINER_RE.search(body)
        one_liner = one.group(1).strip() if one else ""
        scenario = SCENARIO_RE.search(body)
        scenario_zh = scenario.group(1).strip() if scenario else ""

        bg = bullets.get("背景", "")
        problem = (
            bullets.get("痛点", "")
            or bullets.get("痛点（出现前）", "")
            or bullets.get("解决的问题", "")
        )
        typ = bullets.get("类型", "Concept")
        people = bullets.get("人物/机构", "")
        source = bullets.get("论文/来源", "")

        chain_up = ""
        chain_out = ""
        cu = CHAIN_UP_RE.search(body)
        co = CHAIN_OUT_RE.search(body)
        if cu:
            chain_up = cu.group(1).strip()
        if co:
            chain_out = co.group(1).strip()

        imgs = _imgs(body)
        subs = _subs(body)

        base_id = _slug(headline_en or header_rest)
        eid = base_id
        n = 2
        while eid in seen_ids:
            eid = f"{base_id}-{n}"
            n += 1
        seen_ids.add(eid)

        if eid in YM_BY_SLUG:
            ym = YM_BY_SLUG[eid]
        elif ym == "2000.00":
            ym = "2015.00"  # last-resort; prefer explicit year in #### title

        zh_body = one_liner or scenario_zh or ""
        scenario_en = _sentence_en(scenario_zh or "", headline_en)
        thesis_en = _sentence_en(one_liner or "", headline_en)
        bg_en = _sentence_en(bg, headline_en) if bg and not _has_cjk(bg) else ""
        problem_en = (
            _sentence_en(problem, headline_en) if problem and not _has_cjk(problem) else ""
        )

        tier = "core" if tier_mark == "◆" else "key" if tier_mark == "★" else "ref"
        sub = headline_en[:18] if len(headline_en) <= 18 else headline_en[:16] + "…"

        ep: dict = {
            "id": eid,
            "ym": ym,
            "sub": sub,
            "type": "milestone",
            "bilingualLayout": "editorial",
            "contentStatus": "parsed",
            "tier": tier,
            "headlineEn": headline_en,
            "headlineZh": headline_zh or headline_en,
            "typeLabelEn": typ[:80],
            "scenarioEn": scenario_en,
            "scenarioZh": scenario_zh,
            "en": thesis_en,
            "zh": zh_body,
            "bgEn": bg_en,
            "bg": bg,
            "problemEn": problem_en,
            "problem": problem,
        }
        if secondary:
            ep["nameSecondary"] = secondary
        if people:
            ep["peopleEn"] = people[:120]
        if source:
            ep["source"] = source[:200]
        if subs:
            ep["subs"] = subs
        if chain_up:
            ep["chainUp"] = chain_up[:160]
        if chain_out:
            ep["chainOut"] = chain_out[:200]
        if imgs:
            ep["img"] = imgs[0][0]
            if imgs[0][1]:
                ep["imgCap"] = imgs[0][1][:120]
        if len(imgs) > 1:
            ep["img2"] = imgs[1][0]
            if imgs[1][1]:
                ep["img2Cap"] = imgs[1][1][:120]
        if tier_mark:
            ep["tierMark"] = tier_mark

        entries.append(ep)

    entries.sort(key=lambda e: (e["ym"], e["id"]))
    return entries


def load_timeline_entries(path: Path | None = None) -> list[dict]:
    path = path or TIMELINE_PATH
    return parse_sections(path.read_text(encoding="utf-8"))
