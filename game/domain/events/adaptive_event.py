from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from game.domain.events.event import GameEvent
from game.domain.model.game_state import GameState


@dataclass(frozen=True, slots=True)
class AdaptiveEvent:
    condition: Callable[[GameState], bool]
    event: GameEvent
