from core.action_executor import ActionExecutor
from models.action import Action
from models.action_plan import ActionPlan


class FailingSkill:

    name = "failing_skill"

    def execute(self):
        raise RuntimeError("Intentional test failure")


class SuccessfulSkill:

    name = "successful_skill"

    def execute(self):
        return True


class TestSkillManager:

    def __init__(self):
        self._skills = {
            "failing_skill": FailingSkill(),
            "successful_skill": SuccessfulSkill(),
        }

    def list_skills(self):
        return list(self._skills.keys())

    def get(self, name):
        return self._skills[name]

    def execute(self, name, **kwargs):
        return self.get(name).execute(**kwargs)


plan = ActionPlan()

plan.add(
    Action(
        skill="failing_skill",
    )
)

plan.add(
    Action(
        skill="successful_skill",
    )
)


executor = ActionExecutor(
    TestSkillManager()
)

results = executor.execute(plan)

if len(results) != 2:
    raise RuntimeError(
        f"Expected 2 results, got {len(results)}"
    )

if results[0].success is not False:
    raise RuntimeError(
        "Failing action was not marked as failed."
    )

if results[0].error != "Intentional test failure":
    raise RuntimeError(
        f"Unexpected error: {results[0].error}"
    )

if results[1].success is not True:
    raise RuntimeError(
        "Executor did not continue after failure."
    )

print("\nEXECUTOR FAILURE HANDLING TEST PASSED")