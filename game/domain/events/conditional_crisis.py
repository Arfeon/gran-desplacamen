from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from game.domain.events.crisis_event import CrisisEvent
from game.domain.model.game_state import GameState


@dataclass(frozen=True, slots=True)
class ConditionalCrisis:
    crisis: CrisisEvent
    trigger: Callable[[GameState], bool]
    min_turn: int
