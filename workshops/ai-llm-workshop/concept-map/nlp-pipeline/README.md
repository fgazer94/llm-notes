# Concept Map · 传统 NLP 流水线

> **不覆盖** [`../graph.json`](../graph.json)。产出仅供人工审阅的 `output/graph-extracted.json`。

## 思路（vs 直接生成）

| 步骤 | 方法 |
|------|------|
| 1. 语料 | 本地 `CONCEPT-COVERAGE` / `TIMELINE` / `STORYLINE` + 远程文章/术语表（见 `sources.yaml`） |
| 2. 抓取 | `01_fetch_corpus.py` → `corpus/raw/*.txt` |
| 3. 术语 | Glossary `###` 标题、Markdown `**粗体**`、领域短语表、段落 **TF-IDF**（纯 Python） |
| 4. 关系 | 同段 **共现** ≥2 次 → `related` 边（带 `weight`） |
| 5. 对齐 | 与手工 `graph.json` 的 `id`/`label` 模糊匹配，标记 `matchedManual` |

可选增强（需 `pip install -r requirements.txt`）：YAKE 关键词、sklearn TF-IDF、BeautifulSoup 解析。

## 运行

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/concept-map/nlp-pipeline
python3 run_pipeline.py
```

产出：

- `output/graph-extracted.json` — 候选节点/边
- `output/terms-ranked.json` — TF-IDF 与 Top 术语
- **`output/MERGE-CANDIDATES.md`** — 高置信待合并清单（勾选后合并）
- `output/merge-candidates.json` — 同上（机器可读）
- `corpus/manifest.json` — 抓取清单

## 合并到正式图谱（人工）

1. 对比 `graph-extracted.json` 与 `../graph.json`
2. 只合并 **英文关键名词** + 有共现证据的边
3. `python3 ../rebuild-graph.py` 或手工编辑 `KEEP_COVERAGE_IDS`
4. `python3 ../enrich-graph.py`

## 扩展语料

编辑 `sources.yaml` 增加 `remote.url` 或 `local.path`，重新 `run_pipeline.py`。
