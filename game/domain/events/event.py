from __future__ import annotations

from dataclasses import dataclass, field

from game.domain.model.enums import Phase, Role
from game.domain.model.impact import Impact


@dataclass(frozen=True, slots=True)
class Option:
    id: str
    text: str
    impact_self: Impact
    impact_rival: Impact
    requires: str | None = None
    narration: str | None = None


@dataclass(frozen=True, slots=True)
class GameEvent:
    id: str
    phase: Phase
    role: Role
    title: str
    context: str
    options: tuple[Option, ...]
    turn: int | None = None
    trigger: str | None = None
