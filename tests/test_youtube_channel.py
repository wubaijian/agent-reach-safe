from unittest.mock import patch

from agent_reach.channels import youtube as yt
from agent_reach.channels.youtube import YouTubeChannel
from agent_reach.probe import ProbeResult


def test_youtube_handles_official_urls_only():
    channel = YouTubeChannel()
    assert channel.can_handle("https://youtu.be/abc")
    assert not channel.can_handle("https://youtube.com.evil.test/watch?v=abc")


def test_youtube_reports_missing_tool_without_installing():
    with patch.object(yt, "probe_command", return_value=ProbeResult("missing")):
        status, message = YouTubeChannel().check()
    assert status == "off"
    assert "安装" in message


def test_youtube_only_reports_existing_subtitles():
    with patch.object(yt, "probe_command", return_value=ProbeResult("ok")), patch(
        "shutil.which", side_effect=lambda name: "/usr/bin/deno" if name == "deno" else None
    ):
        status, message = YouTubeChannel().check()
    assert status == "ok"
    assert "现有字幕" in message
    assert "云转录" in message
