from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass(frozen=True)
class Task:
    task_id: str
    description: str
    inputs: Dict[str, Any] = field(default_factory=dict)
    expected_outputs: List[str] = field(default_factory=list)
    allowed_tools: List[str] = field(default_factory=list)
