from core.action_executor import ActionResult
from models.action import Action
from models.execution_summary import ExecutionSummary

results = [
    ActionResult(
        action=Action(
            skill="open_application",
            arguments={"application": "Notepad"},
        ),
        success=True,
    ),
    ActionResult(
        action=Action(
            skill="focus_window",
            arguments={"title": "Notepad"},
        ),
        success=True,
    ),
    ActionResult(
        action=Action(
            skill="type_text",
            arguments={"text": "Hello FRIDAY"},
        ),
        success=False,
        error="Test failure",
    ),
]


summary = ExecutionSummary(results)


if summary.total != 3:
    raise RuntimeError(f"Expected 3 total actions, " f"got {summary.total}")

if summary.succeeded != 2:
    raise RuntimeError(f"Expected 2 successful actions, " f"got {summary.succeeded}")

if summary.failed != 1:
    raise RuntimeError(f"Expected 1 failed action, " f"got {summary.failed}")

if summary.success:
    raise RuntimeError("Summary incorrectly reports success.")


print("\nEXECUTION SUMMARY TEST PASSED")
