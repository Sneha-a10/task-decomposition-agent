from typing import Any, Dict
from pathlib import Path

from task_agent.tools.base import Tool


class FileSystemTool(Tool):
    name = "filesystem"

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        path = inputs.get("path")
        if path is None:
            raise ValueError("Missing 'path' input for filesystem tool")

        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        content = file_path.read_text(encoding="utf-8")
        return {"content": content}
