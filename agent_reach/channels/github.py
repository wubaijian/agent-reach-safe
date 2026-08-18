# -*- coding: utf-8 -*-
"""Anonymous reading of public GitHub pages through Jina Reader."""

from .base import Channel


class GitHubChannel(Channel):
    name = "github"
    description = "GitHub 公开仓库页面"
    backends = ["Jina Reader（匿名只读）"]
    tier = 0

    def can_handle(self, url: str) -> bool:
        from agent_reach.utils.url import host_matches

        return host_matches(url, "github.com")

    def check(self, config=None):
        self.active_backend = self.backends[0]
        return "ok", "匿名读取公开 GitHub 页面；不读取本机 gh 登录态"
