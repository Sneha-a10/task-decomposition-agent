import json
from pathlib import Path
from typing import Type

from task_agent.core.state import ExecutionState


class StateStore:
    def __init__(self, base_path: Path):
        self.base_path = base_path
        self.base_path.mkdir(parents=True, exist_ok=True)

    def save(self, state: ExecutionState, run_id: str) -> None:
        path = self.base_path / f"{run_id}.json"
        with path.open("w", encoding="utf-8") as f:
            json.dump(state, f, default=lambda o: o.__dict__, indent=2)

    def load(self, run_id: str) -> ExecutionState:
        path = self.base_path / f"{run_id}.json"
        if not path.exists():
            raise FileNotFoundError(f"No state found for run_id={run_id}")

        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        return ExecutionState(**data)
