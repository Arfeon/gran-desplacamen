from __future__ import annotations

import random

from game.domain.events.event import GameEvent
from game.domain.model.enums import Phase, Role
from game.domain.model.game_state import GameState

# Metric ranges for urgency calculation (min, max, danger_direction)
# danger_direction: "high" = danger when value is high, "low" = danger when low
_CEO_METRICS: dict[str, tuple[float, float, str]] = {
    "cash": (-100, 500, "low"),
    "riesgo_regulatorio": (0, 100, "high"),
    "moral_interna": (0, 100, "low"),
    "imagen": (0, 100, "low"),
    "valor_accion": (0, 500, "low"),
}

_GOV_METRICS: dict[str, tuple[float, float, str]] = {
    "tension_social": (0, 100, "high"),
    "aprobacion": (0, 100, "low"),
    "legitimidad": (0, 100, "low"),
    "paro_white_collar": (0, 60, "high"),
    "paro_blue_collar": (0, 80, "high"),
    "presupuesto": (-500, 500, "low"),
}


class EventSelector:
    """Selects events from phase pools with weighted randomization and trigger evaluation."""

    def __init__(self) -> None:
        self._used_ids: set[str] = set()

    def select(
        self,
        pool: list[GameEvent],
        state: GameState,
        role: Role,
    ) -> GameEvent | None:
        candidates = [
            e for e in pool
            if e.id not in self._used_ids and _trigger_met(e, state, role)
        ]
        if not candidates:
            return None

        weights = [_relevance_weight(e, state, role) for e in candidates]
        chosen = random.choices(candidates, weights=weights, k=1)[0]  # noqa: S311
        self._used_ids.add(chosen.id)
        return chosen

    def reset(self) -> None:
        self._used_ids.clear()


def _trigger_met(event: GameEvent, state: GameState, role: Role) -> bool:
    if event.trigger is None:
        return True
    return _evaluate_condition(event.trigger, state, role)


def _relevance_weight(event: GameEvent, state: GameState, role: Role) -> float:
    """Calculate relevance weight for an event based on current game state.

    Events that touch metrics in critical/extreme zones get higher weight,
    creating more contextually relevant and dynamic gameplay.
    """
    metrics = _CEO_METRICS if role == Role.CEO else _GOV_METRICS
    source = state.corporation if role == Role.CEO else state.government

    urgency = 0.0
    touched_metrics: set[str] = set()
    for option in event.options:
        for key in option.impact_self.deltas:
            touched_metrics.add(key)
        for key in option.impact_rival.deltas:
            touched_metrics.add(key)

    for metric_name, (lo, hi, danger) in metrics.items():
        if metric_name not in touched_metrics:
            continue
        attr = getattr(source, metric_name, None)
        if attr is None or not hasattr(attr, "value"):
            continue
        val = attr.value
        span = hi - lo if hi != lo else 1.0
        normalized = (val - lo) / span  # 0.0 to 1.0
        if danger == "high":
            urgency += normalized  # higher value = more urgent
        else:
            urgency += 1.0 - normalized  # lower value = more urgent

    # Base weight 1.0, bonus up to 3.0 for high urgency
    return 1.0 + min(urgency, 3.0)


def _evaluate_condition(expr: str, state: GameState, role: Role) -> bool:
    _ALLOWED = {
        "nivel_tech", "cash", "valor_accion", "imagen",
        "riesgo_regulatorio", "moral_interna",
        "aprobacion", "tension_social", "presupuesto",
        "paro_white_collar", "paro_blue_collar", "legitimidad",
    }

    source = state.corporation if role == Role.CEO else state.government
    namespace = {
        name: getattr(source, name).value
        for name in _ALLOWED
        if hasattr(source, name)
    }
    try:
        return bool(eval(expr, {"__builtins__": {}}, namespace))  # noqa: S307
    except Exception:
        return False
