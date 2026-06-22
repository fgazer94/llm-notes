# 00-setup · 环境搭建

> 目标：让 Claude Code 和 Cursor 在你的机器上跑起来，并能对一段代码提问。

---

## 1. Claude Code 安装

### 1.1 前置

- Node.js ≥ 18（`node -v` 检查；推荐用 nvm 管理）
- macOS / Linux / WSL2 均可；原生 Windows 也支持但路径建议无中文

### 1.2 安装

```bash
npm install -g @anthropic-ai/claude-code
claude --version
```

### 1.3 首次登录

在任意目录下：

```bash
claude
```

首次启动会让你登录 Anthropic 账号（浏览器跳转）。登录成功后回到终端，能看到提示符变成 `claude>`。

**验证**：在 `claude>` 里输入：

```
说一句话确认你能工作，并告诉我当前时间
```

如果回复正常，环境 OK。

### 1.4 国内访问不了？

直接跳到 [china-alternatives.md](./china-alternatives.md)。本节假设你能直连或已用上备选方案。

---

## 2. Cursor 安装

### 2.1 下载

官网下载（国内用户用国内镜像或 Cursor 中国版，见 [china-alternatives.md](./china-alternatives.md)）。

### 2.2 首次配置

- 登录 Cursor 账号
- `Cmd/Ctrl + ,` 打开设置 → **Models**：确认默认模型可用
- **Rules for AI**（旧称 `.cursorrules`）：写一段你的角色设定，所有 Composer/Chat 会默认带这段。示例：

  ```
  你是一名资深后端工程师，使用 Python + FastAPI。
  回答时优先给出最小可运行代码片段，再解释 why。
  涉及破坏性操作（删除、迁移、reset）前必须先警告。
  ```

### 2.3 验证

打开任意项目，`Cmd/Ctrl + I` 唤起 Composer，输入：

```
在这个项目里找一个最简单的函数，给我加一段 docstring
```

能跑通即可。

---

## 3. 第一个项目（如果你没有现成代码练习）

建一个练习目录：

```bash
mkdir -p ~/llm-workshop/practice && cd ~/llm-workshop/practice
cat > hello.py <<'EOF'
def greet(name):
    return f"hello, {name}"

if __name__ == "__main__":
    print(greet("world"))
EOF
```

在这个目录下：

```bash
claude
```

然后让 Claude Code 解释 `hello.py` 干了什么、加一个 `farewell` 函数、写一个最小测试。这一步验证 Claude Code 真的能读你的代码、改你的代码。

---

## 4. 关键配置文件位置（备忘）

| 平台 | 配置文件 | 作用 |
|------|----------|------|
| Claude Code | `~/.claude/settings.json` | 全局配置（permissions / env / hooks） |
| Claude Code | `<project>/.claude/settings.json` | 项目级配置（覆盖全局） |
| Claude Code | `<project>/CLAUDE.md` | 项目记忆，每次会话自动加载 |
| Cursor | `~/.cursorrules` 或项目内 `.cursorrules` | 全局 Rules |
| Cursor | `<project>/.cursor/rules/*.mdc` | 项目级 Rules（分模块） |

**第一天必做**：在你练习的项目根下创建 `CLAUDE.md`，写两三行：

```markdown
# 项目说明

这是一个练习用项目。
- 语言：Python 3.11
- 测试：pytest
- 约定：函数用 snake_case，加 type hint
```

后面所有 basics 和 scenarios 都依赖这个文件存在。

---

## 5. 完成标志

- [ ] `claude --version` 能出版本号
- [ ] Cursor 能打开并 Composer 能用
- [ ] `claude` 能在你的练习目录里读代码、改代码
- [ ] `CLAUDE.md` 已创建
- [ ] 已经确认你的网络方案（直连 / 国内备选）

完成后进 [hello-world.md](./hello-world.md)。
