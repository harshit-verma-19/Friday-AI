from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys
from planner.planner import Planner

bootstrap = Bootstrap()
bootstrap.initialize()

planner = Planner()

plan = planner.plan("focus Notepad")

executor = bootstrap.context.get(ServiceKeys.ACTION_EXECUTOR)

results = executor.execute(plan)

print("\nResults:")

for result in results:
    print(f"{result.action.skill}: " f"{result.success}")

if not results:
    raise RuntimeError("No action results returned.")

if not results[0].success:
    raise RuntimeError("Failed to focus Notepad.")

print("\nPLANNER EXECUTOR TEST PASSED")
