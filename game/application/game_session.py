from __future__ import annotations

from game.application.adaptive_event_selector import AdaptiveEventSelector
from game.application.crisis_manager import CrisisManager
from game.application.people_narrator import PeopleNarrator
from game.application.phase_manager import PhaseManager
from game.application.turn_executor import TurnExecutor
from game.domain.engine.event_selector import EventSelector
from game.domain.engine.game_over_evaluator import evaluate as evaluate_game_over
from game.domain.events.event import GameEvent
from game.domain.model.enums import GameMode, Phase, Role
from game.domain.model.game_state import GameState
from game.domain.ports.ai_player import AIPlayer
from game.domain.ports.event_repository import EventRepository
from game.domain.ports.game_presenter import GamePresenter
from game.domain.scoring import calculator

TOTAL_TURNS = 12
CRISIS_AFTER_TURN = 8


class GameSession:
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
        self._turn_executor = TurnExecutor(presenter, ai_player, ai_role)
        self._phase_manager = PhaseManager(presenter)
        self._crisis_manager = CrisisManager(
            repository, presenter, ai_player, ai_role,
        )
        self._adaptive_selector = AdaptiveEventSelector(repository)
        self._event_selector = EventSelector()
        self._people_narrator = PeopleNarrator(repository, presenter)

    def run(
        self,
        mode: GameMode | None = None,
        solo_role: Role | None = None,
    ) -> None:
        if mode is None:
            self._presenter.show_title_screen()
            self._presenter.show_intro()
            mode, solo_role = self._presenter.show_main_menu()

        state = GameState.initial()
        crisis_triggered = False
        self._event_selector.reset()
        self._people_narrator.reset()

        for turn_number in range(1, TOTAL_TURNS + 1):
            state = GameState(
                government=state.government,
                corporation=state.corporation,
                current_turn=turn_number,
                game_over_reason=state.game_over_reason,
                decision_log=state.decision_log,
                consecutive_b_ceo=state.consecutive_b_ceo,
                consecutive_b_gov=state.consecutive_b_gov,
                crisis_fired_ids=state.crisis_fired_ids,
            )

            if state.is_finished:
                break

            self._phase_manager.check_transition(state)

            if not crisis_triggered and turn_number == CRISIS_AFTER_TURN + 1:
                state = self._crisis_manager.resolve(state)
                crisis_triggered = True
                if state.is_finished:
                    result = evaluate_game_over(state)
                    if result:
                        self._presenter.show_game_over(
                            result.reason, result.loser_message, state
                        )
                    self._show_final_results(state, mode)
                    return

            roles_this_turn = self._roles_for_turn(turn_number, mode, solo_role)

            for role in roles_this_turn:
                if state.is_finished:
                    break

                event = self._resolve_event(state, turn_number, role)
                state, game_over = self._turn_executor.execute(state, event)

                if game_over:
                    self._presenter.show_game_over(
                        game_over.reason, game_over.loser_message, state
                    )
                    self._show_final_results(state, mode)
                    return

            if not state.is_finished:
                state = self._check_conditional_crises(state)
                if state.is_finished:
                    result = evaluate_game_over(state)
                    if result:
                        self._presenter.show_game_over(
                            result.reason, result.loser_message, state
                        )
                    self._show_final_results(state, mode)
                    return

            if not state.is_finished:
                state = self._people_narrator.check_and_fire(state)

        self._phase_manager.show_final_phase_summary(state)
        self._show_final_results(state, mode)

    def _resolve_event(
        self, state: GameState, turn: int, role: Role
    ) -> GameEvent:
        if turn == TOTAL_TURNS:
            adaptive = self._adaptive_selector.select(state, role)
            if adaptive:
                return adaptive

        # Try fixed narrative event for this turn (only key story beats have one)
        try:
            return self._repository.get_event(turn, role)
        except KeyError:
            pass

        # Otherwise pick from weighted pool
        phase = Phase.from_turn(turn)
        pool = self._repository.get_event_pool(phase, role)
        selected = self._event_selector.select(pool, state, role)
        if selected:
            return selected

        # Fallback: any pool event from adjacent phases
        for fallback_phase in Phase:
            if fallback_phase == phase:
                continue
            pool = self._repository.get_event_pool(fallback_phase, role)
            selected = self._event_selector.select(pool, state, role)
            if selected:
                return selected

        # Last resort: reset used IDs and retry
        self._event_selector.reset()
        pool = self._repository.get_event_pool(phase, role)
        selected = self._event_selector.select(pool, state, role)
        if selected:
            return selected

        raise RuntimeError(f"No event available for turn {turn}, role {role.name}")

    def _roles_for_turn(
        self, turn: int, mode: GameMode, solo_role: Role | None
    ) -> list[Role]:
        if mode == GameMode.SOLO and solo_role is not None:
            return [solo_role]
        # DUAL and AI_LOCAL both play both roles each turn
        return [Role.CEO, Role.GOVERNMENT]

    def _check_conditional_crises(self, state: GameState) -> GameState:
        if state.current_turn < 3:
            return state
        for cc in self._repository.get_conditional_crises():
            if cc.crisis.id in state.crisis_fired_ids:
                continue
            if state.current_turn < cc.min_turn:
                continue
            if cc.trigger(state):
                state = state.mark_crisis_fired(cc.crisis.id)
                state = self._crisis_manager.resolve_specific(state, cc.crisis)
                if state.is_finished:
                    return state
                break  # at most one conditional crisis per turn
        return state

    def _show_final_results(self, state: GameState, mode: GameMode) -> None:
        ceo_score = calculator.calculate_ceo_score(state.corporation)
        gov_score = calculator.calculate_gov_score(state.government)
        ceo_rank = calculator.rank_from_score(ceo_score)
        gov_rank = calculator.rank_from_score(gov_score)
        has_two_players = mode in (GameMode.DUAL, GameMode.AI_LOCAL)
        winner = calculator.determine_winner(ceo_score, gov_score) if has_two_players else None

        self._presenter.show_results(
            state, ceo_score, gov_score, ceo_rank, gov_rank, winner, mode
        )
