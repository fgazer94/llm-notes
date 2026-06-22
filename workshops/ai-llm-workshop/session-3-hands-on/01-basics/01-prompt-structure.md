# 01-basics · 01 Prompt 结构

> 目标：能写出一份**可复用、可审计**的 Prompt，而不是"随手问"。
> 对应 Session 1 L4 / L13。
> 预计 20 分钟。

---

## 为什么这一节

随手问 → 随手答，结果随模型心情飘。Session 1 已经讲过 Prompt 六要素，这里只讲怎么落到代码与文档里。

---

## Prompt 六要素（实战版）

| 要素 | 业务句 | 实战写法 |
|------|--------|----------|
| **角色** | 谨慎的销售助理 | 在 `CLAUDE.md` 或 Skill frontmatter 的 `description` 里写 |
| **任务** | 三 bullet 出方案 | 在 prompt body 里明确指令 |
| **约束** | 不得臆测价目 | "禁止编造；查不到就回'未找到'" |
| **示例** | 输出 JSON 长这样 | 给 1 个 few-shot example |
| **引用协议** | 必须标注来源 | "每个结论后附 `[file:line]` 或 `source: <chunk_id>`" |
| **输出格式** | JSON / Markdown / 表格 | 在 prompt 末尾写明 schema |

---

## 动手任务：写一个"代码摘要 Prompt"

在 `~/llm-workshop/practice/prompts/` 下建 `summarize-code.md`：

```markdown
---
name: summarize-code
description: 把一个函数摘要成 1 句话 + 3 个 bullet
---

# 角色
你是资深代码 reviewer，擅长用一句话讲清函数意图。

# 任务
阅读给定的函数源码，输出：
1. 一句话摘要（≤ 30 字）
2. 3 个 bullet：输入 / 输出 / 副作用
3. 一行潜在风险（若无写"无明显风险"）

# 约束
- 禁止编造未在源码中出现的逻辑
- 禁止建议改进（那是另一个 prompt 的事）
- 摘要里不得出现函数名本身

# 示例
输入：
```python
def add(a, b):
    return a + b
```
输出：
```
摘要：对两个数值做加法
- 输入：两个数值 a, b
- 输出：a + b 的和
- 副作用：无
潜在风险：未处理非数值类型（字符串拼接会静默成功）
```

# 引用协议
每个 bullet 后附 `[line:N]` 表示对应源码行号。

# 输出格式
严格按示例的 Markdown 结构，不加额外标题。
```

---

## 怎么用这个 Prompt

### 方式 1：直接复制粘贴

在 Claude Code 里 `@summarize-code.md` 引用它，然后贴你的函数。

### 方式 2：做成 Skill

进 [03-skill-writing.md](./03-skill-writing.md) 把它升级成 Skill。

---

## 反面案例（不要这样写）

```
帮我看看这个函数怎么样
```

问题：

- 没角色 → 它不知道从什么角度评
- 没任务 → "怎么样"是模糊的
- 没约束 → 它会建议一堆改进（你只想要摘要）
- 没输出格式 → 每次结构都不一样，无法复用

---

## 完成标志

- [ ] `summarize-code.md` 已写好，六要素齐全
- [ ] 用它跑 3 个不同函数，输出结构一致
- [ ] 试一次"反面案例"写法，对比输出差异

完成后进 [02-context-budget.md](./02-context-budget.md)。
