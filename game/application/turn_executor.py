from __future__ import annotations

from game.domain.engine import displacement_engine, impact_applicator
from game.domain.engine.game_over_evaluator import GameOverResult, evaluate
from game.domain.engine.option_availability import is_available
from game.domain.events.event import GameEvent
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState
from game.domain.ports.ai_player import AIPlayer
from game.domain.ports.game_presenter import GamePresenter


class TurnExecutor:
    def __init__(
        self,
        presenter: GamePresenter,
        ai_player: AIPlayer | None = None,
        ai_role: Role | None = None,
    ) -> None:
        self._presenter = presenter
        self._ai_player = ai_player
        self._ai_role = ai_role

    def execute(
        self, state: GameState, event: GameEvent
    ) -> tuple[GameState, GameOverResult | None]:
        role = event.role
        self._presenter.show_dashboard(state, role)

        locked = {
            o.id.upper()
            for o in event.options
            if not is_available(o, state, role)
        }

        is_ai_turn = self._ai_player is not None and role == self._ai_role

        if is_ai_turn:
            assert self._ai_player is not None
            self._presenter.show_event(event, locked_options=locked, ai_mode=True)
            self._presenter.show_ai_thinking()
            choice = self._ai_player.choose_event_option(
                event, state, role, locked,
            )
            self._presenter.show_ai_choice(choice)
        else:
            choice = self._presenter.show_event(event, locked_options=locked)

        option_map = {o.id.upper(): o for o in event.options}
        selected = option_map[choice.upper()]

        state_before = state
        state = state.record_choice(role, choice)
        state = impact_applicator.apply(state, selected)
        state = state.log_decision(
            f"T{state.current_turn} [{role.name}] {event.id} → {selected.id}"
        )

        state_after_choice = state
        state = displacement_engine.run(state)

        self._presenter.show_impact_summary(
            state_before, state, role, narration=selected.narration,
            mid_state=state_after_choice,
        )

        game_over = evaluate(state)
        if game_over:
            return state.with_game_over(game_over.reason), game_over

        return state, None
