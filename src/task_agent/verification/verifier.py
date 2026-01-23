from task_agent.core.state import ExecutionState
from task_agent.planning.task import Task


class Verifier:
    def verify_last_step(self, state: ExecutionState) -> None:
        if state.current_task_index == 0:
            raise RuntimeError("No task has been executed yet")

        task_index = state.current_task_index - 1
        task: Task = state.tasks[task_index]

        if task.task_id not in state.artifacts:
            raise RuntimeError(
                f"Missing artifacts for task {task.task_id}"
            )

        result = state.artifacts[task.task_id]

        for expected_key in task.expected_outputs:
            if expected_key not in result:
                raise RuntimeError(
                    f"Expected output '{expected_key}' missing "
                    f"for task {task.task_id}"
                )
