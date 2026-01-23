from task_agent.core.goal import Goal
from task_agent.planning.plan import Plan
from task_agent.planning.templates import (
    document_templates,
    data_templates,
    reasoning_templates,
    code_readonly_templates,
)


def create_plan(goal: Goal) -> Plan:
    if goal.domain == "document":
        tasks = document_templates()
    elif goal.domain == "data":
        tasks = data_templates()
    elif goal.domain == "reasoning":
        tasks = reasoning_templates()
    elif goal.domain == "code_readonly":
        tasks = code_readonly_templates()
    else:
        raise ValueError(f"No planner available for domain: {goal.domain}")

    return Plan(tasks=tasks)
