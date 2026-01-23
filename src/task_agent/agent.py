from pathlib import Path
import uuid

from task_agent.core.goal import Goal
from task_agent.core.goal_validation import validate_goal
from task_agent.core.state import ExecutionState
from task_agent.core.state_store import StateStore
from task_agent.core.executor import Executor
from task_agent.core.failure import FailureHandler
from task_agent.planning.planner import create_plan
from task_agent.tools.manager import ToolManager
from task_agent.tools.filesystem import FileSystemTool
from task_agent.verification.verifier import Verifier
from task_agent.tools.llm import LocalSummarizationLLMTool

class TaskAgent:
    def __init__(self, state_dir: Path):
        self.state_store = StateStore(state_dir)
        self.tool_manager = ToolManager()
        self.executor = Executor(self.tool_manager)
        self.verifier = Verifier()
        self.failure_handler = FailureHandler()
        self._register_tools()

    def _register_tools(self) -> None:
        self.tool_manager.register(FileSystemTool())
        self.tool_manager.register(LocalSummarizationLLMTool())

    def run(self, goal: Goal, user_inputs: dict) -> str:
        validate_goal(goal)

        run_id = str(uuid.uuid4())
        state = ExecutionState(goal=goal)
        state.artifacts["_user_inputs"] = user_inputs
        state.trace.append("State initialized")

        plan = create_plan(goal)
        state.tasks = plan.tasks
        state.trace.append(f"Plan created with {len(plan.tasks)} tasks")

        while state.status != "completed":
            try:
                self.executor.run_next(state)
                state.trace.append("Executed task step")

                self.verifier.verify_last_step(state)
                state.trace.append("Step verified")

                if state.current_task_index >= len(state.tasks):
                    state.status = "completed"

            except Exception as e:
                self.failure_handler.handle(state, e)

            self.state_store.save(state, run_id)

        return run_id
