"""
Open Application Skill
"""

from skills.base_skill import BaseSkill


class OpenApplicationSkill(BaseSkill):
    """
    Skill to launch a desktop application.
    """

    def __init__(self, registry) -> None:
        super().__init__(registry)

    @property
    def name(self) -> str:
        return "open_application"

    def execute(self, application: str) -> bool:
        """
        Launch an application by name.
        """

        desktop = self.registry.get("desktop")

        return desktop.applications.open(application)
