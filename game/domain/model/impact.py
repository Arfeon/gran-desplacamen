from __future__ import annotations

from dataclasses import dataclass

from game.domain.model.enums import Role


@dataclass(frozen=True, slots=True)
class Impact:
    target_role: Role
    deltas: dict[str, float]
