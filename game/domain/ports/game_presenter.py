from __future__ import annotations

from typing import Protocol

from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent
from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import GameMode, Phase, Rank, Role
from game.domain.model.game_state import GameState


class GamePresenter(Protocol):
    def show_title_screen(self) -> None: ...

    def show_intro(self) -> None: ...

    def show_main_menu(self) -> tuple[GameMode, Role | None]: ...

    def show_dashboard(self, state: GameState, role: Role) -> None: ...

    def show_impact_summary(
        self, before: GameState, after: GameState, role: Role,
        narration: str | None = None, mid_state: GameState | None = None,
    ) -> None: ...

    def show_event(
        self, event: GameEvent, locked_options: set[str] | None = None,
        ai_mode: bool = False,
    ) -> str: ...

    def show_crisis(self, crisis: CrisisEvent, role: Role, ai_mode: bool = False) -> str: ...

    def show_crisis_intro(self, crisis: CrisisEvent) -> None: ...

    def show_people_event(self, event: PeopleEvent) -> None: ...

    def show_phase_summary(self, state: GameState, phase: Phase) -> None: ...

    def show_game_over(self, reason: str, message: str, state: GameState) -> None: ...

    def show_results(
        self,
        state: GameState,
        ceo_score: float,
        gov_score: float,
        ceo_rank: Rank,
        gov_rank: Rank,
        winner: Role | None,
        mode: GameMode,
    ) -> None: ...

    def show_message(self, text: str) -> None: ...

    def confirm_continue(self) -> None: ...

    def show_ai_thinking(self) -> None: ...

    def show_ai_choice(self, choice: str) -> None: ...
