# AI LLM Workshop · guizang Deck（重建版）

> **2026-06**：摒弃旧 `ppt/catalog*` 流水线，按 guizang-ppt-skill 风格规范 + [STORYLINE.md](../STORYLINE.md) 重建。原 `_vendor/guizang-ppt-skill/` 未迁入本仓。

## 风格

| 项 | 选择 |
|----|------|
| **Style** | **A · 电子杂志 × 电子墨水**（`template.html`） |
| **主题** | **靛蓝瓷 Indigo Porcelain**（深靛蓝 + 瓷白） |
| **模板** | 衬线大标题 · WebGL 流体背景 · 杂志 chrome/foot |

## 文件

| 文件 | 作用 |
|------|------|
| [DECK-BRIEF.md](./DECK-BRIEF.md) | 22 页页表（主线 / 备料） |
| `build.py` | 从 `template.html` + 靛蓝瓷 `:root` 生成 `index.html` |
| `index.html` | 浏览器打开即放映 |
| `images/` | 配图（如 RAG 演示） |

## 使用

```bash
cd workshops/ai-llm-workshop/ppt-guizang
python3 build.py
open index.html
```

- **hero 页**透出 WebGL 背景（杂志感）
- 正文用 Layout 1–10：封面、幕封、stat-card、Pipeline、对比、大引用、左文右图
- chrome 标 **备料** 的页（#11 #16 #19）时间紧可跳过

## 旧目录

| 路径 | 状态 |
|------|------|
| `../ppt/catalog*`、`../ppt/exhibit` | **废弃**，勿再改；本仓 `../ppt/` 仅保留 reference-assets |
| `../_archive/` | 未迁入本仓；历史迭代到 AOS 仓库查阅 |

## 叙事与概念

- 主线：[STORYLINE.md](../STORYLINE.md)
- 追问词典：[CONCEPT-COVERAGE.md](../CONCEPT-COVERAGE.md)（不塞进屏上 bullet 墙）
