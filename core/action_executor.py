"""
Executes ActionPlans.
"""

from dataclasses import dataclass

from ai.action_validator import ActionValidator
from models.action import Action
from models.action_plan import ActionPlan


@dataclass(slots=True)
class ActionResult:
    action: Action
    success: object


class ActionExecutor:

    def __init__(self, skills):
        self._skills = skills

    def execute(
        self,
        plan: ActionPlan,
    ) -> list[ActionResult]:

        plan = ActionValidator.validate(
            plan,
            self._skills,
        )

        results = []

        for action in plan.actions:

            result = self._skills.execute(
                action.skill,
                **action.arguments,
            )

            results.append(
                ActionResult(
                    action=action,
                    success=result,
                )
            )

        return results
