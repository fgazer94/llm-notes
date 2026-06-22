# 演讲者模式 · 经验记录（Timeline Dial v2）

> **状态**：2026-06-02 · 已落地于 [prototype-dial-v2.html](./prototype-dial-v2.html) + [presenter-runtime.js](./presenter-runtime.js)  
> **来源**：从 [html-ppt-skill](https://github.com/lewislulu/html-ppt-skill)（MIT）移植磁贴讲者窗与 iframe 预览机制，**适配**纵向 scroll-snap 时间轴，而非替换为横向翻页 deck。

---

## 1. 为什么要做、做到哪

| 诉求 | 做法 |
|------|------|
| 90 分钟布道课需要**彩排 / 提词**，又怕忘词 | 观众窗仍用 **dial v2 时间河**；讲者用 **`S`** 开独立窗口看当前/下一页 + 逐字稿 + 计时 |
| 评估 html-ppt 的 31 布局与演讲者 UI | 布局**借鉴**即可；**演讲者 runtime** 迁入本项目，绑定 **唯一主线** `prototype-dial-v2.html` |
| 避免同事打开错入口 | 文档与 `index.html` 顶部条均指向 v2；**勿**用 `index.html` 或 `_vendor/html-ppt-skill` 做 Workshop 彩排 |

**明确不做的**：用 html-ppt 整仓替换时间轴；在 v0 `index.html` 上再实现一套讲者模式。

---

## 2. 本地怎么用（操作清单）

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/timeline-deck
./serve-local.sh 8765
# 浏览器：http://127.0.0.1:8765/timeline-deck/prototype-dial-v2.html
```

（勿仅在 `timeline-deck/` 起 `python3 -m http.server` 且 URL 为 `/prototype-dial-v2.html`，否则 `../ppt/` 附图 404。）

| 键 / 操作 | 窗口 | 作用 |
|-----------|------|------|
| **滚轮 / ↑↓ / Space** | 观众窗 | 在 epoch 间滚动或跳转；与讲者窗同步 |
| **`S`** | 观众窗 | 打开讲者弹窗（需**允许浏览器弹窗**） |
| **`O`** | 观众窗 | **缩略图全览**（标准见 [OVERVIEW-MODE.md](./OVERVIEW-MODE.md)；`Esc` 关闭） |
| **`N`** | 观众窗 | 底部提词抽屉（当前 epoch 的 `notes`） |
| **↑↓←→ / Space** | 讲者窗（焦点在讲者窗时） | 翻里程碑；经 `BroadcastChannel` 驱动观众窗滚动 |
| **焦点** | 按 `S` 后 | 默认回到**观众窗**，便于继续用 ↑↓ / 滚轮；点进讲者窗后用 ↑↓←→ 同步 |
| **`R`** | 讲者窗 | 重置计时 |
| 拖标题栏 / 右下角 | 讲者窗 | 移动、缩放四张磁贴；布局存 `localStorage`（按 pathname 区分） |

彩排建议：先滚到 **Cover** 或 **2017 Transformer**（已有示例 `notes`），按 **`S`** 确认 CURRENT/NEXT 预览与观众窗一致，再补其余 ◆ 的 `notes`。

---

## 3. 架构（双窗 + 无刷新预览）

```mermaid
sequenceDiagram
  participant A as 观众窗 prototype-dial-v2
  participant B as BroadcastChannel
  participant P as 讲者窗 popup
  participant I as iframe ?preview=N

  A->>P: S 打开，注入 slideMeta + deckUrl
  P->>I: 加载同一 HTML，仅显示 epoch N
  I-->>P: postMessage preview-ready
  P->>I: preview-goto idx（切 epoch，不 reload）
  A->>B: sync idx（滚动后 nearest 变化 · source=audience）
  B->>P: sync → 更新磁贴与逐字稿（不回传）
  P->>B: go idx（讲者按 ←→ · source=presenter）
  B->>A: go idx → scrollToIndex（观众窗忽略自己的 sync 回声）
```

**像素级预览**：讲者窗 CURRENT/NEXT 卡片内是 **iframe**，地址为  
`prototype-dial-v2.html?preview=1`（**1-based**，与 html-ppt 一致）。  
iframe 内 `presenter-runtime.js` 进入 **preview-only**：隐藏表盘/头尾，只显示一个 `.epoch.is-preview-active`。  
翻页时父窗口 `postMessage({ type: 'preview-goto', idx })`，**不改 iframe src**，避免闪烁。

**设计画布**：预览按 **1920×1080** 缩放进磁贴（与 `#stage` 16:9 一致）。极端窄屏下磁贴很小时字会变小，属预期。

### 缩略图全览（`O`）

与讲者窗**共用** `?preview=N` iframe 管道；网格懒加载、3–4 列 16:9 可读缩略图。  
**方案定稿、复用规范、禁止 DOM clone 回退** → [OVERVIEW-MODE.md](./OVERVIEW-MODE.md)。

---

## 4. 代码分工

| 文件 | 职责 |
|------|------|
| [prototype-dial-v2.html](./prototype-dial-v2.html) | 表盘 + epoch 渲染；内联 `TimelineDialDeck` API；每 epoch 可选 `<aside class="notes">`；`data-preview` 样式 |
| [presenter-runtime.js](./presenter-runtime.js) | 观众：`O` 全览 / `S`/`N`、BC 同步；iframe：`?preview=N` + `preview-goto` |
| [OVERVIEW-MODE.md](./OVERVIEW-MODE.md) | **全览标准**（懒加载 iframe 网格 · 异步 preview boot） |
| [DESIGN-METHOD.md](./DESIGN-METHOD.md) | 设计方法（`notes` 八段 · 附图 lightbox） |
| [EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md) | 硬性规则 + JSON 字段 |
| [_vendor/html-ppt-skill/](../_vendor/html-ppt-skill/) | **参考库**（布局 showcase、逐字稿写作三铁律）；**非** Workshop 彩排入口 |

### `TimelineDialDeck`（观众窗暴露给 runtime）

- `getNearestIndex()` / `goToIndex(i, smooth, fromRemote)` — 与讲者同步时 `fromRemote` 避免 BC 回声
- `getSlideMeta()` — `{ title, notes }[]` 供讲者窗 SCRIPT 卡
- `onNavigate(fn)` — 滚动导致 nearest 变化时通知 BC

### 逐字稿数据

- JSON 字段 **`notes`**：HTML 片段（可 `<p>`、`<strong>`、`<em>`），写入隐藏 `aside.notes`
- **editorial 里程碑**：`notes` 建议与屏幕 **八段对齐**（标题 → Scenario → thesis → Background → Problem → 图 → 支柱 → 底栏），每段 **`<span class="notes-en">` + `<span class="notes-zh">` 成对**（见 1976 样例）
- 无 `notes`：由 `buildDefaultNotes()` 用 `en` + **「中文对照」块**兜底；彩排前请手写完整 `notes`
- 写作节奏：150–300 字/epoch、口语、加粗关键词 — 见 `_vendor/html-ppt-skill/references/presenter-mode.md`

---

## 5. 迁移 html-ppt 时的关键决策

1. **保留纵向时间河 UX**  
   html-ppt 是离散 `.slide` + 横向翻页；我们是 `.epoch` + **scroll-snap**。讲者模式只同步 **nearest epoch 下标**，不改左侧表盘交互。

2. **同一 HTML 文件作 iframe 源**  
   不单独做「讲者专用截图页」，保证 CURRENT 与观众屏 CSS/字体一致（html-ppt 的核心优点）。

3. **独立 `presenter-runtime.js`**  
   避免单文件过长；升级 html-ppt 讲者逻辑时可 diff 对照 vendor 的 `assets/runtime.js`（约 `buildPresenterHTML` + preview 分支）。

4. **通道名**  
   `timeline-dial-presenter-` + `location.pathname`，避免同域多 deck 互相串台。

5. **入口文档纠错**  
   曾把评估文档里的 **8777 / html-ppt showcase** 与主线混淆；已统一为 **8765 + prototype-dial-v2**（见 [HTML-PPT-SKILL-EVAL.md](./HTML-PPT-SKILL-EVAL.md)）。

---

## 6. 常见问题

| 现象 | 原因 | 处理 |
|------|------|------|
| 按 `S` 没反应 | 弹窗被拦 | 浏览器允许本站弹窗；或地址栏旁弹窗图标 |
| 附图 404（`C3-1-embedding.png` 等） | 在 `timeline-deck/` 起服务且 URL 为 `/prototype-dial-v2.html` | 用 `./serve-local.sh` 或 workshop 根起服务，见 README |
| 讲者预览全白/缺图 | `file://` 打开 | 必须 HTTP；URL 见上 |
| 预览与观众颜色不一致 | 打开了 `index.html` 或别的 HTML | 确认 URL 含 **prototype-dial-v2.html** |
| 逐字稿太简陋 | 该 epoch 无 `notes` | 在 `#epochs-data` 补 `notes` 或从 STORYLINE 提炼 |
| 讲者 ←→ 观众不同步 | 两窗不同源路径 | 两窗须同一 origin + 同 pathname |
| **↑↓ 无效 / 点击表盘闪一下回弹** | `BroadcastChannel` 把消息也投递给发送方，观众窗误处理自己的 `go` | 已用 `source: audience/presenter` + `sync`/`go` 分流（2026-06） |

---

## 7. 后续工作

- [ ] 为 17 个 ◆ 补全 `notes`（优先 LLM 时代段）
- [ ] `build-timeline.py` 从 CONCEPT-TIMELINE 生成 JSON 时带上 `notes` 列（或旁路 markdown）
- [ ] 合并进正式 deck 前：在 `index.html` 替换策略里**默认跳转 v2**，或直接把 v2 重命名为生产文件名

---

## 8. 相关链接

| 文档 | 说明 |
|------|------|
| [README.md](./README.md) | timeline-deck 总索引 |
| [OVERVIEW-MODE.md](./OVERVIEW-MODE.md) | 缩略图全览标准 |
| [LAYOUT-DIAL-v2.md](./LAYOUT-DIAL-v2.md) | 左侧表盘 |
| [EPOCH-CONTENT-PLAYBOOK.md](./EPOCH-CONTENT-PLAYBOOK.md) | 右侧 epoch 正文 |
| [HTML-PPT-SKILL-EVAL.md](./HTML-PPT-SKILL-EVAL.md) | html-ppt 评估 vs 主线 |
| [DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md) | 设计交付 / VW 系统 / 交付 Checklist |
| html-ppt 上游 | https://github.com/lewislulu/html-ppt-skill |
| web-design-engineer 上游 | https://github.com/ConardLi/garden-skills/tree/main/skills/web-design-engineer |
