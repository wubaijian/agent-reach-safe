# -*- coding: utf-8 -*-
"""YouTube public metadata and existing subtitles through isolated yt-dlp."""

import shutil

from agent_reach.probe import probe_command

from .base import Channel


class YouTubeChannel(Channel):
    name = "youtube"
    description = "YouTube 公开视频信息和现有字幕"
    backends = ["yt-dlp（强制忽略本机配置）"]
    tier = 0

    def can_handle(self, url: str) -> bool:
        from agent_reach.utils.url import host_matches

        return host_matches(url, "youtube.com", "youtu.be")

    def check(self, config=None):
        self.active_backend = None
        probe = probe_command("yt-dlp", ["--ignore-config", "--version"], timeout=10)
        if probe.status == "missing":
            return "off", "yt-dlp 未安装；安全精简版不会自动安装"
        if not probe.ok:
            return "error", probe.hint or "yt-dlp 无法正常运行"
        self.active_backend = self.backends[0]
        if not (shutil.which("deno") or shutil.which("node")):
            return "warn", "yt-dlp 可执行，但缺少公开视频解析所需的 JavaScript runtime"
        return "ok", "可读取公开视频信息和现有字幕；忽略本机配置且不上传音频"
