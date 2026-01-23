from dataclasses import dataclass, field
from typing import List

from task_agent.planning.task import Task


@dataclass
class Plan:
    tasks: List[Task] = field(default_factory=list)
