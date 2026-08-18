# -*- coding: utf-8 -*-
"""Read-only health interface for the safety-focused edition."""

from typing import Dict


class AgentReach:
    """Expose health information for public, read-only channels only."""

    def doctor(self) -> Dict[str, dict]:
        from agent_reach.doctor import check_all

        return check_all()

    def doctor_report(self) -> str:
        from agent_reach.doctor import check_all, format_report

        return format_report(check_all())
