from task_agent.core.state import ExecutionState
from task_agent.planning.planner import create_plan


class FailureHandler:
    def handle(self, state: ExecutionState, error: Exception) -> None:
        retries = state.artifacts.get("_retries", 0)

        if retries < 1:
            state.artifacts["_retries"] = retries + 1
            state.trace.append("Retrying last step")
            return

        # Partial replan once
        if not state.artifacts.get("_replanned"):
            state.artifacts["_replanned"] = True
            state.trace.append("Performing partial replan")

            new_plan = create_plan(state.goal)
            state.tasks = state.tasks[:state.current_task_index] + new_plan.tasks
            state.current_task_index = len(state.tasks) - len(new_plan.tasks)

            return

        state.status = "failed"
        state.error = str(error)
        state.trace.append("Execution stopped after retry and replan failure")
        raise error
