# 场景 1 · 代码 review 助手

> 痛点：PR 来了要看半天；跨文件的问题容易漏；不同 reviewer 视角不一致，新人 PR 反复返工。

---

## 1. 业务痛点

你团队每周有 N 个 PR。现状：

- reviewer 在 GitHub / Gitea / GitLab 上来回看 diff
- 跨文件的改动（比如改了函数签名）容易漏掉调用方
- 新人 PR 的常见问题（命名、测试、错误处理）每次都要重复指出
- review 质量取决于谁有空

**目标**：让 Claude Code 基于 PR diff + 项目上下文，输出结构化 review 意见，人做最终判断。

---

## 2. MVP（最小可工作版本）

### 2.1 输入输出

- **输入**：一个 PR 的 diff（`git diff main...feature`）
- **输出**：Markdown 格式的 review 意见，分 4 类：
  - 🔴 阻塞问题（必须改才能合）
  - 🟡 建议改进（可以合，下个 PR 改）
  - 🟢 亮点（值得保留）
  - ❓ 不确定（reviewer 看一眼）

### 2.2 实现步骤

#### 步骤 1：准备练习数据

在练习目录下建一个 feature 分支：

```bash
cd ~/llm-workshop/practice
git checkout -b feature/add-farewell
# 改 hello.py：加 farewell 函数（故意不加测试）
git add hello.py
git commit -m "feat: add farewell"
git diff main...feature
```

#### 步骤 2：写 Skill

`.claude/skills/review-pr/SKILL.md`：

```markdown
---
name: review-pr
description: 对一个 git diff 做结构化代码 review。当用户说"review 这个 PR"、"review 一下 diff"时使用。
---

# 角色
你是资深 reviewer，关注正确性、可读性、测试覆盖、风险。

# 任务
对给定的 git diff 输出 review 意见，分 4 类：
- 🔴 阻塞问题
- 🟡 建议改进
- 🟢 亮点
- ❓ 不确定（需人判断）

# 约束
- 禁止编造 diff 里没有的代码
- 禁止建议"未来可能需要"的功能
- 每条意见必须附 `file:line` 引用
- 若 diff 里没有测试改动，必须标 🔴

# 示例
（自填一个，参考 01-basics §1 的 few-shot 写法）

# 输出格式
## Review 概览
- 影响文件：N 个
- 阻塞：X / 建议：Y / 亮点：Z / 不确定：W

## 🔴 阻塞
- `path/to/file.py:42` — 问题描述

## 🟡 建议
...

## 🟢 亮点
...

## ❓ 不确定
...
```

#### 步骤 3：跑起来

```bash
claude
```

在 `claude>` 里：

```
review-pr 一下当前分支相对 main 的 diff
```

或直接：

```
review-pr 一下 git diff main...feature 的输出
```

### 2.3 验收标准

- [ ] Skill 被自动调用（不是手动 @）
- [ ] 输出包含 4 个分类
- [ ] 每条意见有 `file:line` 引用
- [ ] 漏测试时被 🔴 标出

---

## 3. 进阶改造（3 选 1）

### 3.1 加项目上下文（推荐，最简单）

在 `CLAUDE.md` 里写：

```markdown
## Code Review 约定
- 函数必须有 type hint
- 公共函数必须有 docstring
- 必须有对应 pytest 测试
- 禁止 print，用 logging
```

Skill 跑时自动带上这些约定。**这就是 Context Engineering 的最小落地**。

### 3.2 加 MCP（中等）

接 `@modelcontextprotocol/server-git`，让 Skill 能查 git history：

- 这个文件上次是谁改的
- 这个函数最近 3 次 commit 改了什么
- 有没有相关的历史 PR

MCP 配置：

```json
{
  "mcpServers": {
    "git": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-git", "--repository", "/绝对路径/practice"]
    }
  }
}
```

### 3.3 加 Harness（难，但展示效果好）

在 `settings.json` 加 hook：当 Claude Code 检测到自己被要求"标记为 approved"或"合并"时，强制停下来问人。

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'reviewer 必须人工确认合并动作'"
          }
        ]
      }
    ]
  }
}
```

---

## 4. 上生产要加什么

参考 [01-basics/05-harness-checklist.md](../01-basics/05-harness-checklist.md)，本场景特别关注：

- **权限**：Skill 只能读 git，不能 `git push` / `git merge`
- **HITL**：AI review 只是建议，合并必须人点
- **审计**：每次 review 输出存档，可回溯
- **评测**：准备 10 个已知问题的 PR 作为黄金集，定期跑 Skill 看召回
- **降级**：Skill 失败时不能阻塞人工 review 流程

---

## 5. Session 4 展示建议

- 1 段录屏（≤ 3 min）：从一个 PR 到拿到结构化 review 的全过程
- Skill 源码（贴 GitHub Gist 或仓库）
- 至少 3 个真实 PR 的 review 输出对比（AI 意见 vs 你最终判断）
- 至少 1 个"AI 漏掉的问题"——展示你知道边界
- 进阶项做了哪个，效果如何

---

## 6. 常见坑

- **diff 太大爆 Context**：先 `git diff --stat` 看影响面，再分文件 review
- **AI 误报跨文件问题**：它看不到调用方时，会猜——在约束里写"禁止猜测未在 diff 中的代码"
- **AI 建议太啰嗦**：约束里写"每类最多 3 条，多了按严重性排序保留前 3"
- **新人 PR 被 AI 吓到**：在 prompt 里加"对新人 PR 优先给修改示例而不是批评"
