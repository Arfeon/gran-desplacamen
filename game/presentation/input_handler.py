from __future__ import annotations

from rich.console import Console

from game.presentation.i18n import Strings

_DEFAULT_CHOICES = {"A", "B", "C"}


def read_choice(
    console: Console,
    prompt: str | None = None,
    valid_choices: set[str] | None = None,
    strings: Strings | None = None,
) -> str:
    choices = valid_choices or _DEFAULT_CHOICES
    label = "/".join(sorted(choices))
    if prompt:
        prompt_text = prompt
    elif strings:
        prompt_text = strings["choose_prompt"].format(label=label)
    else:
        prompt_text = f"Elige [{label}]"
    while True:
        raw = console.input(f"\n[bold]{prompt_text}:[/bold] ").strip().upper()
        if raw in choices:
            return raw
        if strings:
            console.print(f"[red]{strings['invalid_choice'].format(label=label)}[/red]")
        else:
            console.print(f"[red]Opción no válida. Introduce {label}.[/red]")


def read_enter(console: Console, prompt: str | None = None, strings: Strings | None = None) -> None:
    if prompt:
        text = prompt
    elif strings:
        text = strings["press_enter"]
    else:
        text = "Pulsa ENTER para continuar"
    console.input(f"\n[dim]{text}[/dim]")
