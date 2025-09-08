from __future__ import annotations

from typing import Dict, Any
from dataclasses import dataclass, field


@dataclass
class InMemoryStore:
    users: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    runs: Dict[str, list] = field(default_factory=dict)
    routes_cache: Dict[str, list] = field(default_factory=dict)
    tests: Dict[str, Dict[str, Any]] = field(default_factory=dict)


store = InMemoryStore()
