# 纵向时间轴 · Milestone Deck

> **当前唯一交互主线**：[prototype-dial-v2.html](./prototype-dial-v2.html)（表盘滚轮 + epoch 正文 + 演讲者 `S` / 提词 `N`）  
> **设计方法**：[DESIGN-METHOD.md](./DESIGN-METHOD.md) · 布局：[LAYOUT-DIAL-v2.md](./LAYOUT-DIAL-v2.md) · 规则：[EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md) · 演讲者：[PRESENTER-MODE.md](./PRESENTER-MODE.md) · **全览**：[OVERVIEW-MODE.md](./OVERVIEW-MODE.md) · 交付：[DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md)  
> **v0 弧线版**（勿作彩排入口）：[index.html](./index.html) · [WIREFRAME-v1.md](./WIREFRAME-v1.md)

## 打开 v2 原型（当前评审）

附图在 **`ppt/reference-assets/`**（相对本目录经 **`timeline-deck/ppt` → `../ppt` 符号链接** 访问）。Deck 内 JS 会把 `ppt/…` 解析为 `/timeline-deck/ppt/…`，两种起服务方式均可。

**推荐**

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/timeline-deck
./serve-local.sh 8765
# → http://127.0.0.1:8765/timeline-deck/prototype-dial-v2.html
```

或 workshop 根目录起服务（与上等价）：

```bash
cd OntoAgent/docs/topics/ai-llm-workshop
python3 -m http.server 8765
# → http://127.0.0.1:8765/timeline-deck/prototype-dial-v2.html
```

也可仅在 `timeline-deck/` 起 `python3 -m http.server`（需保留 **`ppt` 符号链接**；clone 后若缺链：`ln -sfn ../ppt ppt`）。

**勿**用 `file://` 直接双击 HTML（`fetch(epochs-data.json)` 会被浏览器拦截）。

**备选**：在 `timeline-deck/` 下已提供符号链接 `ppt` → `../ppt`，也可 `cd timeline-deck && python3 -m http.server 8765` 后打开  
`http://127.0.0.1:8765/prototype-dial-v2.html`。

## 交互

| 操作 | 效果 |
|------|------|
| **滚轮 / 触控板** | 右侧内容区纵向滚动（scroll-snap 按 epoch） |
| **↑ / ↓ / PgUp / PgDn / Space** | 跳上一 / 下一里程碑 |
| **`M`** | **概念关系图**（力导向 · TIMELINE+COVERAGE · 见 [CONCEPT-MAP-MODE.md](./CONCEPT-MAP-MODE.md)；双击跳年表页） |
| **`O`** | **缩略图全览**（懒加载 `?preview=N` iframe · 见 [OVERVIEW-MODE.md](./OVERVIEW-MODE.md)；`Esc` 关闭） |
| **`S`** | **演讲者视图**（四磁贴：当前 / 下一 / 逐字稿 / 计时，与观众窗同步） |
| **`N`** | 底部提词抽屉（当前 epoch 逐字稿） |
| **点击左侧节点** | 跳到对应 epoch |
| **URL `#页签`** | 滚到某页后地址栏变为 `#cover`、`#transformer` 等（JSON `id`）；**刷新 / 收藏 / 后退** 可回到该页；备用 `#slide-12`（1-based 序号） |
| **点击右侧附图** | 遮罩展开大图（`Esc` / 点击背景 / × 关闭） |
| **左侧弧线** | 当前节点 Vivid Green 高亮；远近渐隐；弧段随进度点亮 |

## 结构

| 文件 | 说明 |
|------|------|
| [prototype-dial-v2.html](./prototype-dial-v2.html) | **当前主线**：表盘 + **90** 概念（全 `####`）editorial + 演讲者模式 |
| [DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md) | **设计交付经验**（VW 系统、四问、交付 Checklist；借鉴 web-design-engineer） |
| [PRESENTER-MODE.md](./PRESENTER-MODE.md) | **演讲者模式**（`S`/`N`、双窗同步、逐字稿、`notes`） |
| [OVERVIEW-MODE.md](./OVERVIEW-MODE.md) | **缩略图全览标准**（`O`/`Esc` · iframe 懒加载 · 复用清单） |
| [CONCEPT-MAP-MODE.md](./CONCEPT-MAP-MODE.md) | **概念关系图**（`M`/`Esc` · `graph.json` · 双击跳转） |
| [concept-map-runtime.js](./concept-map-runtime.js) | 概念图 overlay（vis-network） |
| [../concept-map/](../concept-map/) | 图谱真源 `graph.json` · `enrich-graph.py` |
| [serve-local.sh](./serve-local.sh) | 本地静态服务（workshop 根目录，附图可加载） |
| [presenter-runtime.js](./presenter-runtime.js) | 讲者 + 全览 runtime（`initOverview` · `initPreviewMode`） |
| [DESIGN-METHOD.md](./DESIGN-METHOD.md) | **设计方法定稿**（分层 · editorial · 文案 · notes 八段 · 附图 lightbox） |
| [EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md) | **Epoch 硬性规则** + JSON 字段表 |
| [HTML-PPT-SKILL-EVAL.md](./HTML-PPT-SKILL-EVAL.md) | **html-ppt-skill** 布局/演讲者模式评估（vendored） |
| [LAYOUT-DIAL-v2.md](./LAYOUT-DIAL-v2.md) | 左侧表盘布局与交互 |
| [index.html](./index.html) | v0 弧线版（对照） |
| [WIREFRAME-v1.md](./WIREFRAME-v1.md) | v1 线框 |

## 数据源

- 内容真源：[CONCEPT-TIMELINE.md](../CONCEPT-TIMELINE.md)（**§0—附录 B** 全部 `####`，至附录 C 前）
- 机器可读数据：[epochs-data.json](./epochs-data.json)（`python3 build-epochs-data.py` = 解析 + [epochs-curated.json](./epochs-curated.json) 覆盖）
- 解析器：[concept_timeline_parser.py](./concept_timeline_parser.py)
- 附图：`../ppt/reference-assets/curated/`（相对路径）

## 结构（续）

| [epochs-data.json](./epochs-data.json) | 全部 epoch JSON（editorial + 双语 `notes`） |
| [build-epochs-data.py](./build-epochs-data.py) | 解析全概念 + 合并精修页 → JSON |
| [epochs-curated.json](./epochs-curated.json) | 附录 D 等 hand-tuned 里程碑（勿提交密钥） |
| [concept_timeline_parser.py](./concept_timeline_parser.py) | `CONCEPT-TIMELINE.md` → epoch 字段 |

## PDF 视觉讲义（外发）

从完整观众屏 `#stage`（**含左侧时间轴表盘** + 顶栏/底栏）截图，合并为只读 PDF：

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/timeline-deck
chmod +x scripts/export-pdf.sh   # 首次
./scripts/export-pdf.sh
# → export/AI-LLM-Concept-Timeline-YYYYMMDD.pdf
```

依赖：**Google Chrome**、**Node.js** + 首次 `cd scripts && npm install`、**Pillow**。  
选项：`--from 1 --to 10` 试跑 · `--dpr 2`（默认，Retina 清晰）· `--keep-png` · `-o path/to/out.pdf`。

---

## 下一步（Phase 2）

- [x] **90** 条 `####` 迁入 `epochs-data.json`（editorial 统一版式）
- [x] 改年表 → `python3 build-epochs-data.py` 再生 JSON
- [x] `parsed` 条目屏上 EN 由 `deck_screen_enrich.py` 生成（可逐条改 `SCREEN_BY_ID`）
- [ ] 缺图里程碑补 reference-assets

