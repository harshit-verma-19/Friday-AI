"""
Command processor for F.R.I.D.A.Y.
"""

from core.application_context import ApplicationContext
from core.service_keys import ServiceKeys
from core.command_router import CommandRouter
from core.execution_reporter import ExecutionReporter
from models.execution_summary import ExecutionSummary


class CommandProcessor:
    """
    Processes user commands.
    """

    def __init__(
        self,
        context: ApplicationContext,
    ) -> None:

        self.context = context
        self.router = CommandRouter()

    def process(self, command: str) -> bool:

        command = command.strip().lower()

        if not command:
            return True

        logger = self.context.get(ServiceKeys.LOGGER)

        executor = self.context.get(ServiceKeys.ACTION_EXECUTOR)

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
            print("type <text>")
            print("help")
            print("exit")

            return True

        # ---------- Planner ----------

        result = planner.plan(command)

        if hasattr(result, "actions"):

            plan = result

        else:

            plan = result.plan

        if plan.is_empty():

            logger.info(
                "No executable action for: %s",
                command,
            )

            print(
                "I understood your request, "
                "but I don't have a skill to "
                "perform it yet."
            )

            return True

        # ---------- Execution ----------

        results = executor.execute(plan)

        summary = ExecutionSummary(results)

        for result in results:

            action = result.action
            success = result.success

            if action.skill == "hello":

                if success:
                    print("Hello!")

                else:
                    print("Unable to execute hello.")

            elif action.skill == "open_application":

                app = action.arguments["application"]

                if success:
                    print(f"{app} launched.")

                else:
                    print(f"Unable to launch " f"{app}.")

            elif action.skill == "focus_window":

                title = action.arguments["title"]

                if success:
                    print(f"{title} focused.")

                else:
                    print(f"Unable to focus " f"{title}.")

            elif action.skill == "type_text":

                if success:
                    print("Text typed successfully.")

                else:
                    print("Unable to type the " "requested text.")

            elif action.skill == "list_windows":

                if success:

                    print()

                    for index, window in enumerate(
                        success,
                        start=1,
                    ):
                        print(f"{index}. {window}")

                else:

                    print("Unable to list windows.")

            else:

                if success:

                    print(f"{action.skill} " "executed successfully.")

                else:

                    print(f"{action.skill} " "failed.")

            if not success and result.error:

                logger.error(
                    "Action '%s' failed: %s",
                    action.skill,
                    result.error,
                )

        # ---------- Execution Summary ----------

        report = ExecutionReporter.report(summary)

        print()
        print(f"FRIDAY: {report}")

        logger.info(
            "Execution summary: " "%d total, %d succeeded, %d failed.",
            summary.total,
            summary.succeeded,
            summary.failed,
        )

        return True
