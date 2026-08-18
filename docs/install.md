# 安全安装

从已经审核的本地源码目录创建隔离环境：

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -c constraints.txt -e .
agent-reach-safe doctor
```

不要以管理员权限安装，也不要把来源不明的远程分支或 `latest` 包直接交给 Agent 执行。

本项目不会自动安装系统软件。缺少 `gh`、`yt-dlp` 或 JavaScript runtime 时，`doctor` 只报告状态，由用户自行确认来源后安装。
