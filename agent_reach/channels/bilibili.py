# -*- coding: utf-8 -*-
"""Bilibili public search API without account state."""

import json
import urllib.request

from .base import Channel

_UA = "Mozilla/5.0 (compatible; Agent-Reach-Safe/1.0)"
_SEARCH_API = "https://api.bilibili.com/x/web-interface/search/all/v2?keyword=test&page=1"
_MAX_RESPONSE_BYTES = 1024 * 1024


def _search_api_ok() -> bool:
    request = urllib.request.Request(_SEARCH_API, headers={"User-Agent": _UA})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = response.read(_MAX_RESPONSE_BYTES + 1)
        return len(payload) <= _MAX_RESPONSE_BYTES and json.loads(payload).get("code") == 0
    except Exception:
        return False


class BilibiliChannel(Channel):
    name = "bilibili"
    description = "B站公开搜索"
    backends = ["B站公开搜索 API"]
    tier = 0

    def can_handle(self, url: str) -> bool:
        from agent_reach.utils.url import host_matches

        return host_matches(url, "bilibili.com", "b23.tv")

    def check(self, config=None):
        self.active_backend = None
        if _search_api_ok():
            self.active_backend = self.backends[0]
            return "ok", "公开搜索 API 可达；不使用账号、Cookie 或本地 CLI"
        return "warn", "公开搜索 API 当前不可达"
