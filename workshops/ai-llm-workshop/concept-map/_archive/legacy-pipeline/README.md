# Legacy concept-map pipeline（已归档 · 2026-06）

单轨迁移前使用的工具与数据。`graph.json` 已吸收其中主线与附录 D / COVERAGE-S 初稿。

## 文件

| 文件 | 原用途 |
|------|--------|
| `build-concept-graph.py` | 从 CONCEPT-TIMELINE + CONCEPT-COVERAGE 生成 `concept-graph.json` |
| `concept-graph.json` | 旧运行时产物（252+ 节点） |
| `graph-curated.yaml` / `zh_to_en.yaml` | 构建期别名与中英映射 |
| `knowledge/` | STORYLINE 手工 nodes/edges（YAML + JSON） |
| `bootstrap_graph_json.py` | 一次性合并 knowledge + ◆24 + COVERAGE-S → 上级 `graph.json` |

## 若需重新 bootstrap（罕见）

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/concept-map/_archive/legacy-pipeline
python3 bootstrap_graph_json.py   # 写入 ../../graph.json
cd ../..
python3 enrich-graph.py
```

之后仍只维护 `graph.json`。
