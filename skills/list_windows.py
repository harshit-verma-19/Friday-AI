"""
List Windows Skill
"""

from skills.base_skill import BaseSkill


class ListWindowsSkill(BaseSkill):

    def __init__(self, registry):
        super().__init__(registry)

    @property
    def name(self) -> str:
        return "list_windows"

    def execute(self):

        desktop = self.registry.get("desktop")

        return desktop.windows.list()
