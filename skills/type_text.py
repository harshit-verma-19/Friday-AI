"""
Type Text Skill
"""

from skills.base_skill import BaseSkill


class TypeTextSkill(BaseSkill):

    def __init__(self, registry):
        super().__init__(registry)

    @property
    def name(self) -> str:
        return "type_text"

    def execute(self, text: str) -> bool:

        desktop = self.registry.get("desktop")

        desktop.keyboard.type_text(text)

        return True
