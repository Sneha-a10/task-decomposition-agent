from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Goal:
    raw_text: str
    domain: Optional[str] = None
