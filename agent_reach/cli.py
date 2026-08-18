# -*- coding: utf-8 -*-
"""Minimal, read-only CLI for Agent Reach Safe."""

import argparse
import json

from rich.console import Console

from agent_reach import __version__
from agent_reach.doctor import check_all, format_report


def _cmd_doctor(*, json_output: bool = False) -> None:
    results = check_all()
    if json_output:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        Console().print(format_report(results))


def _cmd_install() -> None:
    """Check the local environment without installing or changing anything."""
    print("安全精简版不会自动安装系统软件、浏览器扩展或第三方 MCP。")
    print("下面仅执行只读环境检查：")
    _cmd_doctor()


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="agent-reach-safe",
        description="公开、只读互联网渠道的安全精简版",
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("install", help="只读检查依赖，不执行安装")
    doctor = sub.add_parser("doctor", help="检查公开只读渠道")
    doctor.add_argument("--json", action="store_true", help="输出 JSON")
    sub.add_parser("version", help="显示版本")

    args = parser.parse_args()
    if args.command == "version":
        print(f"Agent Reach Safe v{__version__}")
    elif args.command == "doctor":
        _cmd_doctor(json_output=args.json)
    elif args.command == "install":
        _cmd_install()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
