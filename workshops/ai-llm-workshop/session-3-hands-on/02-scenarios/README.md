# 02-scenarios · 实战场景选择

> 目标：三个场景任选一个，做到**最小可工作版本** + 至少一项**进阶改造**。
> **不要三个都浅尝**——选一个深入。

---

## 三个场景速览

| 场景 | 痛点 | MVP 难度 | 进阶方向 | 适合谁 |
|------|------|----------|----------|--------|
| [1. 代码 review 助手](./scenario-1-code-review.md) | PR review 来回耗时间、跨文件问题漏看 | ⭐⭐ | 加 CLAUDE.md 上下文 / MCP 接 git history / Harness 拦截未测合并 | 写代码、带团队的人 |
| [2. 日志分析与根因归纳](./scenario-2-log-analysis.md) | 几百行日志里捞异常、跨服务关联 | ⭐⭐ | MCP 接日志系统 / RAG 检索历史事故 / Harness 拦截误判动作 | 运维、SRE、后端 |
| [3. 运维工单处理 Agent](./scenario-3-ops-ticket.md) | 工单进来要分类、查、起草回复 | ⭐⭐⭐ | MCP 接工单系统 / Agent 多步调查 / Harness 把自动回复变人审 | IT 支持、运维、流程负责人 |

---

## 怎么选

### 选场景 1（代码 review）如果：

- 你最近在做代码 review 或被人 review
- 你的项目有 `git log` 可用、PR 习惯
- 你想让团队"统一 review 视角"

### 选场景 2（日志分析）如果：

- 你日常要看服务日志、排查事故
- 你的服务有结构化日志（JSON）或半结构化
- 你想把"老员工凭直觉找根因"的部分变成可复用工具

### 选场景 3（运维工单）如果：

- 你的团队有工单系统（Jira / 自建 / OA）
- 工单分类、初始回复占用大量时间
- 你想试一个真正的 Agent（多步 + 工具链），而不只是单次 Prompt

---

## 所有场景的共同结构

每个场景文档都按这个结构写：

```
1. 业务痛点
2. MVP（最小可工作版本）
   - 输入输出
   - 实现步骤
   - 验收标准
3. 进阶改造（3 选 1）
   - 加 RAG
   - 加 MCP
   - 加 Harness
4. 上生产要加什么（清单）
5. Session 4 展示建议
6. 常见坑
```

**底线**：只完成 §2 MVP 就能来 Session 4 展示。
**进阶**：完成 §3 至少一项，展示更有料。

---

## 共同前置

- 已完成 [00-setup](../00-setup/) 全部
- 已完成 [01-basics](../01-basics/) 全部（5 节都要做，因为场景里都会用到）
- 你的练习目录有 `CLAUDE.md` 和 `settings.json` 护栏配置

---

## 时间预算

- MVP：2–3 小时
- 进阶改造：1–2 小时
- 整理展示物：1 小时

合计半天到一天。

---

## 选好后

进对应场景文档：

- [scenario-1-code-review.md](./scenario-1-code-review.md)
- [scenario-2-log-analysis.md](./scenario-2-log-analysis.md)
- [scenario-3-ops-ticket.md](./scenario-3-ops-ticket.md)
