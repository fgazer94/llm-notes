# 缩略图全览（Overview）· 标准规范

> **状态**：2026-06-04 · **定稿**（Timeline Dial v2 主线）  
> **实现**：[prototype-dial-v2.html](./prototype-dial-v2.html)（样式）+ [presenter-runtime.js](./presenter-runtime.js)（`initOverview`）  
> **关联**：[PRESENTER-MODE.md](./PRESENTER-MODE.md)（讲者窗 `S` · 共用 `?preview=N` 机制）

---

## 1. 目标（产品语义）

| 诉求 | 标准行为 |
|------|----------|
| 彩排 / 讲课时**远距离跳转** | 一眼看到多页**可辨认的幻灯片画面**（非仅年份列表） |
| 与观众屏**像素一致** | 缩略图与当前 epoch 使用**同一 HTML + CSS** |
| 页数多（本 Workshop ~91） | **懒加载**，滚动进入视口再加载；首屏可接受短暂占位 |
| 不破坏时间轴 UX | 全览是**叠加层**；关闭后仍用表盘 / 滚轮细调 |

**快捷键（观众窗，与 html-ppt 对齐）**：

| 键 | 行为 |
|----|------|
| **`O`** | 打开全览（仅打开，不用 `O` 关闭） |
| **`Esc`** | 关闭全览（优先级：附图 lightbox → 全览 → 提词抽屉 `N`） |

---

## 2. 方案结论（定稿 · 勿回退）

### 采用：**懒加载 `?preview=N` iframe 网格**

每条缩略图 = 一个 iframe，地址为：

```text
{deckUrl}?preview={N}    # N 为 1-based，与 html-ppt / 讲者窗一致
```

iframe 内走与讲者磁贴**相同的 preview-only 分支**（`data-preview="1"` · 只显示 `.epoch.is-preview-active`）。

### 不采用（已验证失败或体验差）

| 方案 | 结论 |
|------|------|
| **DOM `cloneNode` + scale**（guizang 横向页可行） | 在 **CSS Grid + flex 按钮** 下 16:9 槽**塌成细条**；91 页全量 clone 也慢 |
| **91 个 iframe 一次挂载** | 内存与请求过大 |
| **构建期静态 PNG 缩略图** | 可作对外发布增强；**非**彩排主线，避免与 CSS 漂移 |
| **纯 JSON 文字卡片**（无画面） | 可作占位，**不能**替代「能看见版式」的跳转 |

---

## 3. 思路与架构

### 3.1 与讲者窗共用「单页预览管道」

```mermaid
flowchart TB
  subgraph audience [观众窗 prototype-dial-v2.html]
    Deck[TimelineDialDeck · scroll-snap]
    OV[Overview 叠加层 · grid]
  end
  subgraph perThumb [每个可见缩略图]
    IF[iframe deckUrl?preview=N]
    PV[preview-only · 隐藏表盘/头尾]
    EP[单个 .epoch.is-preview-active]
  end
  Deck -->|同一 HTML 源| IF
  IF --> PV --> EP
  OV -->|点击| Deck
```

**核心原则**：不维护「截图页」或第二套 slide HTML；**预览 = 再打开一份 deck，带 query 只显示第 N 页**。

### 3.2 异步数据与 preview 初始化（必做）

`epochs-data.json` 在 `fetch` 之后才 `bootDeck()` 渲染 `.epoch`。  
若 preview 在 **DOMContentLoaded** 时初始化且 `getEpochSections()` 仍为空，iframe 会**全部像封面/空白**。

**标准 boot 顺序**（`presenter-runtime.js`）：

1. URL 含 `?preview=` → **仅**走 `bootPreviewWhenReady()`，**不**初始化观众窗 `initAudienceMode`。
2. `initPreviewMode()` 失败（无 section）→ 监听 **`timeline-dial-ready`** 再执行。
3. `initPreviewMode` 可重复调用以刷新 `showEpoch(i)`；`message` / `data-preview` 只绑定一次（`previewModeBound`）。

### 3.3 懒加载策略

| 机制 | 参数 / 行为 |
|------|-------------|
| **IntersectionObserver** | `root` = **可滚动的** `.timeline-overview-grid`（勿用外层 flex 容器） |
| **rootMargin** | `240px` 上下，提前加载即将进入视口的格 |
| **首屏预热** | 打开全览时，对 `nearestIndex ± 6..+18` 立即 `mountPreview` |
| **占位** | iframe 加载前显示 `.overview-mini-poster`（`ym` + 标题）；`load` 后加 `.is-loaded` 隐藏 poster |
| **缩放** | iframe 固定 **1920×1080** 画布，`transform: scale(min(cw/1920, ch/1080))` 居中 |

### 3.4 布局规范（可读缩略图）

| 项 | 值 |
|----|-----|
| 列数 | 默认 **3** 列；`minmax(280px, 1fr)`；≥1600px 宽屏 **4** 列 |
| 预览槽 | `aspect-ratio: 16/9` · `min-height: 140px` · **`display: block`** 卡片（避免 flex 子项压扁） |
| 卡片结构 | `.overview-thumb` → `.overview-mini`（iframe）+ `.overview-label`（序号 + 标题） |
| 当前页 | `.is-current` 霓虹描边；`scrollIntoView` 滚到可见 |

### 3.5 Esc / 导航互斥

- 全览打开：`html.timeline-overview-open` · `body` `overflow: hidden`。
- 观众窗 `↑↓` / Space：若 `TimelineDialOverview.isOpen()` 则**不**翻页。
- 打开全览时关闭 **`N` 提词抽屉**。

---

## 4. 代码分工与复用清单

| 位置 | 职责 |
|------|------|
| `prototype-dial-v2.html` | `.timeline-overview*` / `.overview-*` CSS；`data-preview` 全屏单页样式；footer 快捷键提示 |
| `presenter-runtime.js` | `initOverview(deck)` · `OVERVIEW_GRID_VER` · `mountPreview` · `initPreviewMode` / `bootPreviewWhenReady` |
| `TimelineDialDeck` | `getSlideMeta()` · `getNearestIndex()` · `goToIndex()` · `onNavigate()` |

**接到新 deck 时检查**：

- [ ] 单 HTML 入口 + `epochs-data.json`（或等价）异步 boot 并派发 **`timeline-dial-ready`**
- [ ] 每页有稳定 **0-based index** 与 **1-based `?preview=N`**
- [ ] `getSlideMeta()[i].title` 用于 label / poster
- [ ] preview 模式隐藏 chrome（表盘、头尾、全览层自身）
- [ ] HTTP 服务（禁 `file://`）
- [ ] 更新 `presenter-runtime.js` 的 **`?v=`** 或缓存策略，避免浏览器旧脚本

**版本戳**：`gridEl.dataset.overviewVer` 与常量 `OVERVIEW_GRID_VER`（当前 `iframe-v2`）不一致时自动重建网格。

---

## 5. 与 guizang / html-ppt 对照

| 维度 | guizang | html-ppt | **timeline-deck（本规范）** |
|------|---------|----------|---------------------------|
| 打开 | `Esc` 切换 | `O` | **`O` 开 / `Esc` 关** |
| 缩略图来源 | `cloneNode` + scale | 同左 | **`?preview=N` iframe** |
| 页数 | ~23 | 任意 | **~91 + 懒加载** |
| 导航模型 | 横向离散页 | 横向 | **纵向 scroll-snap + 表盘** |

表盘负责**沿时间细调**；全览负责**按画面回忆并跳转**。二者互补。

---

## 6. 常见问题

| 现象 | 原因 | 处理 |
|------|------|------|
| 全是细横条 | 旧版 DOM clone + flex 压扁 | 硬刷新；确认加载 `presenter-runtime.js?v=overview-iframe-v3` |
| 缩略图都像 Cover | preview 在 JSON 加载前初始化 | 已用 `timeline-dial-ready`；确认 iframe URL 带正确 `?preview=` |
| 全览空白 / 404 | 非 HTTP 或 `epochs-data.json` 失败 | `./serve-local.sh 8765` |
| `O` 报错 `isOpen is not a function` | `initOverview` 返回值缺方法 | 已修；刷新脚本 |
| 滚动全览变慢 | 已加载 iframe 过多 | 可接受则保持；后续可做「离屏卸载 iframe」优化 |

---

## 7. 后续可选优化（非阻塞）

- [ ] 离屏 thumb 卸载 iframe，降低长跑内存
- [ ] 全览内 `/` 搜索 `title` / `sub`（91 条时）
- [ ] 构建期 WebP 缩略图（对外分发 / 录屏）

---

## 8. 相关文档

| 文档 | 说明 |
|------|------|
| [PRESENTER-MODE.md](./PRESENTER-MODE.md) | 讲者窗 `S` · BC 同步 · 与全览共用 preview |
| [README.md](./README.md) | timeline-deck 索引 |
| [HTML-PPT-SKILL-EVAL.md](./HTML-PPT-SKILL-EVAL.md) | 三条呈现线对照 |
