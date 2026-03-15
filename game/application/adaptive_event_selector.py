from __future__ import annotations

from game.domain.events.adaptive_event import AdaptiveEvent
from game.domain.events.event import GameEvent
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState
from game.domain.ports.event_repository import EventRepository


class AdaptiveEventSelector:
    def __init__(self, repository: EventRepository) -> None:
        self._repository = repository

    def select(self, state: GameState, role: Role) -> GameEvent | None:
        adaptive_events = self._repository.get_adaptive_events(role)
        for adaptive in adaptive_events:
            if adaptive.condition(state):
                return adaptive.event
        return None
