from __future__ import annotations

from game.domain.model.corporation_state import CorporationState
from game.domain.model.enums import Rank, Role
from game.domain.model.government_state import GovernmentState


def calculate_ceo_score(corp: CorporationState) -> float:
    score = (
        corp.valor_accion.value * 2
        + corp.nivel_tech.value * 15
        + corp.cash.value / 10
        - corp.riesgo_regulatorio.value * 3
        - max(0.0, 15.0 - corp.imagen.value) * 5
    )
    return round(score, 1)


def calculate_gov_score(gov: GovernmentState) -> float:
    score = (
        gov.aprobacion.value * 2
        + gov.legitimidad.value * 1.5
        + gov.presupuesto.value / 5
        - gov.tension_social.value * 2
        - gov.paro_blue_collar.value * 5
        - gov.paro_white_collar.value * 3
    )
    return round(score, 1)


def rank_from_score(score: float) -> Rank:
    return Rank.from_score(score)


def determine_winner(ceo_score: float, gov_score: float) -> Role | None:
    if ceo_score > gov_score:
        return Role.CEO
    if gov_score > ceo_score:
        return Role.GOVERNMENT
    return None
