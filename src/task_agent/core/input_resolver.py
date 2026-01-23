from typing import Dict

from task_agent.core.goal import Goal
from task_agent.planning.task import Task


class TaskInputResolver:
    def resolve(
        self,
        goal: Goal,
        task: Task,
        user_inputs: Dict[str, str],
    ) -> Dict[str, str]:
        # Document domain: require explicit file path
        if goal.domain == "document":
            if "path" not in user_inputs:
                raise ValueError(
                    "Document tasks require --input path=<file_path>"
                )
            return {"path": user_inputs["path"]}

        # Other domains not implemented yet
        raise NotImplementedError(
            f"No input resolver for domain: {goal.domain}"
        )
