from __future__ import annotations

from game.domain.model.enums import Phase
from game.domain.model.game_state import GameState
from game.domain.ports.game_presenter import GamePresenter


class PhaseManager:
    def __init__(self, presenter: GamePresenter) -> None:
        self._presenter = presenter
        self._last_phase: Phase | None = None

    def check_transition(self, state: GameState) -> bool:
        current = state.current_phase
        if self._last_phase is not None and current != self._last_phase:
            self._presenter.show_phase_summary(state, self._last_phase)
            self._last_phase = current
            return True
        if self._last_phase is None:
            self._last_phase = current
        return False

    def show_final_phase_summary(self, state: GameState) -> None:
        phase = self._last_phase or Phase.NO_RETORN
        self._presenter.show_phase_summary(state, phase)

    @property
    def is_between_p2_and_p3(self) -> bool:
        return self._last_phase == Phase.NO_RETORN
