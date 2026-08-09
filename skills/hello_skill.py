"""
Hello Skill.
"""

from skills.base_skill import BaseSkill


class HelloSkill(BaseSkill):

    @property
    def name(self) -> str:
        return "hello"

    def execute(self):
        logger = self.registry.get("logger")

        logger.info("Hello skill executed.")

        return True
