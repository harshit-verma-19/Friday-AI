"""
Summary of an executed ActionPlan.
"""

from dataclasses import dataclass

from core.action_executor import ActionResult


@dataclass(slots=True)
class ExecutionSummary:
    """
    Summarizes the results of an action plan.
    """

    results: list[ActionResult]

    @property
    def total(self) -> int:
        return len(self.results)

    @property
    def succeeded(self) -> int:
        return sum(result.success for result in self.results)

    @property
    def failed(self) -> int:
        return sum(not result.success for result in self.results)

    @property
    def success(self) -> bool:
        return self.total > 0 and self.failed == 0

    @property
    def failures(self) -> list[ActionResult]:
        """
        Return all failed action results.
        """

        return [result for result in self.results if not result.success]
