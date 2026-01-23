from task_agent.core.goal import Goal


ALLOWED_DOMAINS = {
    "document",
    "reasoning",
    "data",
    "code_readonly",
}


def validate_goal(goal: Goal) -> None:
    if not goal.raw_text or not goal.raw_text.strip():
        raise ValueError("Goal text cannot be empty.")

    if goal.domain is None:
        raise ValueError("Goal domain must be specified.")

    if goal.domain not in ALLOWED_DOMAINS:
        raise ValueError(
            f"Unsupported goal domain: {goal.domain}. "
            f"Allowed domains: {sorted(ALLOWED_DOMAINS)}"
        )
