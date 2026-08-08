from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys
from ai.action_converter import ActionConverter

bootstrap = Bootstrap()
bootstrap.initialize()

executor = bootstrap.context.get(ServiceKeys.ACTION_EXECUTOR)

actions = [
    {
        "skill": "focus_window",
        "arguments": {
            "title": "Notepad",
        },
    }
]

plan = ActionConverter.convert(actions)

results = executor.execute(plan)

print("\nResults:")

for result in results:
    print(f"{result.action.skill}: " f"{result.success}")

if not results:
    raise RuntimeError("No action results returned.")

if not results[0].success:
    raise RuntimeError("FRIDAY failed to focus Notepad.")

print("\nAI ACTION BRIDGE TEST PASSED")
