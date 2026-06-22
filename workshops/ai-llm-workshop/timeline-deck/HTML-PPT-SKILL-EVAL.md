# html-ppt-skill 评估（Workshop · Timeline Deck）

> **上游**：[lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill)（MIT）  
> **本仓副本**：[`../_vendor/html-ppt-skill/`](../_vendor/html-ppt-skill/)（~21MB shallow clone）  
> **对照**：[`prototype-dial-v2.html`](./prototype-dial-v2.html) · [`EPOCH-CONTENT-PLAYBOOK.md`](./EPOCH-CONTENT-PLAYBOOK.md) · [`ppt-guizang/`](../ppt-guizang/)

---

## 本地预览

**Workshop 时间轴主线（含已移植的演讲者模式）** — 勿与下方 html-ppt 评估站混淆：

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/timeline-deck
./serve-local.sh 8765
# → http://127.0.0.1:8765/timeline-deck/prototype-dial-v2.html  （按 S 开讲者窗）
```

**html-ppt 布局/主题参考**（可选）：

```bash
cd OntoAgent/docs/topics/ai-llm-workshop/_vendor/html-ppt-skill
python3 -m http.server 8777
```

| URL | 看什么 |
|-----|--------|
| http://127.0.0.1:8777/templates/layout-showcase.html | **31 种单页布局**（每 2.8s 轮播） |
| http://127.0.0.1:8777/templates/theme-showcase.html | **36 主题**（iframe 隔离对比） |
| http://127.0.0.1:8777/templates/full-decks-index.html | **15 套整稿模板** |
| http://127.0.0.1:8777/templates/full-decks/presenter-mode-reveal/index.html | **演讲者模式**（观众窗按 `S`） |
| http://127.0.0.1:8777/templates/full-decks/tech-sharing/index.html | 技术分享脚手架 |
| http://127.0.0.1:8777/templates/full-decks/knowledge-arch-blueprint/index.html | 蓝图 / 架构风 |

**键盘**：`←` `→` 翻页 · `S` 打开放讲窗（CURRENT / NEXT / SCRIPT / TIMER）· `T` 换主题 · `O` 缩略图网格 · `?preview=N` 单页无 chrome 预览（与讲者窗 iframe 同源，颜色一致）。

---

## 值得肯定的点

### 1. 布局模式（31 layouts）

- **Token 设计系统**：`assets/base.css` + 单文件换肤 `assets/themes/*.css`，适合批量改 Workshop 视觉而不改结构。
- **单页即组件**：`templates/single-page/*.html` 带真实 demo 数据，可直接 copy 进 deck，比从零写 CSS 快。
- **与 Workshop 内容形态的映射**（粗匹配）：

| html-ppt layout | Timeline / Playbook 对应 |
|-----------------|---------------------------|
| `cover` / `section-divider` | L 层章节头、◆ 里程碑封面 |
| `two-column` / `image-hero` | **editorial** split（左文右图） |
| `bullets` / `pillar` 类（kpi-grid、process-steps） | subs / 三支柱 |
| `big-quote` / `stat-highlight` | callout-bi 金句 |
| `timeline`（横向 5 点） | **不是** dial-v2 纵向弧线；仅作「一页内小时间条」 |
| `comparison` / `pros-cons` | 概念对比页（STORYLINE 旁证） |
| `code` / `terminal` | API / Prompt 示例页 |
| `arch-diagram` / `flow-diagram` | 架构图占位（可接 reference-assets） |

### 2. 演示模式（Presenter Mode）

- **`S` 键**：独立窗口 + 四张可拖拽磁贴（当前页 / 下一页 / 逐字稿 / 计时），`BroadcastChannel` 与观众窗同步。
- **`?preview=N` + postMessage**：讲者预览与观众页 **同一 HTML/CSS**，无截图漂移——比传统 PPT 演讲者视图可靠。
- **`presenter-mode-reveal`**：每页 `<aside class="notes">` 150–300 字口语提示，规则见 `references/presenter-mode.md`。

对 **90 分钟布道课**：若最终采用「离散翻页」讲法（guizang 或 html-ppt 整稿），演讲者模式 **可直接用**；若坚持 **纵向 scroll-snap 时间轴**，需自建等价物（notes 抽屉 + 同步），html-ppt **不会**自动适配 dial 交互。

---

## 与当前三条线的关系

```mermaid
flowchart LR
  subgraph content [内容源]
    CT[CONCEPT-TIMELINE.md]
  end
  subgraph decks [呈现]
    TD[timeline-deck dial v2\n纵向弧线 + epoch inline]
    GZ[ppt-guizang\n横向页]
    HP[html-ppt-skill\n横向 slide + runtime]
  end
  CT --> TD
  CT --> GZ
  CT -.->|可导出 N 页| HP
```

| 维度 | timeline-deck (dial v2) | guizang-ppt | html-ppt-skill |
|------|-------------------------|-------------|----------------|
| 导航 | 滚轮 + 左侧表盘 + **`O` 全览** | 横向翻页 + `Esc` 全览 | 横向翻页 + **`O` Overview** |
| 信息架构 | 一条时间河、◆ 锚点 | 章节 / 页表 | 任意页序 |
| 语言 | **观众屏 EN** · 中文 `notes` | guizang 双语页 | 需按 layout 手工套 |
| 演讲者模式 | ✅ `S`/`N` + **`O` 全览**（[OVERVIEW-MODE.md](./OVERVIEW-MODE.md)） | 视 guizang 能力 | ✅ 成熟 |
| 主题/动效 | 自定义 instrument 风 | guizang 主题 | 36 主题 + 47 动画 |
| 构建 | 单 HTML + JSON | `build.py` | 零构建静态 |

---

## 建议结论（2026-06-01 评估草案）

| 场景 | 建议 |
|------|------|
| **保留 dial-v2 作为主舞台** | ✅ 继续；左侧弧线是 Workshop 差异化，不宜换成纯横向 deck |
| **Epoch 正文排版** | 从 html-ppt **借鉴** `two-column` / `image-hero` / `big-quote` 的 HTML 结构与 token，**不必**整仓迁入 runtime |
| **STORYLINE / L1–L16 章节页、可跳附录** | 可用 html-ppt **`tech-sharing`** 或 **`knowledge-arch-blueprint`** 起稿；或继续 guizang |
| **讲师彩排 / 逐字稿** | ✅ **已移植** 至 `prototype-dial-v2.html`（`S` + `presenter-runtime.js`）；JSON 字段 `notes`（HTML） |
| **整仓替换 timeline-deck** | ❌ 不推荐；`timeline` layout 是横向五点，与纵向里程碑 UX 不一致 |

**已落地（2026-06）**

- 经验全文：[PRESENTER-MODE.md](./PRESENTER-MODE.md)（`presenter-runtime.js` + `prototype-dial-v2.html`）。
- Epoch JSON 可选 `notes`（HTML）；无则由 `en`/`zh` 自动生成简短提示。

**仍可借鉴 html-ppt**

1. 用 `two-column` 布局做章节子 deck POC（非必须）。
2. 其余 ◆ 里程碑补全 150–300 字 `notes`（见 `references/presenter-mode.md` 三铁律）。

---

## 许可与维护

- MIT，可 vendored；更新见 [`../_vendor/README.md`](../_vendor/README.md)。
- 本评估随 dial / Playbook 变更可增补；**不**表示已切换主线 deck。
