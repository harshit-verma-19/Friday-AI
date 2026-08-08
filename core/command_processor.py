"""
Command processor for F.R.I.D.A.Y.
"""

import time

from core.application_context import ApplicationContext
from core.service_keys import ServiceKeys
from core.command_router import CommandRouter


class CommandProcessor:
    """
    Processes user commands.
    """

    def __init__(self, context: ApplicationContext) -> None:
        self.context = context
        self.router = CommandRouter()

    def process(self, command: str) -> bool:

        command = command.strip().lower()

        if not command:
            return True

        logger = self.context.get(ServiceKeys.LOGGER)
        executor = self.context.get(ServiceKeys.ACTION_EXECUTOR)
        desktop = self.context.get(ServiceKeys.DESKTOP)
        planner = self.context.get(ServiceKeys.PLANNER)

        # ---------- System Commands ----------

        if command == "exit":
            logger.info("Shutting down...")
            return False

        if command == "help":
            print("\nAvailable Commands")
            print("------------------")
            print("hello")
            print("open <application>")
            print("windows")
            print("focus <window>")
            print("help")
            print("exit")
            return True

        # ---------- Planner ----------

        result = planner.plan(command)

        if hasattr(result, "actions"):
            plan = result
        else:
            plan = result.plan

        if not plan.is_empty():

            for result in executor.execute(plan):

                action = result.action
                success = result.success

                if action.skill == "open_application":

                    app = action.arguments["application"]

                    if success:
                        print(f"{app} launched.")
                    else:
                        print(f"Unable to launch {app}.")

                elif action.skill == "focus_window":

                    if success:
                        print("Window focused.")
                    else:
                        print("Window not found.")

                elif action.skill == "list_windows":

                    print()

                    for index, window in enumerate(success, start=1):
                        print(f"{index}. {window}")

            return True

        logger.info("No executable action for: %s", command)
        print("I understood your request, but I don't have a skill to perform it yet.")

        return True
