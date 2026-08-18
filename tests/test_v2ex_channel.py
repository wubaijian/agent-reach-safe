from unittest.mock import patch

from agent_reach.channels.v2ex import V2EXChannel


def test_v2ex_handles_official_urls_only():
    channel = V2EXChannel()
    assert channel.can_handle("https://www.v2ex.com/t/1")
    assert not channel.can_handle("https://v2ex.com.evil.test/t/1")


def test_hot_topics_returns_public_topic_fields_only():
    payload = [{
        "id": 1,
        "title": "Topic",
        "url": "https://www.v2ex.com/t/1",
        "replies": 2,
        "content": "Body",
        "created": 1,
        "node": {"name": "python", "title": "Python"},
    }]
    with patch("agent_reach.channels.v2ex._get_json", return_value=payload):
        result = V2EXChannel().get_hot_topics(limit=1)
    assert result[0]["title"] == "Topic"
    assert "bio" not in result[0]
    assert "location" not in result[0]
