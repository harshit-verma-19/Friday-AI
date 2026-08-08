
from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys

bootstrap = Bootstrap()
bootstrap.initialize()

llm = bootstrap.context.get(ServiceKeys.LLM)

response = llm.generate("Focus the Notepad window")

print("\nAI message:")
print(response.message)

print("\nGenerated actions:")

if response.plan is None:
    raise RuntimeError("AI returned no action plan.")

for action in response.plan.actions:
    print(f"skill={action.skill}, " f"arguments={action.arguments}")

if response.plan.is_empty():
    raise RuntimeError("AI returned an empty action plan.")

action = response.plan.actions[0]

if action.skill != "focus_window":
    raise RuntimeError(f"Expected focus_window, got {action.skill}")

print("\nLLM ACTION PLAN TEST PASSED")
