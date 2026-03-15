from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from collections.abc import Callable

from game.domain.events.adaptive_event import AdaptiveEvent
from game.domain.events.conditional_crisis import ConditionalCrisis
from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent, Option
from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import Phase, Role
from game.domain.model.game_state import GameState
from game.domain.model.impact import Impact

_ROLE_MAP = {"ceo": Role.CEO, "government": Role.GOVERNMENT}


class JsonEventRepository:
    def __init__(self, data_dir: Path, lang: str = "es") -> None:
        self._events: dict[tuple[int, Role], GameEvent] = {}
        self._pools: dict[tuple[Phase, Role], list[GameEvent]] = defaultdict(list)
        self._crisis_events: list[CrisisEvent] = []
        self._conditional_crises: list[ConditionalCrisis] = []
        self._adaptive_ceo: list[AdaptiveEvent] = []
        self._adaptive_gov: list[AdaptiveEvent] = []
        self._people_events: list[PeopleEvent] = []

        src = data_dir / lang if lang != "es" and (data_dir / lang).exists() else data_dir

        self._load_role_events(src / "ceo_events.json", Role.CEO)
        self._load_role_events(src / "government_events.json", Role.GOVERNMENT)
        self._load_crisis_events(src / "crisis_events.json")
        self._load_conditional_crises(src / "conditional_crises.json")
        self._load_adaptive_events(src / "adaptive_events.json")
        self._load_people_events(src / "people_events.json")

    def get_event(self, turn: int, role: Role) -> GameEvent:
        return self._events[(turn, role)]

    def get_event_pool(self, phase: Phase, role: Role) -> list[GameEvent]:
        return list(self._pools.get((phase, role), []))

    def get_crisis_events(self) -> list[CrisisEvent]:
        return list(self._crisis_events)

    def get_conditional_crises(self) -> list[ConditionalCrisis]:
        return list(self._conditional_crises)

    def get_adaptive_events(self, role: Role) -> list[AdaptiveEvent]:
        if role == Role.CEO:
            return list(self._adaptive_ceo)
        return list(self._adaptive_gov)

    def get_people_events(self) -> list[PeopleEvent]:
        return list(self._people_events)

    def _load_role_events(self, path: Path, role: Role) -> None:
        raw_events = json.loads(path.read_text(encoding="utf-8"))
        for raw in raw_events:
            event = _parse_game_event(raw, role)
            if event.turn is not None:
                self._events[(event.turn, role)] = event
            else:
                self._pools[(event.phase, role)].append(event)

    def _load_crisis_events(self, path: Path) -> None:
        raw_events = json.loads(path.read_text(encoding="utf-8"))
        for raw in raw_events:
            self._crisis_events.append(_parse_crisis_event(raw))

    def _load_conditional_crises(self, path: Path) -> None:
        if not path.exists():
            return
        raw_events = json.loads(path.read_text(encoding="utf-8"))
        for raw in raw_events:
            self._conditional_crises.append(_parse_conditional_crisis(raw))

    def _load_adaptive_events(self, path: Path) -> None:
        raw = json.loads(path.read_text(encoding="utf-8"))
        for entry in raw.get("ceo", []):
            self._adaptive_ceo.append(_parse_adaptive_event(entry, Role.CEO))
        for entry in raw.get("gov", []):
            self._adaptive_gov.append(_parse_adaptive_event(entry, Role.GOVERNMENT))

    def _load_people_events(self, path: Path) -> None:
        raw_events = json.loads(path.read_text(encoding="utf-8"))
        for raw in raw_events:
            self._people_events.append(_parse_people_event(raw))


def _parse_option(raw: dict, owner_role: Role) -> Option:
    rival_role = Role.GOVERNMENT if owner_role == Role.CEO else Role.CEO
    return Option(
        id=raw["id"],
        text=raw["text"],
        impact_self=Impact(target_role=owner_role, deltas=raw.get("impact_self", {})),
        impact_rival=Impact(target_role=rival_role, deltas=raw.get("impact_rival", {})),
        requires=raw.get("requires"),
        narration=raw.get("narration"),
    )


def _parse_game_event(raw: dict, role: Role) -> GameEvent:
    return GameEvent(
        id=raw["id"],
        phase=Phase(raw["phase"]),
        role=role,
        title=raw["title"],
        context=raw["context"],
        options=tuple(_parse_option(o, role) for o in raw["options"]),
        turn=raw.get("turn"),
        trigger=raw.get("trigger"),
    )


def _parse_crisis_event(raw: dict) -> CrisisEvent:
    return CrisisEvent(
        id=raw["id"],
        title=raw["title"],
        context=raw.get("context", ""),
        base_impact_ceo=Impact(
            target_role=Role.CEO, deltas=raw.get("base_impact_ceo", {})
        ),
        base_impact_gov=Impact(
            target_role=Role.GOVERNMENT, deltas=raw.get("base_impact_gov", {})
        ),
        options_ceo=tuple(_parse_option(o, Role.CEO) for o in raw.get("options_ceo", [])),
        options_gov=tuple(
            _parse_option(o, Role.GOVERNMENT) for o in raw.get("options_gov", [])
        ),
    )


def _parse_conditional_crisis(raw: dict) -> ConditionalCrisis:
    crisis = _parse_crisis_event(raw)
    trigger_fn = _build_global_condition(raw["trigger"])
    return ConditionalCrisis(
        crisis=crisis,
        trigger=trigger_fn,
        min_turn=raw.get("min_turn", 3),
    )


def _parse_adaptive_event(raw: dict, role: Role) -> AdaptiveEvent:
    condition_fn = _build_condition(raw["condition"], role)
    event = _parse_game_event(raw["event"], role)
    return AdaptiveEvent(condition=condition_fn, event=event)


def _build_condition(expr: str, role: Role) -> Callable[[GameState], bool]:
    _ALLOWED_NAMES = {
        "nivel_tech", "cash", "valor_accion", "imagen",
        "riesgo_regulatorio", "moral_interna",
        "aprobacion", "tension_social", "presupuesto",
        "paro_white_collar", "paro_blue_collar", "legitimidad",
    }

    tokens = expr.replace(">=", " >= ").replace("<=", " <= ").replace("==", " == ")
    tokens = tokens.replace(">", " > ").replace("<", " < ").replace("and", " and ")
    for word in tokens.split():
        if word.isidentifier() and word not in ("and", "or", "not"):
            if word not in _ALLOWED_NAMES:
                raise ValueError(f"Unknown metric in condition: {word!r}")

    def condition(state: GameState) -> bool:
        if role == Role.CEO:
            source = state.corporation
        else:
            source = state.government
        namespace = {
            name: getattr(source, name).value
            for name in _ALLOWED_NAMES
            if hasattr(source, name)
        }
        return bool(eval(expr, {"__builtins__": {}}, namespace))  # noqa: S307

    return condition


def _build_global_condition(expr: str) -> Callable[[GameState], bool]:
    """Build a condition that can reference metrics from BOTH CEO and GOV."""
    _ALL_NAMES = {
        "nivel_tech", "cash", "valor_accion", "imagen",
        "riesgo_regulatorio", "moral_interna",
        "aprobacion", "tension_social", "presupuesto",
        "paro_white_collar", "paro_blue_collar", "legitimidad",
    }

    def condition(state: GameState) -> bool:
        namespace: dict[str, float] = {}
        for name in _ALL_NAMES:
            if hasattr(state.corporation, name):
                namespace[name] = getattr(state.corporation, name).value
            if hasattr(state.government, name):
                namespace[name] = getattr(state.government, name).value
        return bool(eval(expr, {"__builtins__": {}}, namespace))  # noqa: S307

    return condition


def _parse_people_event(raw: dict) -> PeopleEvent:
    return PeopleEvent(
        id=raw["id"],
        phase=Phase(raw["phase"]),
        trigger=raw["trigger"],
        title=raw["title"],
        narration=raw["narration"],
        impact_ceo=Impact(target_role=Role.CEO, deltas=raw.get("impact_ceo", {})),
        impact_gov=Impact(target_role=Role.GOVERNMENT, deltas=raw.get("impact_gov", {})),
    )
