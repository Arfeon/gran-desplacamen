from __future__ import annotations

from typing import Protocol

from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState


class AIPlayer(Protocol):
    def choose_event_option(
        self,
        event: GameEvent,
        state: GameState,
        role: Role,
        locked_options: set[str],
    ) -> str: ...

    def choose_crisis_option(
        self,
        crisis: CrisisEvent,
        state: GameState,
        role: Role,
    ) -> str: ...
