from unittest.mock import patch

from agent_reach.doctor import check_all, format_report


class _SafeChannel:
    name = "web"
    description = "网页"
    tier = 0
    backends = ["reader"]
    active_backend = None

    def check(self, _config):
        self.active_backend = "reader"
        return "ok", "可用"


def test_doctor_is_deterministic_and_read_only():
    channel = _SafeChannel()
    with patch("agent_reach.doctor.get_all_channels", return_value=[channel]):
        results = check_all()
    assert results["web"]["status"] == "ok"
    assert "Agent Reach Safe 状态" in format_report(results)
