from agent_reach.channels import get_all_channels


EXPECTED = {"web", "github", "youtube", "bilibili", "v2ex", "rss"}
FORBIDDEN_MARKERS = {
    "cookie", "token", "opencli", "twitter", "reddit", "xiaohongshu",
    "facebook", "instagram", "linkedin", "xueqiu", "xiaoyuzhou", "exa",
}


def test_registry_contains_only_public_read_only_channels():
    channels = get_all_channels()
    assert {channel.name for channel in channels} == EXPECTED
    assert all(channel.tier == 0 for channel in channels)


def test_registered_backends_do_not_reference_removed_capabilities():
    text = " ".join(
        backend.lower()
        for channel in get_all_channels()
        for backend in channel.backends
    )
    assert not any(marker in text for marker in FORBIDDEN_MARKERS)


def test_channel_contract():
    for channel in get_all_channels():
        assert channel.name
        assert channel.description
        assert channel.backends
        assert isinstance(channel.can_handle("https://example.com"), bool)
