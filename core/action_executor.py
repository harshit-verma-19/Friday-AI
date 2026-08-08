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
    success: bool
    error: str | None = None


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

            try:

                result = self._skills.execute(
                    action.skill,
                    **action.arguments,
                )

                results.append(
                    ActionResult(
                        action=action,
                        success=bool(result),
                    )
                )

            except Exception as exc:

                print(f"[EXECUTOR] Action failed: " f"{action.skill}: {exc}")

                results.append(
                    ActionResult(
                        action=action,
                        success=False,
                        error=str(exc),
                    )
                )

        return results
