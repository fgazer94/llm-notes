# 01-basics · 04 起一个本地 MCP Server

> 目标：让 Claude Code 通过 MCP 协议连上一个本地工具，理解"标准插头"的含义。
> 对应 Session 1 L15。
> 预计 30 分钟。

---

## MCP 一句话

**Model Context Protocol** = Agent 与工具之间的 USB-C。你起一个 MCP Server 暴露能力，任何支持 MCP 的客户端（Claude Code、Cursor 等）都能接。

---

## 最简 MCP Server（filesystem）

官方提供的 `@modelcontextprotocol/server-filesystem` 让 Agent 能读写指定目录。

### 1. 配置 Claude Code 连接 MCP

编辑 `~/.claude/settings.json`（没有就创建）：

```json
{
  "mcpServers": {
    "practice-fs": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/Users/你的用户名/llm-workshop/practice"
      ]
    }
  }
}
```

**注意**：

- 路径换成你自己的绝对路径
- 只暴露练习目录，不要暴露整个 home 或系统目录
- 重启 Claude Code 让配置生效

### 2. 验证连接

```bash
claude
```

在 `claude>` 里输入：

```
列出你当前可用的 MCP 工具
```

应能看到 `practice-fs` 下暴露的 `read_file`、`write_file`、`list_directory` 等工具。

### 3. 跑一次任务

```
用 practice-fs 列出 ~/llm-workshop/practice 下的所有文件
然后读 hello.py
然后告诉我有没有 farewell 函数
```

观察：Claude Code 调用 MCP 工具，而不是直接用本地 `Read` —— **这就是"通过标准插头访问"和"直接给 Agent 文件系统权限"的区别**。

---

## 自己写一个 MCP Server（进阶，可选）

如果时间够，写一个最小的自定义 MCP Server，暴露一个工具：`get_current_time` 返回当前时间。

推荐用 Python SDK：

```bash
pip install mcp
```

`my_mcp_server.py`：

```python
from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("my-time-server")

@mcp.tool()
def get_current_time() -> str:
    """返回当前时间"""
    return datetime.now().isoformat()

if __name__ == "__main__":
    mcp.run()
```

在 `~/.claude/settings.json` 里加：

```json
{
  "mcpServers": {
    "my-time": {
      "command": "python",
      "args": ["/绝对路径/my_mcp_server.py"]
    }
  }
}
```

重启 Claude Code 验证。

---

## 为什么这一节重要

Session 1 L15 讲 MCP 是"标准插头"——这一节让你**亲手起一个插头、亲手插上去**。之后场景练习里接 CRM、OA、日志系统，本质都是这个模式的放大。

---

## 常见坑

- **路径写错**：`args` 里的路径必须是绝对路径，相对路径会失败
- **npx 没装**：`npm install -g npx` 或换 `node` 直接跑
- **配置改了不生效**：Claude Code 启动时读 settings.json，改完要重启
- **MCP Server 崩了**：在 `claude>` 里用 `/mcp` 看状态，会标出哪个 server 是 disconnected

---

## 完成标志

- [ ] filesystem MCP Server 已配置
- [ ] Claude Code 能列出它的工具
- [ ] 至少调用成功过一次 MCP 工具
- [ ] （可选）自己写了一个 MCP Server

完成后进 [05-harness-checklist.md](./05-harness-checklist.md)。
