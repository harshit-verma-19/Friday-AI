"""
Planner.

Converts user input into an ActionPlan.
"""

from models.action import Action
from models.action_plan import ActionPlan


class Planner:

    def __init__(self, llm=None):

        self._llm = llm

    def plan(self, command: str) -> ActionPlan:

        command = command.strip().lower()

        plan = ActionPlan()

        if not command:
            return plan

        if command in {
            "hello",
            "hello friday",
            "hi friday",
            "hey friday",
            "hi",
            "hey",
        }:

            plan.add(
                Action(
                    skill="hello",
                )
            )

            return plan

        if command.startswith("open "):

            application = command[5:].strip()

            plan.add(
                Action(
                    skill="open_application",
                    arguments={
                        "application": application,
                    },
                )
            )

            return plan

        if command.startswith("focus "):

            title = command[6:].strip()

            plan.add(
                Action(
                    skill="focus_window",
                    arguments={
                        "title": title,
                    },
                )
            )

            return plan

        if command == "windows":

            plan.add(
                Action(
                    skill="list_windows",
                )
            )

            return plan

        if not plan.is_empty():
            return plan

        if self._llm is not None:

            response = self._llm.generate(command)

            print()

            print("FRIDAY:")

            print(response.message)

            if response.plan is not None and not response.plan.is_empty():
                print("[AI] Executing generated actions...")
                print(f"[AI] Generated " f"{len(response.plan.actions)} action(s).")

                return response.plan

            print()

        return plan
