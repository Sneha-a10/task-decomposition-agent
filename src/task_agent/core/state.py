from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from task_agent.core.goal import Goal


@dataclass
class ExecutionState:
    goal: Goal
    tasks: List[Any] = field(default_factory=list)
    current_task_index: int = 0
    artifacts: Dict[str, Any] = field(default_factory=dict)
    trace: List[str] = field(default_factory=list)
    status: str = "initialized"
    error: Optional[str] = None
