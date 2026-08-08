from core.bootstrap import Bootstrap
from core.service_keys import ServiceKeys
from models.action import Action
from models.action_plan import ActionPlan

bootstrap = Bootstrap()
bootstrap.initialize()

skills = bootstrap.context.get(ServiceKeys.SKILLS)


def validate_action(
    skill: str,
    arguments: dict,
    expected_count: int,
) -> None:

    plan = ActionPlan()

    plan.add(
        Action(
            skill=skill,
            arguments=arguments,
        )
    )

    from ai.action_validator import ActionValidator

    validated = ActionValidator.validate(
        plan,
        skills,
    )

    if len(validated.actions) != expected_count:
        raise RuntimeError(
            f"Validation failed for "
            f"{skill}: "
            f"expected {expected_count}, "
            f"got {len(validated.actions)}"
        )


# Valid actions
validate_action(
    "focus_window",
    {"title": "Notepad"},
    1,
)

validate_action(
    "open_application",
    {"application": "Notepad"},
    1,
)

validate_action(
    "type_text",
    {"text": "Hello FRIDAY"},
    1,
)

validate_action(
    "list_windows",
    {},
    1,
)

validate_action(
    "hello",
    {},
    1,
)


# Missing required argument
validate_action(
    "focus_window",
    {},
    0,
)

# Unexpected argument
validate_action(
    "focus_window",
    {"wrong_argument": "Notepad"},
    0,
)

# Unknown skill
validate_action(
    "does_not_exist",
    {},
    0,
)


print("\nACTION VALIDATOR TEST PASSED")
