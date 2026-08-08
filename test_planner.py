from planner.planner import Planner

planner = Planner()

plan = planner.plan("focus Notepad")

print("Generated actions:")

for action in plan.actions:
    print(f"skill={action.skill}, " f"arguments={action.arguments}")

if len(plan.actions) != 1:
    raise RuntimeError("Expected exactly one action.")

action = plan.actions[0]

if action.skill != "focus_window":
    raise RuntimeError(f"Unexpected skill: {action.skill}")

if action.arguments.get("title") != "notepad":
    raise RuntimeError(f"Unexpected title: {action.arguments}")

print("PLANNER TEST PASSED")
