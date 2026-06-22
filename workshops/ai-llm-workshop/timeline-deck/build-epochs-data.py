#!/usr/bin/env python3
"""Generate epochs-data.json: all CONCEPT-TIMELINE #### entries + curated overrides."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from concept_timeline_parser import load_timeline_entries  # noqa: E402
from deck_screen_enrich import enrich_epoch  # noqa: E402

OUT = ROOT / "epochs-data.json"
CURATED = ROOT / "epochs-curated.json"

# Milestones kept in CONCEPT-TIMELINE but omitted from the dial deck (Workshop trim).
DECK_SKIP_IDS: frozenset[str] = frozenset({
    "rule-engine",
    "商业-expert-system-与-xcon",
    "osl",
})

# Appendix-D hand-tuned slides → parser milestone id (see concept_timeline_parser slugs)
CURATED_TO_PARSED_ID: dict[str, str] = {
    "1956": "artificial-intelligence",
    "1976": "expert-system",
    "knowledge-graph": "knowledge-graph",
    "2000s-ontology": "owl-web-ontology-language",
    "palantir": "palantir",
    "recommendation": "recommendation",
    "imagenet": "imagenet",
    "cuda": "cuda",
    "gan": "gan",
    "diffusion-models": "diffusion-models",
    "alphago": "alphago",
    "digital-twin": "digital-twin",
    "data-fabric": "data-fabric",
    "sequence-to-sequence": "sequence-to-sequence",
    "skills": "skills",
    "claude-code": "claude-code",
    "manus": "manus",
    "dify-coze-n8n": "dify",
    "china-t2i": "kling-wanxiang-kolors",
    "2012": "deep-learning",
    "2013": "word2vec",
    "rnn": "rnn",
    "2015": "knowledge-distillation",
    "2017": "transformer",
    "2020-scaling": "scaling-laws",
    "2020-llm": "llm",
    "2020-gpt3": "gpt-3",
    "2020-rag": "rag",
    "2021-codex": "codex",
    "2021-clip": "clip",
    "2021-lora": "lora",
    "2022-cot": "chain-of-thought",
    "2023-tot": "tree-of-thoughts",
    "2022-sd": "stable-diffusion",
    "2022-react": "react",
    "2022-rlhf": "rlhf",
    "2022-chatgpt": "chatgpt",
    "2022-cai": "constitutional-ai",
    "2023-gpt4": "gpt-4",
    "2023-gemini": "gemini",
    "2023-m365-copilot": "microsoft-copilot",
    "2023-prompt": "prompt-engineering",
    "2023-tools": "function-calling",
    "2023-sandbox": "code-interpreter",
    "2024-4o": "gpt-4o",
    "2024-context": "context-engineering",
    "2024-harness": "harness",
    "2024-o1": "openai-o1",
    "2024-mcp": "mcp",
    "2025-r1": "deepseek-r1",
    "2026-openclaw": "openclaw",
    "2026-hermes": "hermes-agent",
}


def notes(*sections: tuple[str, str]) -> str:
    parts = ['<p><strong>~2–3 min</strong> · EN on screen; bilingual cues below.</p>']
    labels = [
        "Title",
        "Scenario",
        "Thesis",
        "Background",
        "Target gap · before",
        "Figure",
        "Pillars",
        "Footer",
    ]
    for i, (en, zh) in enumerate(sections):
        lab = labels[i] if i < len(labels) else f"§{i + 1}"
        parts.append(
            f'<p><strong>{lab}</strong><br>'
            f'<span class="notes-en">{en}</span><br>'
            f'<span class="notes-zh">{zh}</span></p>'
        )
    return "".join(parts)


def _auto_notes(ep: dict) -> str:
    subs = ep.get("subs") or []
    pillar_en = subs[0]["en"] if subs else "—"
    pillar_zh = subs[0].get("zh", "") if subs else "—"
    fig_en = (
        "Figure on the right—click to enlarge."
        if ep.get("img")
        else "—"
    )
    fig_zh = "右图可点击放大。" if ep.get("img") else "—"
    foot_en = " · ".join(
        x
        for x in (
            ("↑ " + ep["chainUp"]) if ep.get("chainUp") else "",
            ("→ " + ep["chainOut"]) if ep.get("chainOut") else "",
        )
        if x
    ) or "—"
    foot_zh = ep.get("chainOut") or ep.get("chainUp") or "—"
    zh_title = ep.get("headlineZh") or ""
    title_zh = (
        f"主概念中文：{zh_title}。"
        if zh_title and zh_title != ep.get("headlineEn")
        else "对照 CONCEPT-TIMELINE 本条。"
    )
    thesis_en = ep.get("en") or "—"
    thesis_zh = ep.get("zh") or "—"
    return notes(
        (
            f"<strong>{ep.get('headlineEn', '')}</strong>.",
            title_zh,
        ),
        (ep.get("scenarioEn", "")[:280], (ep.get("scenarioZh") or "")[:280]),
        (thesis_en[:280], thesis_zh[:280]),
        (ep.get("bgEn", "")[:280], (ep.get("bg") or "")[:280]),
        (ep.get("problemEn", "")[:280], (ep.get("problem") or "")[:280]),
        (fig_en, fig_zh),
        (pillar_en[:120], pillar_zh[:120] or "—"),
        (foot_en[:200], foot_zh[:200]),
    )


def _load_curated_by_parsed_id() -> dict[str, dict]:
    if not CURATED.is_file():
        return {}
    by_curated_id = {
        ep["id"]: ep
        for ep in json.loads(CURATED.read_text(encoding="utf-8"))
        if ep.get("type") == "milestone"
    }
    out: dict[str, dict] = {}
    for curated_id, parsed_id in CURATED_TO_PARSED_ID.items():
        if curated_id not in by_curated_id:
            continue
        row = dict(by_curated_id[curated_id])
        row["contentStatus"] = "curated"
        out[parsed_id] = row
    return out


def _apply_curated(parsed: list[dict], curated_map: dict[str, dict]) -> list[dict]:
    result: list[dict] = []
    for ep in parsed:
        pid = ep["id"]
        if pid in DECK_SKIP_IDS:
            continue
        if pid in curated_map:
            c = enrich_epoch(dict(curated_map[pid]), curated=True)
            c["id"] = pid
            if ep.get("tier"):
                c["tier"] = ep["tier"]
            result.append(c)
            continue
        row = enrich_epoch(dict(ep))
        if not row.get("notes"):
            row["notes"] = _auto_notes(row)
        result.append(row)
    result.sort(key=lambda e: (e.get("ym", ""), e.get("id", "")))
    return result


def _cover(milestones: list[dict]) -> dict:
    tiers = {"core": 0, "key": 0, "ref": 0}
    for m in milestones:
        t = m.get("tier") or "ref"
        tiers[t] = tiers.get(t, 0) + 1
    n = len(milestones)
    core = tiers.get("core", 0)
    key = tiers.get("key", 0)
    ref = tiers.get("ref", 0)
    return {
        "id": "cover",
        "ym": "1956",
        "sub": "Overview",
        "type": "cover",
        "titleEn": "AI / LLM Concept Timeline",
        "titleZh": "人工智能 · 大语言模型 · 概念年表",
        "zh": "1956—2026 · 概念出现时间与演进脉络。",
        "en": "1956 — 2026 · how key ideas emerged and connected.",
        "bg": "",
        "problem": "",
        "source": "",
        "img": "",
        "notes": (
            "<p>欢迎。用<strong>一条时间河</strong>串起 AI/LLM 全部概念——"
            "对照 <code>CONCEPT-TIMELINE.md</code> 每条 <code>####</code>。</p>"
            f"<p>本版 <strong>{n} 个里程碑</strong>（◆ {core} · ★ {key} · · {ref}）；"
            "精修页见 <code>contentStatus: curated</code>，其余为解析草稿。</p>"
            "<p>左侧滚轮、右侧按 epoch 滚动；演讲者 <strong>S</strong> / 提词 <strong>N</strong>。</p>"
            "<p>下一格：<strong>1956</strong> Artificial Intelligence。</p>"
        ),
    }


def main() -> None:
    parsed = load_timeline_entries()
    curated_map = _load_curated_by_parsed_id()
    milestones = _apply_curated(parsed, curated_map)
    for ep in milestones:
        img = ep.get("img") or ""
        if "ppt/eference-assets" in img:
            raise SystemExit(f"Corrupt img path in {ep.get('id')}: {img}")
    epochs = [_cover(milestones)] + milestones
    # Narrative speaker scripts (90-min story arc) override auto/legacy notes.
    from speaker_notes_narrative_v1 import apply_narrative_notes  # noqa: WPS433

    epochs = apply_narrative_notes(epochs)
    OUT.write_text(
        json.dumps(epochs, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    curated_n = sum(1 for m in milestones if m.get("contentStatus") == "curated")
    print(
        f"Wrote {len(epochs)} epochs ({len(milestones)} milestones, "
        f"{curated_n} curated, {len(milestones) - curated_n} parsed) → {OUT}"
    )


if __name__ == "__main__":
    main()
