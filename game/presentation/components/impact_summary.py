from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from game.domain.model.enums import Role
from game.domain.model.game_state import GameState
from game.domain.model.metric import BoundedMetric
from game.presentation.i18n import Strings
from game.presentation.theme import STYLE_CEO, STYLE_GOV

_GOV_FIELDS = ["aprobacion", "tension_social", "presupuesto", "paro_white_collar", "paro_blue_collar", "legitimidad"]
_CEO_FIELDS = ["valor_accion", "cash", "imagen", "nivel_tech", "riesgo_regulatorio", "moral_interna"]


def render_impact_summary(
    console: Console, before: GameState, after: GameState, role: Role,
    narration: str = "", strings: Strings | None = None, mid_state: GameState | None = None,
) -> None:
    body = Text()

    if narration:
        body.append(f"\n  {narration}\n", style="italic")

    gov_labels = {f: strings.get(f"short_{f}", f) for f in _GOV_FIELDS} if strings else {f: f for f in _GOV_FIELDS}
    ceo_labels = {f: strings.get(f"short_{f}", f) for f in _CEO_FIELDS} if strings else {f: f for f in _CEO_FIELDS}
    your_lbl = strings["your_metrics"] if strings else "TUS MÉTRICAS"
    rival_gov_lbl = strings["rival_gov"] if strings else "RIVAL (Gobierno)"
    rival_ceo_lbl = strings["rival_ceo"] if strings else "RIVAL (CEO)"
    title_text = strings["consequences"] if strings else "Consecuencias"

    no_change = strings["no_changes"] if strings else "Sin cambios"

    # Show choice deltas (before → mid) or full deltas (before → after)
    display_after = mid_state if mid_state else after

    if role == Role.CEO:
        _add_deltas(body, before.corporation, display_after.corporation, ceo_labels, your_lbl, STYLE_CEO, no_change)
        _add_deltas(body, before.government, display_after.government, gov_labels, rival_gov_lbl, STYLE_GOV, no_change)
    else:
        _add_deltas(body, before.government, display_after.government, gov_labels, your_lbl, STYLE_GOV, no_change)
        _add_deltas(body, before.corporation, display_after.corporation, ceo_labels, rival_ceo_lbl, STYLE_CEO, no_change)

    # Show displacement engine effects when mid_state is available
    if mid_state:
        engine_lbl = strings.get("engine_effects", "⚙ EFECTOS SISTÉMICOS") if strings else "⚙ EFECTOS SISTÉMICOS"
        _add_engine_deltas(body, mid_state, after, gov_labels, ceo_labels, engine_lbl)

    console.print(Panel(
        body,
        title=f"[bold]{title_text}[/bold]",
        border_style="dim",
        width=62,
    ))


def _add_deltas(
    body: Text,
    before_entity: object,
    after_entity: object,
    labels: dict[str, str],
    section_title: str,
    style: str,
    no_changes_label: str = "Sin cambios",
) -> None:
    body.append(f"\n  {section_title}\n", style=style)
    any_change = False

    for field_name, label in labels.items():
        old: BoundedMetric = getattr(before_entity, field_name)
        new: BoundedMetric = getattr(after_entity, field_name)
        delta = new.value - old.value

        if abs(delta) < 0.1:
            continue

        any_change = True
        sign = "+" if delta > 0 else ""
        color = "green" if delta > 0 else "red"

        body.append(f"    {label:<16}", style="dim")
        body.append(f"{old.value:>6.0f}", style="dim")
        body.append(" → ")
        body.append(f"{new.value:<6.0f}", style="bold")
        body.append(f"  ({sign}{delta:.0f})\n", style=color)

    if not any_change:
        body.append(f"    {no_changes_label}\n", style="dim")


def _add_engine_deltas(
    body: Text,
    mid: GameState,
    after: GameState,
    gov_labels: dict[str, str],
    ceo_labels: dict[str, str],
    section_title: str,
) -> None:
    changes: list[str] = []

    for field_name, label in gov_labels.items():
        old_m: BoundedMetric = getattr(mid.government, field_name)
        new_m: BoundedMetric = getattr(after.government, field_name)
        delta = new_m.value - old_m.value
        if abs(delta) >= 0.5:
            sign = "+" if delta > 0 else ""
            color = "green" if delta > 0 else "red"
            changes.append((f"GOV.{label}", sign, delta, color))

    for field_name, label in ceo_labels.items():
        old_m: BoundedMetric = getattr(mid.corporation, field_name)
        new_m: BoundedMetric = getattr(after.corporation, field_name)
        delta = new_m.value - old_m.value
        if abs(delta) >= 0.5:
            sign = "+" if delta > 0 else ""
            color = "green" if delta > 0 else "red"
            changes.append((f"CEO.{label}", sign, delta, color))

    if changes:
        body.append(f"\n  {section_title}\n", style="dim italic")
        for label, sign, delta, color in changes:
            body.append(f"    {label:<20}", style="dim")
            body.append(f"({sign}{delta:.0f})\n", style=color)
