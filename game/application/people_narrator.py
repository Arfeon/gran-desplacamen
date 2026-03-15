from __future__ import annotations

import random

from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import Phase
from game.domain.model.game_state import GameState
from game.domain.ports.event_repository import EventRepository
from game.domain.ports.game_presenter import GamePresenter


_ALL_METRICS = {
    "nivel_tech", "cash", "valor_accion", "imagen",
    "riesgo_regulatorio", "moral_interna",
    "aprobacion", "tension_social", "presupuesto",
    "paro_white_collar", "paro_blue_collar", "legitimidad",
}


class PeopleNarrator:
    def __init__(self, repository: EventRepository, presenter: GamePresenter) -> None:
        self._repository = repository
        self._presenter = presenter
        self._fired_ids: set[str] = set()

    def check_and_fire(self, state: GameState) -> GameState:
        phase = state.current_phase
        candidates = [
            ev for ev in self._repository.get_people_events()
            if ev.phase == phase
            and ev.id not in self._fired_ids
            and _trigger_met(ev.trigger, state)
        ]

        if not candidates:
            return state

        event = random.choice(candidates)  # noqa: S311
        self._fired_ids.add(event.id)

        self._presenter.show_people_event(event)

        state = state.apply_impact(event.impact_ceo)
        state = state.apply_impact(event.impact_gov)

        return state

    def reset(self) -> None:
        self._fired_ids.clear()


def _trigger_met(trigger: str, state: GameState) -> bool:
    namespace = {}
    for name in _ALL_METRICS:
        if hasattr(state.government, name):
            namespace[name] = getattr(state.government, name).value
        if hasattr(state.corporation, name):
            namespace[name] = getattr(state.corporation, name).value
    try:
        return bool(eval(trigger, {"__builtins__": {}}, namespace))  # noqa: S307
    except Exception:
        return False
