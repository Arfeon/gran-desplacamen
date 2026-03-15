from __future__ import annotations

from dataclasses import dataclass, field

from game.domain.model.corporation_state import CorporationState
from game.domain.model.enums import Phase, Role
from game.domain.model.government_state import GovernmentState
from game.domain.model.impact import Impact


@dataclass(frozen=True, slots=True)
class GameState:
    government: GovernmentState
    corporation: CorporationState
    current_turn: int = 1
    game_over_reason: str | None = None
    decision_log: tuple[str, ...] = field(default_factory=tuple)
    consecutive_b_ceo: int = 0
    consecutive_b_gov: int = 0
    crisis_fired_ids: frozenset[str] = field(default_factory=frozenset)

    @staticmethod
    def initial() -> GameState:
        return GameState(
            government=GovernmentState.initial(),
            corporation=CorporationState.initial(),
        )

    @property
    def current_phase(self) -> Phase:
        return Phase.from_turn(self.current_turn)

    @property
    def active_role(self) -> Role:
        return Role.CEO if self.current_turn % 2 == 1 else Role.GOVERNMENT

    @property
    def is_finished(self) -> bool:
        return self.game_over_reason is not None or self.current_turn > 12

    def apply_impact(self, impact: Impact) -> GameState:
        if impact.target_role == Role.GOVERNMENT:
            return GameState(
                government=self.government.apply_deltas(impact.deltas),
                corporation=self.corporation,
                current_turn=self.current_turn,
                game_over_reason=self.game_over_reason,
                decision_log=self.decision_log,
                consecutive_b_ceo=self.consecutive_b_ceo,
                consecutive_b_gov=self.consecutive_b_gov,
                crisis_fired_ids=self.crisis_fired_ids,
            )
        return GameState(
            government=self.government,
            corporation=self.corporation.apply_deltas(impact.deltas),
            current_turn=self.current_turn,
            game_over_reason=self.game_over_reason,
            decision_log=self.decision_log,
            consecutive_b_ceo=self.consecutive_b_ceo,
            consecutive_b_gov=self.consecutive_b_gov,
            crisis_fired_ids=self.crisis_fired_ids,
        )

    def with_game_over(self, reason: str) -> GameState:
        return GameState(
            government=self.government,
            corporation=self.corporation,
            current_turn=self.current_turn,
            game_over_reason=reason,
            decision_log=self.decision_log,
            consecutive_b_ceo=self.consecutive_b_ceo,
            consecutive_b_gov=self.consecutive_b_gov,
            crisis_fired_ids=self.crisis_fired_ids,
        )

    def advance_turn(self) -> GameState:
        return GameState(
            government=self.government,
            corporation=self.corporation,
            current_turn=self.current_turn + 1,
            game_over_reason=self.game_over_reason,
            decision_log=self.decision_log,
            consecutive_b_ceo=self.consecutive_b_ceo,
            consecutive_b_gov=self.consecutive_b_gov,
            crisis_fired_ids=self.crisis_fired_ids,
        )

    def log_decision(self, entry: str) -> GameState:
        return GameState(
            government=self.government,
            corporation=self.corporation,
            current_turn=self.current_turn,
            game_over_reason=self.game_over_reason,
            decision_log=(*self.decision_log, entry),
            consecutive_b_ceo=self.consecutive_b_ceo,
            consecutive_b_gov=self.consecutive_b_gov,
            crisis_fired_ids=self.crisis_fired_ids,
        )

    def record_choice(self, role: Role, choice: str) -> GameState:
        """Update consecutive-B counters based on the choice made."""
        is_b = choice.upper() == "B"
        if role == Role.CEO:
            new_ceo = (self.consecutive_b_ceo + 1) if is_b else 0
            new_gov = self.consecutive_b_gov
        else:
            new_ceo = self.consecutive_b_ceo
            new_gov = (self.consecutive_b_gov + 1) if is_b else 0
        return GameState(
            government=self.government,
            corporation=self.corporation,
            current_turn=self.current_turn,
            game_over_reason=self.game_over_reason,
            decision_log=self.decision_log,
            consecutive_b_ceo=new_ceo,
            consecutive_b_gov=new_gov,
            crisis_fired_ids=self.crisis_fired_ids,
        )

    def mark_crisis_fired(self, crisis_id: str) -> GameState:
        return GameState(
            government=self.government,
            corporation=self.corporation,
            current_turn=self.current_turn,
            game_over_reason=self.game_over_reason,
            decision_log=self.decision_log,
            consecutive_b_ceo=self.consecutive_b_ceo,
            consecutive_b_gov=self.consecutive_b_gov,
            crisis_fired_ids=self.crisis_fired_ids | {crisis_id},
        )
