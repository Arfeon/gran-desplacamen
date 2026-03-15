from __future__ import annotations

from dataclasses import dataclass

from game.domain.model.enums import Role
from game.domain.model.game_state import GameState


@dataclass(frozen=True, slots=True)
class GameOverResult:
    reason: str
    loser_message: str
    affected_role: Role


def evaluate(state: GameState) -> GameOverResult | None:
    gov = state.government
    corp = state.corporation

    if gov.tension_social.value >= 100:
        return GameOverResult(
            reason="gameover_revolution",
            loser_message="gameover_revolution_msg",
            affected_role=Role.GOVERNMENT,
        )

    if gov.aprobacion.value <= 0:
        return GameOverResult(
            reason="gameover_coup",
            loser_message="gameover_coup_msg",
            affected_role=Role.GOVERNMENT,
        )

    if corp.cash.value <= -100:
        return GameOverResult(
            reason="gameover_bankruptcy",
            loser_message="gameover_bankruptcy_msg",
            affected_role=Role.CEO,
        )

    if corp.riesgo_regulatorio.value >= 100:
        return GameOverResult(
            reason="gameover_intervention",
            loser_message="gameover_intervention_msg",
            affected_role=Role.CEO,
        )

    return None
