from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from game.domain.events.crisis_event import CrisisEvent
from game.domain.model.enums import Role
from game.presentation.i18n import Strings
from game.presentation.theme import STYLE_CEO, STYLE_CRISIS, STYLE_GOV


def render_crisis(console: Console, crisis: CrisisEvent, role: Role, strings: Strings) -> None:
    role_label = strings["role_ceo"] if role == Role.CEO else strings["role_gov"]
    role_style = STYLE_CEO if role == Role.CEO else STYLE_GOV
    options = crisis.options_ceo if role == Role.CEO else crisis.options_gov

    body = Text()
    body.append(strings["crisis_response_turn"].format(role=role_label) + "\n\n", style="bold")

    for option in options:
        body.append(f"  [{option.id}] ", style="bold")
        body.append(f"{option.text}\n")

    console.print(Panel(
        body,
        title=f"[{STYLE_CRISIS}]⚡ CRISIS · {crisis.title}[/{STYLE_CRISIS}]",
        subtitle=f"[{role_style}]{role_label}[/{role_style}]",
        border_style=STYLE_CRISIS,
        width=62,
    ))
