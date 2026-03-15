from __future__ import annotations

from dataclasses import dataclass

from game.domain.model.enums import Phase
from game.domain.model.impact import Impact


@dataclass(frozen=True, slots=True)
class PeopleEvent:
    id: str
    phase: Phase
    trigger: str
    title: str
    narration: str
    impact_ceo: Impact
    impact_gov: Impact
