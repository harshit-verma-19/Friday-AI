"""
Structured AI response.
"""

from dataclasses import dataclass, field

from models.action_plan import ActionPlan


@dataclass(slots=True)
class AgentResponse:

    plan: ActionPlan = field(default_factory=ActionPlan)

    message: str = ""

    success: bool = True
