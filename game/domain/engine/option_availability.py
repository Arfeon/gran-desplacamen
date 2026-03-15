from __future__ import annotations

from game.domain.events.event import Option
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState

_ALLOWED_NAMES = {
    "nivel_tech", "cash", "valor_accion", "imagen",
    "riesgo_regulatorio", "moral_interna",
    "aprobacion", "tension_social", "presupuesto",
    "paro_white_collar", "paro_blue_collar", "legitimidad",
}


def is_available(option: Option, state: GameState, role: Role) -> bool:
    if option.requires is None:
        return True

    source = state.corporation if role == Role.CEO else state.government
    namespace = {
        name: getattr(source, name).value
        for name in _ALLOWED_NAMES
        if hasattr(source, name)
    }
    return bool(eval(option.requires, {"__builtins__": {}}, namespace))  # noqa: S307
