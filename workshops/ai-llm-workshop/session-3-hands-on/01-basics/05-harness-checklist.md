# 01-basics · 05 Harness 自检清单

> 目标：动手前先理解"什么动作需要护栏"，学会用一份清单自检。
> 对应 Session 1 L14。
> 预计 15 分钟。

---

## 为什么这一节

Session 1 L14 一句话：**没有 Harness，不要谈 L3 流程 Agent 投产**。

Session 3 是 POC，**不上生产**，但每个场景里都至少要有"如果这个 POC 要上生产，我需要加什么护栏"的思考。这份清单就是那个思考的模板。

---

## 6 项自检清单

### 1. 权限边界

- [ ] Agent 能访问哪些目录？写到 `permissions.allow` 显式列出
- [ ] 不能访问哪些？写到 `permissions.deny`
- [ ] 涉及网络的 Skill / MCP，是否限制了能访问的域名

### 2. 人在回路（HITL）

- [ ] 哪些动作是"只读"的？（读代码、读日志）→ 可以自动
- [ ] 哪些动作是"写但不破坏"的？（加 docstring、写测试）→ 可以自动
- [ ] 哪些动作是"破坏性或外部可见"的？（提交 PR、合并、发消息、改库）→ **必须人批**
- [ ] 你的 Skill / Agent 里有没有"前置确认"机制

### 3. 审计与日志

- [ ] Agent 调了哪些工具、参数是什么、返回了什么——有没有留痕
- [ ] Claude Code 的 `~/.claude/logs/` 是否启用
- [ ] 你自己的 Skill 是否打印"开始 / 结束 / 关键决策"

### 4. 失败与熔断

- [ ] 工具调用失败时，Agent 是重试、跳过、还是停下问人
- [ ] 连续失败 N 次后是否会停下（避免烧钱）
- [ ] Token 成本是否有上限

### 5. 数据安全

- [ ] 是否把密钥、Token 写进了会 prompt 进模型的文件里
- [ ] 涉及真实数据时是否脱敏
- [ ] Agent 输出是否会被发到外部（commit、消息、PR 描述）

### 6. 回滚

- [ ] Agent 改的代码是否能 `git reset` 回去
- [ ] Agent 创建的文件是否能 `git clean` 干净
- [ ] 你是否在动手前 `git commit` 了一个干净状态

---

## 动手任务：给你的练习目录加 Harness 配置

编辑 `<project>/.claude/settings.json`：

```json
{
  "permissions": {
    "allow": [
      "Read",
      "Edit",
      "Write",
      "Bash(pytest:*)",
      "Bash(git status)",
      "Bash(git diff:*)"
    ],
    "deny": [
      "Bash(rm -rf:*)",
      "Bash(git push:*)",
      "Bash(git reset --hard:*)"
    ]
  }
}
```

然后在 `CLAUDE.md` 末尾加一段：

```markdown
## 护栏约定
- 涉及"提交""合并""发消息"动作前，必须先用一句话征得我同意
- 不允许执行 `rm -rf`、`git push --force`、`git reset --hard`
- 连续 3 次工具调用失败就停下问我
```

跑一次场景练习，观察 Claude Code 是否遵循。

---

## 这份清单在场景里怎么用

每个 [02-scenarios](../02-scenarios/) 的场景文末都会有一节"上 Harness"——把这份清单逐条对应到该场景，写出"如果上生产要加什么"。

POC 阶段不必每条都实现，但**必须每条都想过**。

---

## 完成标志

- [ ] 6 项清单看过一遍，理解每一项的含义
- [ ] 练习目录的 `settings.json` 加了 permissions
- [ ] `CLAUDE.md` 加了护栏约定
- [ ] 跑过一次任务，观察到 Claude Code 遵循（或违反后被你纠正）

完成后进 [02-scenarios/README.md](../02-scenarios/README.md)。
