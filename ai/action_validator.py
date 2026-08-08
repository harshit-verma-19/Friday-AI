"""
Validates AI-generated actions.
"""

from models.action_plan import ActionPlan


class ActionValidator:

    @staticmethod
    def validate(
        plan: ActionPlan,
        skill_manager,
    ) -> ActionPlan:

        valid = ActionPlan()

        available = set(skill_manager.list_skills())

        for action in plan.actions:

            if action.skill in available:
                valid.add(action)

        return valid
