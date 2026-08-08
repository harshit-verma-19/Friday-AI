"""
Focus Window Skill
"""

from skills.base_skill import BaseSkill


class FocusWindowSkill(BaseSkill):

    def __init__(self, registry):
        super().__init__(registry)

    @property
    def name(self) -> str:
        return "focus_window"

    def execute(self, title: str) -> bool:

        desktop = self.registry.get("desktop")

        return desktop.windows.focus(title)
