# Timeline Deck · 设计方法（定稿）

> **状态**：2026-06-02 · 经 **1976 Expert System / MYCIN** 试稿验证  
> **实现**：[prototype-dial-v2.html](./prototype-dial-v2.html)（`renderEditorialEpoch` · `renderZoomableFigure` · `#figure-lightbox`）  
> **规则速查**：[EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md)（7 条硬性 + JSON 表）  
> **讲者操作**：[PRESENTER-MODE.md](./PRESENTER-MODE.md) · **VW 交付**：[DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md)

本文固化「内容怎么分层、版面怎么排、文案怎么写、图怎么交互、讲者稿怎么配」——后续 ◆ 里程碑与 Agent 改稿**默认遵循**，勿再引入已淘汰方案（C′ 上屏、2×2 四宫格、`todayZh` 等）。

---

## 1. 设计目标

| 目标 | 做法 |
|------|------|
| 90 分钟布道可讲清「为何在这个年代出现」 | 年表真源 + 场景副题 + Background/**Target gap · before** **完整句** |
| 投影一眼能扫 | 观众屏 **仅英文**、一屏封顶、左文右图 |
| 中文听众不丢信息 | **讲者稿**中英成对（`notes` · `S` / `N`） |
| 架构/示意看不清 | 右栏缩略图 + **点击遮罩大图**（lightbox） |
| 彩排不忘词 | `notes` 与屏幕 **八段对齐**，提示信号而非照念全文 |

---

## 2. 信息分层（核心思路）

```text
CONCEPT-TIMELINE（中文为主 · 真源）
        │
        ├─► 观众屏 #epochs-data · editorial · 英文字段上屏
        │
        └─► notes（HTML）· 中英成对 · 不渲染到幻灯片
```

| 层 | 载体 | 语言 | 典型字段 |
|----|------|------|----------|
| **观众** | 右侧 epoch 正文 | **EN only** | `headlineEn`, `scenarioEn`, `en`, `bgEn`, `problemEn`, `subs[].en`, `chain*`, `img` |
| **讲者** | `<aside class="notes">` | **EN + 中 成对** | `scenarioZh`, `zh`, `bg`, `problem`, `subs[].zh`, 口播「与今日」等 |
| **表盘** | 左侧 dial | 短标签 | `ym`, `sub`（可与中文 sub 并存） |

**不要**在观众屏做「英文主行 + 中文 cite 第二行」（原 C′）——中文全部进 `notes`。

---

## 3. Editorial 版面（七区）

与 Playbook §2 一致；记忆口诀：**顶标 → 标题 → 场景 → 左文右图 → 底链角标**。

| 区 | 类名 / 字段 | 设计要点 |
|----|-------------|----------|
| 顶栏 | `deck-topmeta` | 类型、人物、论文、相干概念 — **标签**，不贴段落 |
| 标题 | `deck-title-row` | **概念** `headlineEn` + **专名** `nameSecondary`（如 MYCIN） |
| 副题 | `deck-subtitle` ← `scenarioEn` | 业务可感知 **一句场景**（完整句） |
| 左栏 | `deck-main` | thesis `en` → Background → **Target gap · before** → ≤3 pillars |
| 右栏 | `deck-aside` | **真图** `img`；无图用 `railVisual` 或 pillars 示意 |
| 底栏 | `deck-bottom` | `chainUp` / `chainOut`（EN）；`abbrevTags` **右下** |

**对齐**：页眉/标题/底链 **左对齐**；`deck-body` 左右均衡，**不**整页垂直居中。

---

## 4. 文案写法

### 4.1 必须写完整句的字段

`scenarioEn`、`bgEn`、`problemEn` — 听众应能回答「当时为什么需要」「具体缺什么/撞什么墙」。

**Target gap · before**（`problemEn`）= **本概念针对的**、在其出现**之前**的缺口/撞墙。正文宜写清主体（Teams / Researchers / …）。**不是**本概念局限（→ `subs` / `chainOut`），**不是**本概念贡献（→ `en` thesis）。详见 [CONCEPT-TIMELINE §0.3](../CONCEPT-TIMELINE.md#03-痛点-vs-贡献-vs-局限decktarget-gap--before语义)。

| 反例 | 正例（1976 Target gap · before） |
|------|----------------------------------|
| `Narrow-domain, auditable, replayable decisions` | *Clinicians needed narrow-domain therapy advice—e.g. bacteremia antibiotics—where every recommendation could be traced and replayed, not hidden in a black-box score.* |
| `Plain RNNs forget context; hard to parallelize`（本概念局限） | *NLP needed models that read sequences step-by-step and carry context—static word vectors alone could not model sentence order.* |
| `Disambiguate homonyms and traverse relations`（能力清单） | *Keyword search and flat documents could not reliably disambiguate entities or traverse explicit business relations.* |

### 4.2 可略短的字段

| 字段 | 形式 |
|------|------|
| `en`（thesis） | 一句撞墙/意义收束 |
| `subs[].en` | `Title — short clause`（pillar 卡片） |
| `chain*` / `abbrevTags` | 短标签、箭头链 |

### 4.3 与今日

不写 `todayZh` 底栏；口播放在 **`notes` ⑧ Footer** 或 `chainOut` 末尾一句（如 LLM 与规则引擎 **并存**）。

---

## 5. 讲者稿 `notes`（八段中英对照）

与屏幕自上而下对齐；每段建议 **`<span class="notes-en">` + `<span class="notes-zh">`**（提词器里 EN 白、中文 neon 绿）。

| 段 | 指屏幕 | 内容 |
|----|--------|------|
| ① Title | 主标题 + 次要专名 | 概念 vs 案例 |
| ② Scenario | 副标题 | `scenarioEn` / `scenarioZh` |
| ③ Thesis | 绿框 callout | `en` / `zh` |
| ④ Background | Background 行 | `bgEn` / `bg` |
| ⑤ Target gap · before | Target gap · before 行 | `problemEn` / `problem`（讲者中文：**针对痛点（出现前）**） |
| ⑥ Figure | 右图 | 指图要点；**可提示「可点击放大」** |
| ⑦ Pillars | 三格 | 各一句，勿念太长 |
| ⑧ Footer | ↑→ 与右下角 | 依赖链 + 与今日口播 |

**节奏**：提示信号 + 加粗关键词；约 **2–3 分钟/页**。样例：`#epochs-data` 中 `id: "1976"` 的 `notes`。

无手写 `notes` 时：`buildDefaultNotes()` 用 `en` + 自动「中文对照」块兜底 — **彩排前仍建议手写八段**。

---

## 6. 附图与 Lightbox（点击遮罩大图）

### 6.1 为何这样做

- 16:9 右栏 (`deck-aside`) 高度有限，`object-fit: contain` 下图上小字看不清。
- 工作坊需要看清架构/流程图细节，但**不应**把图放大占满整页破坏 editorial 左文右图平衡。
- **折中**：幻灯片上保持「视觉 lead」缩略图；需要时 **一次点击** 全屏遮罩查看大图（类似 PPT 全屏看图，但不离开时间轴）。

### 6.2 交互定稿

| 操作 | 行为 |
|------|------|
| 点击附图（或聚焦后 Enter/Space） | 打开 `#figure-lightbox` |
| 点击深色背景 / `×` / `Esc` | 关闭 |
| Lightbox 打开时 | `↑↓` / `Space` **不**翻 epoch（避免误触） |
| 视觉提示 | `Click to enlarge` · `cursor: zoom-in` |

讲者预览 iframe（`?preview=N`）内 **同样生效**。

### 6.3 实现约定（改代码时勿破坏）

| 项 | 约定 |
|----|------|
| 渲染 | 凡有 `img` 的路径走 **`renderZoomableFigure(src, alt, cap)`**（editorial `renderInlineHero` · stack `renderFigures`） |
| DOM | `<figure class="figure figure-zoomable" tabindex="0" role="button">` + `img[data-zoom-src]` + `.figure-zoom-hint` + 可选 `.figure-cap` |
| 容器 | 页面级 `#figure-lightbox`（`ensureFigureLightbox()` 懒创建） |
| 样式 | `.figure-lightbox` · `.figure-lightbox-backdrop` · `.figure-lightbox-img`（max ~96vw×82vh） |
| 状态 | `html.figure-lightbox-open` 锁滚动 |

**无 `img`**：不套 lightbox；用 `railVisual` 示意或 pillars 占右栏（不可点击放大）。

### 6.4 内容与版权

- 路径：`../ppt/reference-assets/curated/...`（HTTP 服务必须能访问 `ppt/`）
- `imgCap`：显示在缩略图下 **与** lightbox 底部说明
- 外发前核对 [reference-assets/README.md](../ppt/reference-assets/README.md) 署名/LICENSE

---

## 7. 单条 ◆ 迁移流程（Agent / 人）

```text
1. 改 CONCEPT-TIMELINE 条目
2. 编辑 build-epochs-data.py（或 epochs-data.json）· notes 八段中英对照
3. python3 build-epochs-data.py  →  epochs-data.json
4. ./serve-local.sh → prototype-dial-v2.html 加载 JSON
5. 检查无溢出 · lightbox · S/N 彩排
```

**批量生成**：`concept_timeline_parser.py` 解析 → `deck_screen_enrich.py` 补全**观众屏英文**（`SCREEN_BY_ID`）并去重 → `build-epochs-data.py` 合并 `epochs-curated.json` → `epochs-data.json`；改年表后重跑 `python3 build-epochs-data.py`。

---

## 8. 反模式（勿回流）

| 反模式 | 替代 |
|--------|------|
| C′ 观众屏中英两行 | EN 屏 + `notes` 对照 |
| 2×2 四宫格堆字段 | editorial 七区 |
| Background/Target gap · before 形容词串 | 完整句（含主体：Teams / Researchers / …） |
| `todayZh` 底栏 | `notes` ⑧ 或 `chainOut` |
| 右栏假 SVG 架构 | 真图或 `railVisual` + lightbox |
| 新窗口 `target=_blank` 看图 | 站内 lightbox |
| 照念屏幕英文全文 | `notes` 提示信号 |

---

## 9. 文档索引

| 文档 | 用途 |
|------|------|
| **本文** | 设计方法定稿（思路 + lightbox + 迁移） |
| [EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md) | 硬性规则 + JSON 字段表 + checklist |
| [PRESENTER-MODE.md](./PRESENTER-MODE.md) | `S` / `N`、双窗、BC |
| [DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md) | VW token、交付 Checklist |
| [README.md](./README.md) | 本地启动与快捷键 |
| [CONCEPT-TIMELINE.md](../CONCEPT-TIMELINE.md) | 内容真源 |
