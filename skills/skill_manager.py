"""
Skill Manager for F.R.I.D.A.Y.
"""

from typing import Any

from skills.base_skill import BaseSkill


class SkillManager:

    def __init__(self) -> None:
        self._skills: dict[str, BaseSkill] = {}

    def register(self, skill: BaseSkill) -> None:
        self._skills[skill.name] = skill

    def get(self, name: str) -> BaseSkill:
        return self._skills[name]

    def execute(self, name: str, *args: Any, **kwargs: Any) -> Any:

        skill = self.get(name)

        return skill.execute(*args, **kwargs)

    def list_skills(self) -> list[str]:
        return sorted(self._skills.keys())
