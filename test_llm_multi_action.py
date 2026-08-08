from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys

bootstrap = Bootstrap()
bootstrap.initialize()

llm = bootstrap.context.get(ServiceKeys.LLM)

executor = bootstrap.context.get(ServiceKeys.ACTION_EXECUTOR)

response = llm.generate("Open Notepad and type Hello FRIDAY.")

print("\nAI message:")
print(response.message)

if response.plan is None or response.plan.is_empty():
    raise RuntimeError("AI returned no actions.")

print("\nGenerated actions:")

for index, action in enumerate(
    response.plan.actions,
    start=1,
):
    print(f"{index}. " f"skill={action.skill}, " f"arguments={action.arguments}")

if len(response.plan.actions) < 2:
    raise RuntimeError("Expected at least two actions.")

results = executor.execute(response.plan)

print("\nExecution results:")

for result in results:
    print(f"{result.action.skill}: " f"{result.success}")

if not results:
    raise RuntimeError("No execution results.")

if not all(result.success for result in results):
    raise RuntimeError("One or more actions failed.")

print("\nMULTI-ACTION AI TEST PASSED")
