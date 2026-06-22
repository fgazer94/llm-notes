# 01-basics · 03 写一个 Skill

> 目标：把一个重复用的 Prompt 升级成 Skill，让它能被 Claude Code 自动发现并复用。
> 对应 Session 1 L12。
> 预计 30 分钟。

---

## Skill 是什么

**Skill = 一个带 frontmatter 的 Markdown 文件**，放在特定目录下，Claude Code 会自动发现并按需调用。

和"复制粘贴 Prompt"的区别：

| 方式 | 发现 | 复用 | 版本管理 |
|------|------|------|----------|
| 复制粘贴 | 你记得就行 | 每次贴 | 无 |
| Skill | Claude Code 自动识别 | 描述触发 | git 管理 |

---

## 目录约定

```
~/llm-workshop/practice/
├── .claude/
│   └── skills/
│       └── summarize-code/
│           └── SKILL.md
```

或放在用户级 `~/.claude/skills/` 下跨项目复用。

---

## 最小 Skill 模板

`.claude/skills/summarize-code/SKILL.md`：

```markdown
---
name: summarize-code
description: 把一个函数摘要成 1 句话 + 3 个 bullet。当用户要求"摘要代码"、"summarize this function"时使用。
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
- 禁止建议改进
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
潜在风险：未处理非数值类型
```

# 引用协议
每个 bullet 后附 `[line:N]` 表示对应源码行号。

# 输出格式
严格按示例的 Markdown 结构。
```

---

## Frontmatter 字段

| 字段 | 作用 | 写法要点 |
|------|------|----------|
| `name` | Skill 唯一标识 | 小写连字符，与目录名一致 |
| `description` | 触发依据 | **写清楚"什么时候用"**，模型靠这个判断要不要调 |

**`description` 是最重要的字段**——写不好，模型永远不会主动调用。

---

## 动手任务

### 1. 创建 Skill

按上面模板创建 `summarize-code` Skill。

### 2. 验证发现

在练习目录下：

```bash
claude
```

问：

```
帮我摘要一下 hello.py 里的 greet 函数
```

观察 Claude Code 是否**主动**调用了 `summarize-code` Skill（你会在输出里看到引用）。如果没调用，检查 `description` 是否写清了触发条件。

### 3. 升级 Skill

加一个参数：支持"摘要粒度"——`short`（1 句话）或 `detailed`（3 bullet + 风险）。

在 SKILL.md 顶部加：

```markdown
# 参数
- `granularity`: `short` | `detailed`（默认 `detailed`）
```

然后在任务段里写条件逻辑。再跑一次验证。

---

## 进阶：Skill 调 Skill

Skill 可以调用其它 Skill。例如你写一个 `review-pr` Skill，里面让模型先调 `summarize-code`，再调 `find-risks`。

这是 Session 1 L12 "Skills + Context Engineering" 的工程化体现——能力单元组合，而不是一坨大 Prompt。

---

## 反面案例

```markdown
---
name: helper
description: 帮助用户
---
你是一个助手。
```

问题：

- `description` 没说什么时候用 → 永远不会被自动调用
- 没有 task / constraint / 示例 → 调用了也答不好
- 等于没写

---

## 完成标志

- [ ] 至少 1 个 Skill 在 `.claude/skills/` 下
- [ ] Claude Code 能主动调用它（不靠你 `@` 引用）
- [ ] 跑过两次升级迭代（加字段 / 加示例）

完成后进 [04-mcp-local.md](./04-mcp-local.md)。
