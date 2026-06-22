# AI LLM Workshop · Deck Brief（guizang 重建）

> **唯一叙事源**：[STORYLINE.md](../STORYLINE.md)  
> **概念备料**：[CONCEPT-COVERAGE.md](../CONCEPT-COVERAGE.md)（口播/追问，不堆进主线屏）  
> **版式规范**：`_vendor/guizang-ppt-skill/` · **Style A 杂志风** · **靛蓝瓷** · `layouts.md` Layout 1–10

## 原则

1. **一条销售线索**贯穿：获客 → 跟进 → 报价 → 审批 → 复盘。  
2. **短前史 ~12 min**，**LLM 栈 ~58 min**，演示+收束 ~20 min。  
3. 屏上只放**主线**；标 `备料` 的页时间紧可跳过（Palantir、框架、龙虾、Dify 等）。  
4. **禁止**沿用旧 `ppt/catalog*`、`exhibit`、`case-ribbon` 或任何客户定制 CSS。

## 页表（22 页）

| # | Layout | 主线/备料 | 内容 |
|---|--------|-----------|------|
| 01 | 1 封面 hero dark | 主线 | 封面 |
| 02 | 4 左文 | 主线 | 主链句 + callout |
| 03 | 6 Pipeline dark | 主线 | 线索五步 |
| 04 | 3 stat grid-6 | 主线 | 技术进化 GPS |
| 05 | 2 幕封 hero light | 主线 | Part 0 |
| 06 | 3 stat grid-4 | 主线 | P0–P3 |
| 07 | 2 幕封 hero dark | 主线 | Part 1 LLM |
| 08 | 3 stat grid-3 | 主线 | GPT-3 / 对齐 / Prompt |
| 09 | 9 对比 dark | 主线 | 幻觉 vs RAG |
| 10 | 6 Pipeline | 主线 | RAG 六步 |
| 11 | 9 对比 | 备料 | Palantir vs RAG |
| 12 | 8 大引用 hero | 主线 | 知道 ≠ 能办 |
| 13 | 9 对比 | 主线 | Function Call |
| 14 | 6 Pipeline dark | 主线 | ReAct |
| 15 | 9 对比 | 主线 | ReAct vs R1 |
| 16 | 5 网格 callout | 备料 | 框架/龙虾/Dify… |
| 17 | 3 stat | 主线 | Skills / Harness |
| 18 | 9 对比 dark | 主线 | MCP |
| 19 | 9 对比 | 备料 | OpenClaw vs Harness |
| 20 | 3 stat dark | 主线 | L1/L2/L3 |
| 21 | 4 左文右图 | 主线 | RAG 演示图 |
| 22 | 8 收束 hero | 主线 | Takeaway |

## 构建

```bash
cd ppt-guizang
python3 build.py
open index.html
# 杂志风无 swiss validator；生成后浏览器翻页自检
```
