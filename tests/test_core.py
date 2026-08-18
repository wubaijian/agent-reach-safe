from unittest.mock import patch

from agent_reach.core import AgentReach


def test_core_delegates_to_read_only_doctor():
    with patch("agent_reach.doctor.check_all", return_value={"rss": {"status": "ok"}}):
        assert AgentReach().doctor()["rss"]["status"] == "ok"
