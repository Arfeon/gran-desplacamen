from __future__ import annotations

from game.domain.events.event import Option
from game.domain.model.game_state import GameState


def apply(state: GameState, option: Option) -> GameState:
    state = state.apply_impact(option.impact_self)
    state = state.apply_impact(option.impact_rival)
    return state
