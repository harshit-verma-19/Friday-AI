"""
Converts AI actions into an ActionPlan.
"""

from models.action import Action
from models.action_plan import ActionPlan


class ActionConverter:

    @staticmethod
    def convert(actions: list[dict]) -> ActionPlan:

        plan = ActionPlan()

        for item in actions:

            plan.add(
                Action(
                    skill=item["skill"],
                    arguments=item.get(
                        "arguments",
                        {},
                    ),
                )
            )

        return plan
