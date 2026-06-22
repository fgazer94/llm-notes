# Concept Map · 概念关系图数据

图谱 **唯一真源**：[graph.json](./graph.json)。讲演按 **`M`** 加载。

节点规范：[GRAPH-NODES.md](./GRAPH-NODES.md)（**英文 label** + 关键名词范围）

## 维护

| 脚本 | 用途 |
|------|------|
| [rebuild-graph.py](./rebuild-graph.py) | **重建**：主线 + ◆ + 关键名词 + 组织（推荐基线） |
| [link-deck-anchors.py](./link-deck-anchors.py) | **年表锚点**：每 epoch 一个 `deckAnchor: primary`（改 `epochs-data.json` 后必跑） |
| [enrich-graph.py](./enrich-graph.py) | 校验边 · `refs.deckIndex` |
| [normalize-graph-nodes.py](./normalize-graph-nodes.py) | 仅修正 label 为英文（小改时用） |

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/concept-map
python3 rebuild-graph.py
python3 link-deck-anchors.py
python3 enrich-graph.py
```

手工增删 COVERAGE 词：改 `rebuild-graph.py` 的 `KEEP_COVERAGE_IDS` 后重新 `rebuild-graph.py`。

**传统 NLP 抽词/共现**（抓取语料 → 候选图，不覆盖 `graph.json`）：[nlp-pipeline/](./nlp-pipeline/README.md)  
待合并勾选清单：[nlp-pipeline/output/MERGE-CANDIDATES.md](./nlp-pipeline/output/MERGE-CANDIDATES.md)

归档的旧管线（全量 COVERAGE、域内全连接）见 [_archive/](./_archive/README.md)。

## 规范

[../timeline-deck/CONCEPT-MAP-MODE.md](../timeline-deck/CONCEPT-MAP-MODE.md)
