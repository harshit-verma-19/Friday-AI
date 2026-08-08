"""
Validates AI-generated actions.
"""

import inspect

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

            # Skill must exist.
            if action.skill not in available:
                print(f"[VALIDATOR] Unknown skill: " f"{action.skill}")
                continue

            skill = skill_manager.get(action.skill)

            signature = inspect.signature(skill.execute)

            parameters = signature.parameters

            # Reject unexpected arguments.
            unexpected = set(action.arguments) - set(parameters)

            if unexpected:
                print(
                    f"[VALIDATOR] Unexpected "
                    f"arguments for "
                    f"{action.skill}: "
                    f"{unexpected}"
                )
                continue

            # Check required arguments.
            missing = []

            for name, parameter in parameters.items():

                if (
                    parameter.default is inspect.Parameter.empty
                    and name not in action.arguments
                ):
                    missing.append(name)

            if missing:
                print(
                    f"[VALIDATOR] Missing "
                    f"arguments for "
                    f"{action.skill}: "
                    f"{missing}"
                )
                continue

            valid.add(action)

        return valid
