from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys
from models.action import Action
from models.action_plan import ActionPlan

bootstrap = Bootstrap()
bootstrap.initialize()

skills = bootstrap.context.get(ServiceKeys.SKILLS)

plan = ActionPlan()

plan.add(
    Action(
        skill="type_text",
        arguments={
            "text": "TYPE SKILL TEST",
        },
    )
)

executor = bootstrap.context.get(ServiceKeys.ACTION_EXECUTOR)

results = executor.execute(plan)

print("\nExecution results:")

for result in results:
    print(f"{result.action.skill}: " f"{result.success}")

if not results:
    raise RuntimeError("No results returned.")

if not all(result.success for result in results):
    raise RuntimeError("Type skill failed.")

print("\nTYPE TEXT SKILL TEST PASSED")
