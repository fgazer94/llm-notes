# 概念图节点规范（graph.json）

## 显示语言（默认）

| 字段 | 语言 |
|------|------|
| **`label`** / **`displayLabel`** | **英文**（关键名词） |
| **`labelZh`** | 中文对照（可选） |

## 纳入范围

1. **STORYLINE 主线**（除 P0「业务计算机化」、P2「搜索排序」等铺垫句）  
2. **附录 D ◆ 24** 里程碑  
3. **`tier: org`**：OpenAI、Anthropic、Google、DeepSeek…  
4. **COVERAGE 关键名词白名单**：框架/模型/技术名（LangChain、CoT、GraphRAG、vLLM…）— 见 `rebuild-graph.py` 中 `KEEP_COVERAGE_IDS`

**不纳入**：合规/等保、钉钉飞书、表头碎片、参数微调词（temperature/top-p）、Palantir 碎片（Object/Link/Action）、低代码长尾等。

## 重建图谱

```bash
python3 rebuild-graph.py
python3 enrich-graph.py
```

勿再对全量 COVERAGE 跑 `expand-domain-edges.py` 域内全连接（会产生上千条弱相关边）。
