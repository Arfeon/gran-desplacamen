from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from game.domain.model.enums import Role
from game.domain.model.game_state import GameState
from game.domain.model.metric import BoundedMetric
from game.presentation.i18n import Strings
from game.presentation.theme import (
    STYLE_CEO,
    STYLE_GOV,
    STYLE_METRIC_CRIT,
    STYLE_METRIC_OK,
    STYLE_METRIC_WARN,
    STYLE_MUTED,
)

_GOV_FIELDS = ["aprobacion", "tension_social", "presupuesto", "paro_white_collar", "paro_blue_collar", "legitimidad"]
_CEO_FIELDS = ["valor_accion", "cash", "imagen", "nivel_tech", "riesgo_regulatorio", "moral_interna"]


_GOV_THRESHOLDS: dict[str, tuple[float | None, float | None]] = {
    "aprobacion": (40, 20),
    "tension_social": (60, 80),
    "presupuesto": (-50, -200),
    "paro_white_collar": (20, 30),
    "paro_blue_collar": (35, 50),
    "legitimidad": (50, 30),
}

_CEO_THRESHOLDS: dict[str, tuple[float | None, float | None]] = {
    "valor_accion": (50, None),
    "cash": (50, 20),
    "imagen": (30, 15),
    "nivel_tech": (None, None),
    "riesgo_regulatorio": (60, 80),
    "moral_interna": (40, 20),
}


def render_dashboard(
    console: Console, state: GameState, role: Role, strings: Strings,
    prev_state: GameState | None = None,
) -> None:
    phase_name = strings[f"phase_{state.current_phase.value}"]
    header = strings["turn_header"].format(
        turn=state.current_turn, phase=state.current_phase.value, phase_name=phase_name,
    )
    console.print(f"\n[{STYLE_MUTED}]{'━' * 62}[/{STYLE_MUTED}]")
    console.print(f"[{STYLE_MUTED}]{header}[/{STYLE_MUTED}]")

    if role == Role.GOVERNMENT:
        role_label = strings["gov_turn"]
        role_style = STYLE_GOV
        objective = strings["gov_objective"]
    else:
        role_label = strings["ceo_turn"]
        role_style = STYLE_CEO
        objective = strings["ceo_objective"]

    console.print(f"[{role_style}]▶ {role_label}[/{role_style}]")
    obj_label = strings.get("objective_label", "Objetivo")
    console.print(f"[dim italic]  {obj_label}: {objective}[/dim italic]")

    fields = _GOV_FIELDS if role == Role.GOVERNMENT else _CEO_FIELDS
    labels = {f: strings[f"lbl_{f}"] for f in fields}
    thresholds = _GOV_THRESHOLDS if role == Role.GOVERNMENT else _CEO_THRESHOLDS
    entity = state.government if role == Role.GOVERNMENT else state.corporation
    prev_entity = None
    if prev_state:
        prev_entity = prev_state.government if role == Role.GOVERNMENT else prev_state.corporation
    title = strings["role_gov"] if role == Role.GOVERNMENT else strings["role_corp"]
    style = STYLE_GOV if role == Role.GOVERNMENT else STYLE_CEO
    invert_set = {"tension_social", "paro_white_collar", "paro_blue_collar", "riesgo_regulatorio"} if role == Role.GOVERNMENT else {"riesgo_regulatorio"}

    _render_role_metrics(console, entity, labels, thresholds, title, style, invert=invert_set, prev_entity=prev_entity)


def _render_role_metrics(
    console: Console,
    entity: object,
    labels: dict[str, str],
    thresholds: dict[str, tuple[float | None, float | None]],
    title: str,
    style: str,
    invert: set[str] | None = None,
    prev_entity: object | None = None,
) -> None:
    invert = invert or set()
    table = Table(show_header=False, box=None, padding=(0, 1))
    table.add_column("Metric", width=22)
    table.add_column("Bar", width=25)
    table.add_column("Value", justify="right", width=12)

    for field_name, label in labels.items():
        metric: BoundedMetric = getattr(entity, field_name)
        warn, crit = thresholds.get(field_name, (None, None))
        bar_style = _metric_style(metric.value, warn, crit, field_name in invert)
        bar = _progress_bar(metric.ratio, width=20)
        cap_tag = " MAX" if metric.value >= metric.max_val else (" MIN" if metric.value <= metric.min_val else "")

        trend = ""
        if prev_entity is not None:
            prev_metric: BoundedMetric = getattr(prev_entity, field_name)
            delta = metric.value - prev_metric.value
            if delta > 0.5:
                trend = " [green]↑[/green]"
            elif delta < -0.5:
                trend = " [red]↓[/red]"

        table.add_row(label, f"[{bar_style}]{bar}[/{bar_style}]", f"{metric.value:.0f}{cap_tag}{trend}")

    console.print(Panel(table, title=f"[{style}]{title}[/{style}]", border_style=style, width=62))


def _metric_style(value: float, warn: float | None, crit: float | None, inverted: bool) -> str:
    if warn is None or crit is None:
        return STYLE_METRIC_OK

    if inverted:
        if value >= crit:
            return STYLE_METRIC_CRIT
        if value >= warn:
            return STYLE_METRIC_WARN
        return STYLE_METRIC_OK
    else:
        if value <= crit:
            return STYLE_METRIC_CRIT
        if value <= warn:
            return STYLE_METRIC_WARN
        return STYLE_METRIC_OK


def _progress_bar(ratio: float, width: int = 20) -> str:
    ratio = max(0.0, min(1.0, ratio))
    filled = int(ratio * width)
    empty = width - filled
    return "█" * filled + "░" * empty
