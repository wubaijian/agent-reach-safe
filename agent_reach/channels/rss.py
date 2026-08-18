# -*- coding: utf-8 -*-
"""RSS — check if feedparser is available."""

from .base import Channel


class RSSChannel(Channel):
    name = "rss"
    description = "RSS/Atom 订阅源"
    backends = ["feedparser"]
    tier = 0

    def can_handle(self, url: str) -> bool:
        return any(x in url.lower() for x in ["/feed", "/rss", ".xml", "atom"])

    def check(self, config=None):
        try:
            import feedparser  # noqa: F401
        except ImportError:
            self.active_backend = None
            return "off", "feedparser 未安装；安全精简版不会自动安装"
        except Exception as e:
            self.active_backend = None
            return "error", f"feedparser 导入失败：{e}；请审核来源后由用户手动处理"
        self.active_backend = self.backends[0]
        return "ok", "可读取 RSS/Atom 源"
