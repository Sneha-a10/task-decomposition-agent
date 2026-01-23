from abc import ABC, abstractmethod
from typing import Any, Dict


class Tool(ABC):
    name: str

    @abstractmethod
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        pass
