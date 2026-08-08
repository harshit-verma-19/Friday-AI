"""
Formats execution results for F.R.I.D.A.Y.
"""

from models.execution_summary import ExecutionSummary


class ExecutionReporter:
    """
    Converts an ExecutionSummary into a user-facing message.
    """

    @staticmethod
    def report(
        summary: ExecutionSummary,
    ) -> str:

        if summary.total == 0:
            return "No actions were executed."

        if summary.failed == 0:
            return (
                f"{summary.total} action"
                f"{'s' if summary.total != 1 else ''} "
                "executed successfully."
            )

        if summary.succeeded == 0:
            return f"All {summary.total} actions failed."

        return (
            f"{summary.succeeded} action"
            f"{'s' if summary.succeeded != 1 else ''} "
            "executed successfully, "
            f"{summary.failed} failed."
        )
