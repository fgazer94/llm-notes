# 00-setup · 国内访问备选方案

> 目标：如果你无法稳定访问 Anthropic 官方 API，用本方案在国内跑通 Claude Code。
> **本次手册主推方案：Claude Code 直接配置接入 GLM-5.2（智谱）**，无需中转工具。

---

## 方案 A（主推）：Claude Code + GLM-5.2 直配

智谱 BigModel 提供 Anthropic-compatible endpoint，Claude Code 通过环境变量切换即可。

### A.1 申请 GLM API Key

到 [智谱开放平台](https://open.bigmodel.cn/) 注册并创建 API Key。**注意保管**，不要 commit。

### A.2 配置环境变量

在 `~/.zshrc`（或 `~/.bashrc`）末尾加：

```bash
export ANTHROPIC_BASE_URL="https://open.bigmodel.cn/api/anthropic"
export ANTHROPIC_AUTH_TOKEN="你的智谱APIKey"
```

`source ~/.zshrc` 生效。

### A.3 验证

```bash
claude
```

在 `claude>` 里问：

```
你现在底层用的是什么模型？
```

正常应能回复（具体回复内容取决于 GLM 当时的版本配置；只要不报 401/403/超时即视为通）。

### A.4 注意事项

- GLM 的 Anthropic-compatible endpoint 对部分 Claude Code 高级特性（如 prompt caching、部分 tool use 细节）支持程度随版本变化。遇到不工作时，先在智谱控制台看请求日志，再回退到 Claude Code 官方订阅。
- **不要**把 Key 写进 `CLAUDE.md` 或代码——只放环境变量或 `~/.claude/settings.json` 的 `env` 段。

---

## 方案 B（备选）：CC Switch 多配置切换

如果你同时有 Claude Code 官方订阅和国内 API（GLM/DeepSeek 等），需要一键切换，用 [CC Switch](https://github.com/songunity/ClaudeCode-Switch)。

> 仓库本地副本：`tools/ClaudeCode-Switch/`（已 clone）

### B.1 安装

```bash
cd tools/ClaudeCode-Switch
npm install
npm link  # 或按 README 用 install.sh
ccs -v
```

### B.2 配置多套

```bash
ccs
```

按交互式提示录入：

- `official` — Anthropic 官方订阅 / API Key
- `glm` — GLM-5.2 直配（同方案 A 的 base_url + token）
- 其它你有的 API（DeepSeek、其它中转等）

### B.3 切换

```bash
ccs use glm      # 切到 GLM
ccs use official # 切回官方
ccs current       # 查看当前
```

切换会自动改写 `~/.claude/settings.json`，并备份上一份。

### B.4 何时用 B 而非 A

- 你同时有官方订阅 + 国内 API，需要按网络情况切换 → 用 B
- 只有国内 API → 用 A 即可，不用装 CC Switch

---

## 方案 C（备选）：Cursor 国内版

Cursor 有国内版本，模型可能替换为国内模型（GLM / DeepSeek / Qwen 等）。如果你公司只允许用国内版 Cursor：

- 在 Cursor 中国版官网下载客户端
- 模型设置里选可用的国内模型
- Rules、Composer、Agent 模式的用法与国际版基本一致
- **差异**：MCP 接入、部分高级功能可能滞后；手册里涉及 Cursor 的部分以"国际版"为准，中国版如遇差异请记录坑点

---

## 方案 D（仅作了解）：Cursor + DeepSeek/GLM 直配

如果你不用 Claude Code 只用 Cursor，且要用国内模型：

- Cursor 支持自定义模型（OpenAI 兼容协议）
- 在 Cursor 设置 → Models → 自定义模型里填 DeepSeek 或 GLM 的 OpenAI-compatible endpoint
- 本次手册不作主推，遇到问题自行排查

---

## 故障排查

| 现象 | 可能原因 | 处理 |
|------|----------|------|
| `claude` 启动后请求 401 | Token 错或过期 | 重新申请 / 检查环境变量 |
| 403 Forbidden | Base URL 写错或 Key 无权限 | 确认 `ANTHROPIC_BASE_URL` 末尾无多余 `/`，确认 Key 已开通对应模型 |
| 长时间卡住无响应 | 网络不通 | `curl $ANTHROPIC_BASE_URL` 看是否能连 |
| 偶发能连偶发不能 | DNS 污染 | 换 DNS（114.114.114.114 / 1.1.1.1）或加 hosts |
| CC Switch 切换后不生效 | Claude Code 缓存 | 退出 Claude Code 重新启动 |

---

## 完成标志

- [ ] 选定一种方案并在你的机器上跑通
- [ ] `claude` 能正常对话、能读你的代码
- [ ] Cursor 可用（国际版或中国版均可）
- [ ] 你的 API Key 已妥善保管，不在任何 git 仓库里

完成后进 [hello-world.md](./hello-world.md)。
