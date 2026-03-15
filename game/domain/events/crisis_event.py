from __future__ import annotations

from dataclasses import dataclass

from game.domain.events.event import Option
from game.domain.model.impact import Impact


@dataclass(frozen=True, slots=True)
class CrisisEvent:
    id: str
    title: str
    context: str
    base_impact_ceo: Impact
    base_impact_gov: Impact
    options_ceo: tuple[Option, ...]
    options_gov: tuple[Option, ...]
