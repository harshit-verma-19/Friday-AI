from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys
from ai.action_validator import ActionValidator

bootstrap = Bootstrap()
bootstrap.initialize()

llm = bootstrap.context.get(ServiceKeys.LLM)

skills = bootstrap.context.get(ServiceKeys.SKILLS)

executor = bootstrap.context.get(ServiceKeys.ACTION_EXECUTOR)

response = llm.generate("Focus the Notepad window")

if response.plan is None or response.plan.is_empty():
    raise RuntimeError("LLM returned no actions.")

print("\nLLM generated:")

for action in response.plan.actions:
    print(f"skill={action.skill}, " f"arguments={action.arguments}")

validated_plan = ActionValidator.validate(
    response.plan,
    skills,
)

if validated_plan.is_empty():
    raise RuntimeError("Validator rejected the LLM plan.")

print("\nValidated actions:")

for action in validated_plan.actions:
    print(f"skill={action.skill}, " f"arguments={action.arguments}")

results = executor.execute(validated_plan)

print("\nExecution results:")

for result in results:
    print(f"{result.action.skill}: " f"{result.success}")

if not results:
    raise RuntimeError("No execution results.")

if not all(result.success for result in results):
    raise RuntimeError("Validated action execution failed.")

print("\nLLM VALIDATION PIPELINE PASSED")
