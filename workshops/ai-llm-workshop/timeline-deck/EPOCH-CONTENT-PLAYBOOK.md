# Timeline Deck · Epoch 编排 Playbook（v3）

> **状态**：2026-06-02  
> **设计方法（定稿）**：[DESIGN-METHOD.md](./DESIGN-METHOD.md) — 信息分层、editorial 七区、文案、**notes 八段**、**附图 lightbox**、迁移流程  
> **交互原型**：[prototype-dial-v2.html](./prototype-dial-v2.html)  
> **内容真源**：[CONCEPT-TIMELINE.md](../CONCEPT-TIMELINE.md)（先改年表，再改 Deck，见年表 **§0.2**）  
> **视觉 token / 交付自检**：[DESIGN-DELIVERY.md](./DESIGN-DELIVERY.md)  
> **讲者模式**：[PRESENTER-MODE.md](./PRESENTER-MODE.md) · 字段 `notes` · **`S` / `N`**

---

## 1. 硬性规则（7 条）

| # | 规则 |
|---|------|
| 1 | **年表真源**：先改 `CONCEPT-TIMELINE`，再改 `#epochs-data` |
| 2 | **观众屏仅英文**：标题、场景副题、thesis、Background/**Target gap · before**、子概念、底链、角标 — 全部用 `*En` 或英文字段；**不在幻灯片上渲染中文行** |
| 3 | **中文进讲者稿**：年表里的中文（场景、一句话、背景/问题、子概念、`headlineZh` 等）写入 **`notes`**（或留空由 `buildDefaultNotes()` 从 `zh` / `scenarioZh` 等自动拼「中文对照」块） |
| 4 | **布局 `editorial`**：顶标签 → 主标题 → 场景副题 → 左文右图 → 底链 + 角标（见 §2） |
| 5 | **标题语义**：`headlineEn` = 最重要概念词；`nameSecondary` = 专名/论文 |
| 6 | **一屏封顶**：不竖排堆全年表字段；子概念 ≤3；无纵向溢出 |
| 7 | **入口**：彩排只用 `prototype-dial-v2.html` + HTTP（见 [README](./README.md)） |

**已废弃（勿再写入 Agent 上下文）**：模式 C′（EN 主 + ZH cite 上屏）、L0–L4 字母层级、guizang 组件映射、`bilingualLayout: inline` 作为目标、`todayZh` 底栏字段、`titleEn/titleZh` 双标题上屏。

---

## 2. 页面骨架（`editorial`）

```text
┌─────────────────────────────────────────────────────────────┐
│ deck-topmeta：date ◆ sub · type · people · source · tags    │
│ deck-title-row：headlineEn · nameSecondary                  │
│ deck-subtitle：scenarioEn（English scenario）               │
├──────────────────────────────┬──────────────────────────────┤
│ deck-main                     │ deck-aside（figure / rail） │
│  · deck-thesis（en）          │                             │
│  · deck-rows Background/**Target gap · before**│                            │
│  · deck-subs ≤3（subs[].en）  │                             │
├──────────────────────────────┴──────────────────────────────┤
│ deck-bottom：chainUp/chainOut（EN）· abbrevTags 右下角      │
└─────────────────────────────────────────────────────────────┘
```

| 对齐 | 说明 |
|------|------|
| 页眉/标题/底链 | **左对齐**（PPT 惯例） |
| `deck-body` | 左文右图在可用高度内均衡；**不要求整页数学居中** |

**反模式**：2×2 四宫格、stack 灰框双语、`scenarioZh` 上屏、`todayZh` 底栏、Significance 重复行。

---

## 3. JSON 字段（editorial 里程碑）

| 字段 | 观众屏 | 讲者 `notes` |
|------|--------|----------------|
| `headlineEn` | 主标题 | 可选 `headlineZh` 对照 |
| `nameSecondary` | 次要专名 | — |
| `scenarioEn` | 副标题（场景） | `scenarioZh` 对照 |
| `en` | Thesis 一句 | `zh` 对照 |
| `bgEn` / `problemEn` | Row 正文（**完整句**；`problemEn` = **针对的痛点·出现前**，见 CONCEPT-TIMELINE §0.3） | `bg` / `problem` 对照（讲者：**针对痛点（出现前）**） |
| `subs[].en` | 子概念 | `subs[].zh` 对照 |
| `chainUp` / `chainOut` | 底栏 pill（**英文**） | 可补充中文解说 |
| `abbrevTags[]` | 右下角（**英文**） | — |
| `relatedTags[]` / `typeLabelEn` / `peopleEn` / `source` | 顶栏 | — |
| `img` / `imgCap` | 右栏（**点击放大** lightbox） | — |
| `notes` | 不显示 | **手写优先** · **中英成对**（`notes-en` / `notes-zh` 或 EN/中 各一行）；无则 `buildDefaultNotes()` 兜底 |

`bilingualLayout`：仅认 **`"editorial"`**（历史值 `"inline"` 仍映射同一渲染，新数据请写 `editorial`）。

遗留 `titleEn` / `titleZh` / `headlineZh`：仅供 `buildDefaultNotes()` 与表盘 `sub`；**不渲染到 editorial 标题行**。

---

## 4. 迁移 checklist（每条 ◆）

- [ ] 从 CONCEPT-TIMELINE 提取英文字段上屏；中文写入 `notes` 或保留 `zh`/`scenarioZh` 等供自动对照  
- [ ] `headlineEn` + `nameSecondary`；`scenarioEn` 写好  
- [ ] `bgEn` / `problemEn` 各 **一句完整英文**（非关键词串）；`subs` ≤ 3，仅 `en` 上屏  
- [ ] `chainUp` / `chainOut` 英文；**不设 `todayZh`**（与今日并入 `notes` 或 `chainOut` 一句）  
- [ ] `bilingualLayout: "editorial"`  
- [ ] HTTP 打开原型：无溢出 · **点附图测 lightbox** · `S`/`N` 彩排 `notes`（八段中英对照）  

---

## 5. 设计方法全文

版面、语言分层、文案完整句、讲者稿八段、**附图点击遮罩放大**、反模式与迁移流程 → **[DESIGN-METHOD.md](./DESIGN-METHOD.md)**（1976 试稿固化，改稿前先读）。

---

## 6. 参考

| 资源 | 路径 |
|------|------|
| **设计方法** | [DESIGN-METHOD.md](./DESIGN-METHOD.md) |
| 原型 | [prototype-dial-v2.html](./prototype-dial-v2.html) |
| 演讲者 | [PRESENTER-MODE.md](./PRESENTER-MODE.md) |
| 表盘 | [LAYOUT-DIAL-v2.md](./LAYOUT-DIAL-v2.md) |
| 年表 | [CONCEPT-TIMELINE.md](../CONCEPT-TIMELINE.md) |
