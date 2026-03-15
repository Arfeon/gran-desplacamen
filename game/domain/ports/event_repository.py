from __future__ import annotations

from typing import Protocol

from game.domain.events.adaptive_event import AdaptiveEvent
from game.domain.events.conditional_crisis import ConditionalCrisis
from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent
from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import Phase, Role


class EventRepository(Protocol):
    def get_event(self, turn: int, role: Role) -> GameEvent: ...

    def get_event_pool(self, phase: Phase, role: Role) -> list[GameEvent]: ...

    def get_crisis_events(self) -> list[CrisisEvent]: ...

    def get_conditional_crises(self) -> list[ConditionalCrisis]: ...

    def get_adaptive_events(self, role: Role) -> list[AdaptiveEvent]: ...

    def get_people_events(self) -> list[PeopleEvent]: ...
