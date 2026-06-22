# 概念关系图（Concept Map）· 标准规范

> **状态**：2026-06-04 · **v1**（`M` 快捷键 · vis-network · 力导向 + 时间滤镜）  
> **实现**：[prototype-dial-v2.html](./prototype-dial-v2.html)（样式）+ [concept-map-runtime.js](./concept-map-runtime.js) + [presenter-runtime.js](./presenter-runtime.js)（`initConceptMap`）  
> **数据**：[../concept-map/graph.json](../concept-map/graph.json) · 校验 [../concept-map/enrich-graph.py](../concept-map/enrich-graph.py)

---

## 1. 定位

| 维度 | Timeline Deck（讲演） | **概念图谱（本规范）** |
|------|----------------------|------------------------|
| 基本单元 | 一页 epoch | **关键字 / 概念节点** |
| 主视图 | 时间河 scroll-snap | **力导向关系图** |
| 数据真源 | `epochs-data.json` | **`graph.json`**（手工维护节点 + 语义边） |
| 打开方式 | — | **`M`** 全屏叠加（与 `O` 同级，非新 slide） |
| 跳转 | 表盘 / 全览 thumb | **双击节点** → `deck.goToIndex(refs.deckIndex)` |

图谱用于 **关系探索**；年表页用于 **按时间讲故事**。二者绑定在同一 HTML 入口，但 **不** 把 91 页当作图节点全集。

---

## 2. 快捷键与 Esc 优先级

| 键 | 行为 |
|----|------|
| **`M`** | 打开概念图（仅打开；`M` 不关闭） |
| **`O`** | 缩略图全览（互斥：开 M 会关 O，开 O 会关 M） |
| **`Esc`** | 附图 lightbox → **概念图** → 全览 → 提词 `N` |

概念图打开时：观众窗 **↑↓ / 滚轮 / Space** 不翻页（与全览一致）。

---

## 3. 图谱内交互

| 操作 | 行为 |
|------|------|
| 拖拽画布 / 滚轮 | 平移缩放（vis-network） |
| **单击节点** | 选中 + 右侧栏（摘要、邻接边、是否有年表页） |
| **双击节点** | 若有 `refs.deckIndex` → `goToIndex` 并关闭图谱 |
| **Until 年份滑块** | 隐藏 `firstSeen` 晚于该年的节点 |
| **P0–P4** | 按 `era`（part-0 … part-4）过滤 |
| **Search + Enter** | 定位首个匹配标签的节点 |

当前讲演页对应节点：按 `deckAnchor=primary` + `deckId === epoch.id` 解析；打开时 **选中并 fit 一阶邻域**（非全览）。数据维护：`concept-map/link-deck-anchors.py` → `enrich-graph.py`。

---

## 4. 数据模型

### 4.1 构建

编辑 [graph.json](../concept-map/graph.json)，然后：

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/concept-map
python3 link-deck-anchors.py   # 每 epoch 一个 primary 锚点（改 epochs 后必跑）
python3 enrich-graph.py
```

- `deckId` = 年表页 `id`；`deckAnchor: primary` → `refs.deckIndex`（`M` 聚焦 / 双击跳转）
- **不**从 TIMELINE / COVERAGE 自动扩图；纯时间顺序**不**作为边

### 4.2 节点（节选字段）

| 字段 | 说明 |
|------|------|
| `id` | slug |
| `label` / `labelZh` | 显示名 |
| `firstSeen` / `firstSeenYm` | 时间（年表锚点有值；纯 COVERAGE 词可能为空） |
| `era` | `part-0` … `part-4` |
| `tier` | `core` / `key` / `ref` / `sub` / `coverage` |
| `coverageTier` | M / S / A（来自 COVERAGE 表） |
| `refs.deckIndex` | 0-based 年表页索引（可双击跳转） |
| `deckAnchor` | `primary` = 该页在图谱中的主锚点（`M` 打开时聚焦） |

### 4.3 边类型

| `type` | 色 | 来源 |
|--------|-----|------|
| `depends_on` | 蓝 | `↑ 依赖` |
| `leads_to` | 绿 | `→ 引出` |
| `parallel` | 紫虚线 | `↔` |
| `part_of` | 灰 | 子概念 → 父里程碑 |
| `related` | 灰 | curated |

---

## 5. 代码分工

| 文件 | 职责 |
|------|------|
| `concept-map/graph.json` | 图谱真源 |
| `concept-map/enrich-graph.py` | 校验边端点 · 附加 `refs.deckIndex` |
| `concept-map-runtime.js` | overlay · vis-network · 滤镜 · 双击跳转 |
| `presenter-runtime.js` | `M` / `Esc` · 与 `initOverview` 互斥 |
| `prototype-dial-v2.html` | `.timeline-concept-map*` CSS · 页脚快捷键 |

**依赖**：首次打开图谱从 unpkg 加载 vis-network（需 HTTP + 网络）。离线可改为 vendoring。

**不接** `?preview=` iframe 模式（与全览 spec 一致）。

---

## 6. 与 OVERVIEW-MODE 对照

| | `O` 全览 | `M` 概念图 |
|--|---------|-----------|
| 画布 | 91 × iframe 幻灯片 | 力导向 **概念** 图 |
| 单击 | 跳页 + 关闭 | 选中 + 侧栏 |
| 双击 | — | 跳年表页 + 关闭 |
| 数据 | `epochs-data` | `graph.json` |

---

## 7. 后续（非阻塞）

- [ ] vendoring vis-network（内网彩排无 CDN）
- [ ] 在 `graph.json` 中增补节点 `summary` 与语义边
- [x] 每 epoch 一个 `deckAnchor: primary`（`link-deck-anchors.py`，89/89）
- [ ] 页内 **subs 支柱** 作为二级锚点（`part_of` 边 + 多节点聚焦）
- [ ] 无 primary 时的「最近里程碑」启发式（已由 primary 覆盖）
- [ ] 时间轴 **播放** 动画（逐年显现子图）
