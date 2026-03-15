from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from game.domain.events.event import GameEvent, Option
from game.domain.model.enums import Role
from game.presentation.i18n import Strings
from game.presentation.theme import STYLE_CEO, STYLE_GOV

_REQUIRES_FIELDS = [
    "imagen", "nivel_tech", "moral_interna", "valor_accion",
    "aprobacion", "legitimidad", "presupuesto", "cash",
]


def render_event(
    console: Console, event: GameEvent, locked_options: set[str] | None = None,
    strings: Strings | None = None,
) -> None:
    locked = locked_options or set()
    role_style = STYLE_CEO if event.role == Role.CEO else STYLE_GOV
    role_label = strings["role_ceo"] if strings and event.role == Role.CEO else (strings["role_gov"] if strings else ("CEO" if event.role == Role.CEO else "GOBIERNO"))

    context_text = Text(f"\n{event.context}\n", style="italic")

    options_text = Text()
    for option in event.options:
        is_locked = option.id.upper() in locked
        if is_locked:
            options_text.append(f"\n  [{option.id}] ", style="dim strikethrough")
            options_text.append(option.text, style="dim strikethrough")
            req_label = _humanize_requires(option.requires, strings) if option.requires else ""
            lock_icon = strings["locked_icon"] if strings else "🔒"
            req_word = strings["requires_label"] if strings else "Requiere"
            options_text.append(f"\n        {lock_icon} {req_word}: {req_label}", style="red dim")
        else:
            options_text.append(f"\n  [{option.id}] ", style="bold")
            options_text.append(option.text)

        _append_hints(options_text, option, is_locked, strings)

    combined = Text()
    combined.append_text(context_text)
    combined.append_text(options_text)
    combined.append("\n")

    console.print(Panel(
        combined,
        title=f"[{role_style}]{role_label} · {event.title}[/{role_style}]",
        border_style=role_style,
        width=62,
    ))


def _append_hints(text: Text, option: Option, dimmed: bool, strings: Strings | None = None) -> None:
    self_hints = _arrows(option.impact_self.deltas, strings)
    rival_hints = _arrows(option.impact_rival.deltas, strings)
    dim = "dim " if dimmed else ""

    if self_hints:
        text.append("\n        ", style=dim.strip())
        for arrow, name, color in self_hints:
            text.append(f"{arrow}{name} ", style=f"{dim}{color}".strip())

    if rival_hints:
        rival_word = strings["rival_label"] if strings else "Rival"
        text.append(f"\n        ⚠ {rival_word}: ", style=f"{dim}dim".strip())
        for arrow, name, color in rival_hints:
            text.append(f"{arrow}{name} ", style=f"{dim}{color}".strip())


def _arrows(deltas: dict[str, float], strings: Strings | None = None) -> list[tuple[str, str, str]]:
    result = []
    for metric, value in deltas.items():
        if abs(value) < 0.1:
            continue
        name = strings.get(f"short_{metric}", metric) if strings else metric
        result.append(("↑" if value > 0 else "↓", name, "green" if value > 0 else "red"))
    return result


def _humanize_requires(expr: str, strings: Strings | None = None) -> str:
    result = expr
    for key in _REQUIRES_FIELDS:
        label = strings.get(f"short_{key}", key) if strings else key
        result = result.replace(key, label)
    return result.replace(">=", "≥").replace("<=", "≤")
