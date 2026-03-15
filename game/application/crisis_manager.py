from __future__ import annotations

import random

from game.domain.events.crisis_event import CrisisEvent
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState
from game.domain.engine import impact_applicator
from game.domain.engine import displacement_engine
from game.domain.engine.game_over_evaluator import evaluate
from game.domain.ports.ai_player import AIPlayer
from game.domain.ports.event_repository import EventRepository
from game.domain.ports.game_presenter import GamePresenter


class CrisisManager:
    def __init__(
        self,
        repository: EventRepository,
        presenter: GamePresenter,
        ai_player: AIPlayer | None = None,
        ai_role: Role | None = None,
    ) -> None:
        self._repository = repository
        self._presenter = presenter
        self._ai_player = ai_player
        self._ai_role = ai_role

    def resolve(self, state: GameState) -> GameState:
        crises = self._repository.get_crisis_events()
        if not crises:
            return state
        crisis = random.choice(crises)  # noqa: S311
        return self._run_crisis(state, crisis)

    def resolve_specific(self, state: GameState, crisis: CrisisEvent) -> GameState:
        return self._run_crisis(state, crisis)

    def _run_crisis(self, state: GameState, crisis: CrisisEvent) -> GameState:
        self._presenter.show_crisis_intro(crisis)

        state = state.apply_impact(crisis.base_impact_ceo)
        state = state.apply_impact(crisis.base_impact_gov)

        state = self._resolve_role(state, crisis, Role.CEO)
        state = self._resolve_role(state, crisis, Role.GOVERNMENT)

        state = displacement_engine.run(state)

        game_over = evaluate(state)
        if game_over:
            state = state.with_game_over(game_over.reason)

        return state

    def _resolve_role(
        self, state: GameState, crisis: CrisisEvent, role: Role,
    ) -> GameState:
        is_ai = self._ai_player is not None and role == self._ai_role

        if is_ai:
            assert self._ai_player is not None
            self._presenter.show_crisis(crisis, role, ai_mode=True)
            self._presenter.show_ai_thinking()
            choice = self._ai_player.choose_crisis_option(crisis, state, role)
            self._presenter.show_ai_choice(choice)
        else:
            choice = self._presenter.show_crisis(crisis, role)

        option = _find_option(crisis, role, choice)
        state_before = state
        state = impact_applicator.apply(state, option)
        self._presenter.show_impact_summary(
            state_before, state, role, narration=option.narration,
        )
        return state


def _find_option(crisis: CrisisEvent, role: Role, choice: str):
    options = crisis.options_ceo if role == Role.CEO else crisis.options_gov
    option_map = {o.id.upper(): o for o in options}
    return option_map[choice.upper()]
