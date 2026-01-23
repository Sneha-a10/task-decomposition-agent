from typing import Any, Dict

from task_agent.core.state import ExecutionState
from task_agent.core.input_resolver import TaskInputResolver
from task_agent.planning.task import Task
from task_agent.tools.manager import ToolManager


class Executor:
    def __init__(self, tool_manager: ToolManager):
        self.tool_manager = tool_manager
        self.input_resolver = TaskInputResolver()

    def run_next(self, state: ExecutionState) -> None:
        if state.current_task_index >= len(state.tasks):
            state.status = "completed"
            return

        task: Task = state.tasks[state.current_task_index]

        if not task.allowed_tools:
            raise RuntimeError(f"No tools allowed for task {task.task_id}")

        tool_name = task.allowed_tools[0]

        # Resolve inputs
        if tool_name == "llm":
            resolved_inputs = state.artifacts.get("_llm_input", {})
        else:
            resolved_inputs = self.input_resolver.resolve(
                state.goal,
                task,
                state.artifacts.get("_user_inputs", {}),
            )

        tool = self.tool_manager.get(tool_name)
        result = tool.run(resolved_inputs)

        state.artifacts[task.task_id] = result
        state.trace.append(f"Executed task: {task.task_id}")

        # Bridge filesystem → LLM explicitly
        if task.task_id == "read_document":
            content = result.get("content")
            if content is None:
                raise RuntimeError("Filesystem tool did not return content")

            state.artifacts["_llm_input"] = {"text": content}

        state.current_task_index += 1
