# 00-setup · Hello World（第一个练习）

> 目标：跑通"让 Claude Code 帮我改一段代码并跑测试"的最小闭环。
> 预计 15 分钟。

---

## 任务

在练习目录（见 [env-setup.md](./env-setup.md) §3）下，让 Claude Code 完成：

1. 阅读现有的 `hello.py`
2. 新增一个 `farewell(name)` 函数
3. 给两个函数都加上 type hint 和 docstring
4. 写一个最小 `test_hello.py`
5. 跑通测试

---

## 步骤

### 1. 启动 Claude Code

```bash
cd ~/llm-workshop/practice
claude
```

### 2. 在 `claude>` 提示符下输入

```
读 hello.py，新增 farewell(name) 函数（返回 "goodbye, {name}"），
给两个函数都加 type hint 和 docstring，
然后写一个 test_hello.py 覆盖这两个函数，
最后跑 pytest 确认通过。
```

### 3. 观察行为

Claude Code 会：

- 读文件
- 改 `hello.py`
- 新建 `test_hello.py`
- 执行 `pytest`

**注意**：如果它要在终端跑 `pytest`，会请求权限——根据提示允许。

### 3.1 如果 Claude Code 直接卡住或报错

- 检查 [china-alternatives.md](./china-alternatives.md) 的故障排查
- 检查 `CLAUDE.md` 是否创建
- 检查 `pytest` 是否安装（`pip install pytest`）

### 4. 验证产出

```bash
cat hello.py
cat test_hello.py
pytest -v
```

---

## 这一步验证了什么

- ✅ Claude Code 能读写你的本地文件
- ✅ 能调用本地命令（`pytest`）
- ✅ 你和它的对话能持续多轮（不只是单次问答）
- ✅ 你的网络/认证方案可用

如果以上 4 条都 OK，进 [01-basics/01-prompt-structure.md](../01-basics/01-prompt-structure.md)。

如果有任何一条不通——**先不要继续**，回头解决，否则后面每个场景都会卡在同一个坑上。

---

## 常见坑

- **Claude Code 改完代码不跑测试**：你的 prompt 没明确要求"跑通"，它只改不验证。补一句"并执行测试确认通过"。
- **改了不该改的文件**：它在 `practice` 目录外动了东西——检查 `~/.claude/settings.json` 的 permissions，限制工作目录。
- **pytest 找不到**：`pip install pytest` 或在 venv 里跑。
- **改出来的代码风格不一致**：你的 `CLAUDE.md` 没写约定。补回去。
