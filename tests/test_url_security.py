import pytest

from agent_reach.channels.bilibili import BilibiliChannel
from agent_reach.channels.github import GitHubChannel
from agent_reach.channels.v2ex import V2EXChannel
from agent_reach.channels.youtube import YouTubeChannel
from agent_reach.utils.url import host_matches


@pytest.mark.parametrize(
    ("channel", "valid_url"),
    [
        (GitHubChannel(), "https://api.github.com/repositories/1"),
        (YouTubeChannel(), "https://m.youtube.com/watch?v=abc"),
        (BilibiliChannel(), "https://www.bilibili.com/video/BV1"),
        (V2EXChannel(), "https://www.v2ex.com/t/1"),
    ],
)
def test_public_channels_accept_official_hosts(channel, valid_url):
    assert channel.can_handle(valid_url)


@pytest.mark.parametrize("host", ["github.com", "youtube.com", "bilibili.com", "v2ex.com"])
def test_public_channels_reject_lookalikes_and_userinfo(host):
    assert not host_matches(f"https://{host}.evil.test/path", host)
    assert not host_matches(f"https://user:pass@{host}/path", host)
