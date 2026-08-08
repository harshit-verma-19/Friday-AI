from core.action_executor import ActionResult
from core.execution_reporter import ExecutionReporter
from models.action import Action
from models.execution_summary import ExecutionSummary


def result(success: bool) -> ActionResult:
    return ActionResult(
        action=Action(skill="test"),
        success=success,
    )


# No actions
summary = ExecutionSummary([])
message = ExecutionReporter.report(summary)

assert message == "No actions were executed."


# One success
summary = ExecutionSummary(
    [
        result(True),
    ]
)

message = ExecutionReporter.report(summary)

assert message == "1 action executed successfully."


# Multiple successes
summary = ExecutionSummary(
    [
        result(True),
        result(True),
        result(True),
    ]
)

message = ExecutionReporter.report(summary)

assert message == "3 actions executed successfully."


# Mixed result
summary = ExecutionSummary(
    [
        result(True),
        result(True),
        result(False),
    ]
)

message = ExecutionReporter.report(summary)

assert message == "2 actions executed successfully, 1 failed."


# Everything failed
summary = ExecutionSummary(
    [
        result(False),
        result(False),
    ]
)

message = ExecutionReporter.report(summary)

assert message == "All 2 actions failed."


print("\nEXECUTION REPORTER TEST PASSED")
