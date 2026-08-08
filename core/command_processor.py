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
    Processes user commands and returns a response
    that can be consumed by the GUI.
    """

    def __init__(
        self,
        context: ApplicationContext,
    ) -> None:

        self.context = context
        self.router = CommandRouter()

    def process(self, command: str) -> dict:
        """
        Process a command and return a structured response.

        Returns:
            {
                "running": bool,
                "message": str
            }
        """

        command = command.strip().lower()

        if not command:
            return {
                "running": True,
                "message": "",
            }

        logger = self.context.get(ServiceKeys.LOGGER)

        executor = self.context.get(ServiceKeys.ACTION_EXECUTOR)

        planner = self.context.get(ServiceKeys.PLANNER)

        # ---------- System Commands ----------

        if command == "exit":

            logger.info("Shutting down...")

            return {
                "running": False,
                "message": "Shutting down.",
            }

        if command == "help":

            message = (
                "Available commands are: "
                "hello, open application, windows, "
                "focus window, type text, help, and exit."
            )

            print()
            print("Available Commands")
            print("------------------")
            print("hello")
            print("open <application>")
            print("windows")
            print("focus <window>")
            print("type <text>")
            print("help")
            print("exit")

            return {
                "running": True,
                "message": message,
            }

        # ---------- Planner ----------

        result = planner.plan(command)

        if hasattr(result, "actions"):

            plan = result

        else:

            plan = result.plan

        if plan.is_empty():

            message = (
                "I understood your request, "
                "but I don't have a skill to "
                "perform it yet."
            )

            logger.info(
                "No executable action for: %s",
                command,
            )

            print(message)

            return {
                "running": True,
                "message": message,
            }

        # ---------- Execution ----------

        results = executor.execute(plan)

        summary = ExecutionSummary(results)

        messages: list[str] = []

        for result in results:

            action = result.action
            success = result.success

            if action.skill == "hello":

                if success:
                    message = "Hello!"

                else:
                    message = "Unable to execute hello."

            elif action.skill == "open_application":

                app = action.arguments["application"]

                if success:
                    message = f"{app} launched."

                else:
                    message = f"Unable to launch {app}."

            elif action.skill == "focus_window":

                title = action.arguments["title"]

                if success:
                    message = f"{title} focused."

                else:
                    message = f"Unable to focus {title}."

            elif action.skill == "type_text":

                if success:
                    message = "Text typed successfully."

                else:
                    message = "Unable to type the requested text."

            elif action.skill == "list_windows":

                if success:

                    windows = success

                    if windows:

                        message = "Open windows: " + ", ".join(windows)

                    else:

                        message = "There are no open windows."

                else:

                    message = "Unable to list windows."

            else:

                if success:
                    message = f"{action.skill} " "executed successfully."

                else:
                    message = f"{action.skill} failed."

            messages.append(message)

            print(message)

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

        return {
            "running": True,
            "message": " ".join(messages),
        }
