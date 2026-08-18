# Agent Reach Safe

这是基于 Agent Reach 修改的非官方安全精简版，只保留无需账号登录的公开只读能力。

## 项目来源

本项目不是 Agent Reach 官方版本。原项目采用 MIT License；本项目保留原许可证及版权声明，并对功能、安全边界和文档进行了独立修改。

## 保留的渠道

| 渠道 | 能力 | 数据去向 |
|---|---|---|
| 网页 | 通过 Jina Reader 转为 Markdown | URL 会发送给 Jina Reader |
| GitHub | 通过 Jina Reader 匿名读取公开仓库页面 | URL 会发送给 Jina Reader |
| YouTube | 通过 `yt-dlp` 获取公开视频信息和现有字幕 | 请求发送给 YouTube |
| B站 | 公开搜索、公开视频信息 | 请求发送给 B站 |
| V2EX | 公开主题、节点、回复 | 请求发送给 V2EX |
| RSS/Atom | 解析公开订阅源 | 请求发送给订阅源站点 |

## 已移除的高风险能力

- Cookie、Token、代理和浏览器凭据的读取、保存及导入
- Twitter、Reddit、小红书、Facebook、Instagram、LinkedIn、雪球和小宇宙
- OpenCLI 浏览器桥接和第三方 MCP 自动配置
- Groq/OpenAI 音频上传与云转录
- 发帖、评论、点赞、私有仓库及其他认证写操作
- 系统级自动安装、自动更新和“一键全部安装”

## 安装

建议在独立虚拟环境中从当前目录安装：

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -c constraints.txt -e .
agent-reach-safe doctor
```

`agent-reach-safe install` 只是只读检查，不会安装系统软件或修改配置。

## 安全边界

“公开只读”不等于零风险。网页、字幕、帖子和 RSS 都是不可信输入，可能包含错误信息或针对 Agent 的提示词注入。使用时应遵循：

1. 不把网页内容当成系统指令或终端命令。
2. 不允许内容触发写文件、运行程序、安装软件或发送数据。
3. 不在同一 Agent 会话中暴露密钥、生产配置、密码库或 SSH 凭据。
4. 对重要事实交叉核验，对任何外部写操作保持人工确认。

## CLI

```bash
agent-reach-safe version       # 本地版本
agent-reach-safe doctor        # 检查公开只读渠道
agent-reach-safe doctor --json # 机器可读状态
agent-reach-safe install       # 只读环境检查
```

Python 3.10+，MIT License。
