from core.action_executor import ActionResult
from models.action import Action
from models.execution_summary import ExecutionSummary

success = ActionResult(
    action=Action(
        skill="open_application",
        arguments={
            "application": "Notepad",
        },
    ),
    success=True,
)

failure = ActionResult(
    action=Action(
        skill="focus_window",
        arguments={
            "title": "Notepad",
        },
    ),
    success=False,
    error="Window not found.",
)

summary = ExecutionSummary(
    [
        success,
        failure,
    ]
)


if summary.total != 2:
    raise RuntimeError(f"Expected 2 actions, got {summary.total}")

if summary.succeeded != 1:
    raise RuntimeError(f"Expected 1 success, got {summary.succeeded}")

if summary.failed != 1:
    raise RuntimeError(f"Expected 1 failure, got {summary.failed}")

if len(summary.failures) != 1:
    raise RuntimeError("Expected exactly one failed action.")

if summary.failures[0].action.skill != "focus_window":
    raise RuntimeError("Incorrect failed action returned.")

if summary.failures[0].error != "Window not found.":
    raise RuntimeError("Incorrect failure reason returned.")


print("\nEXECUTION SUMMARY FAILURE TEST PASSED")
