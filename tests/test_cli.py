import json
from unittest.mock import patch

from agent_reach.cli import main


def test_version(capsys):
    with patch("sys.argv", ["agent-reach-safe", "version"]):
        main()
    assert "Agent Reach Safe v1.5.0" in capsys.readouterr().out


def test_doctor_json(capsys):
    with patch("agent_reach.cli.check_all", return_value={"web": {"status": "ok"}}):
        with patch("sys.argv", ["agent-reach-safe", "doctor", "--json"]):
            main()
    assert json.loads(capsys.readouterr().out)["web"]["status"] == "ok"


def test_install_is_read_only(capsys):
    with patch("agent_reach.cli._cmd_doctor") as doctor:
        with patch("sys.argv", ["agent-reach-safe", "install"]):
            main()
    doctor.assert_called_once()
    assert "不会自动安装" in capsys.readouterr().out
