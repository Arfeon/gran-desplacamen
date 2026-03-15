from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent
from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import GameMode, Phase, Rank, Role
from game.domain.model.game_state import GameState
from game.presentation.components.crisis_screen import render_crisis
from game.presentation.components.dashboard import render_dashboard
from game.presentation.components.event_panel import render_event
from game.presentation.components.impact_summary import render_impact_summary
from game.presentation.components.phase_summary import render_phase_summary
from game.presentation.components.results_screen import render_game_over, render_results
from game.presentation.i18n import Strings, get_strings
from game.presentation.input_handler import read_choice, read_enter
from game.presentation.theme import STYLE_CEO, STYLE_GOV, STYLE_PEOPLE, STYLE_TITLE


class RichPresenter:
    def __init__(self) -> None:
        self._console = Console(width=80)
        self._s: Strings = get_strings("es")
        self._prev_state: GameState | None = None

    def show_language_selector(self) -> str:
        self._console.clear()
        self._console.print(Panel(
            "\n  [bold]1[/bold] · Castellano\n"
            "  [bold]2[/bold] · Català\n",
            title=f"[{STYLE_TITLE}]{self._s['lang_title']}[/{STYLE_TITLE}]",
            border_style="white",
            width=62,
        ))
        while True:
            raw = self._console.input(f"\n[bold]{self._s['lang_prompt']}:[/bold] ").strip()
            if raw == "1":
                self._s = get_strings("es")
                return "es"
            if raw == "2":
                self._s = get_strings("ca")
                return "ca"
            self._console.print(f"[red]{self._s['lang_invalid']}[/red]")

    def show_title_screen(self) -> None:
        self._console.clear()
        title = Text(justify="center")
        title.append("\n\n")
        title.append(self._s["title_line1"] + "\n", style="bold cyan")
        title.append(self._s["title_line2"] + "\n\n", style="bold cyan on dark_blue")
        title.append("━" * 40 + "\n\n", style="dim cyan")
        title.append(self._s["title_sub1"] + "\n", style="italic")
        title.append(self._s["title_sub2"] + "\n\n", style="italic dim")

        self._console.print(Panel(
            title,
            border_style="cyan",
            width=62,
            padding=(1, 2),
        ))
        read_enter(self._console, self._s["press_enter_start"])

    def show_intro(self) -> None:
        s = self._s
        self._console.clear()
        self._console.print(Panel(
            f"[bold]{s['intro_what']}[/bold]\n\n"
            f"{s['intro_body']}\n\n"
            f"[bold cyan]{s['intro_ceo']}[/bold cyan]\n"
            f"[bold yellow]{s['intro_gov']}[/bold yellow]\n\n"
            f"[dim]─── {s['intro_structure']} ───[/dim]\n\n"
            f"  • {s['intro_turns']}\n"
            f"    Fase 1 [magenta]{s['intro_phase1']}[/magenta] (T1-T4)\n"
            f"    Fase 2 [magenta]{s['intro_phase2']}[/magenta] (T5-T8)\n"
            f"    Fase 3 [magenta]{s['intro_phase3']}[/magenta] (T9-T12)\n\n"
            f"  • {s['intro_decision']}\n\n"
            f"  • {s['intro_crisis']}\n",
            title=f"[{STYLE_TITLE}]{s['intro_title']}[/{STYLE_TITLE}]",
            border_style="white",
            width=62,
        ))
        read_enter(self._console, strings=self._s)

        self._console.clear()
        self._console.print(Panel(
            f"[bold red]{s['gameover_header']}[/bold red]\n\n"
            f"{s['gameover_desc']}\n\n"
            f"  [yellow]{s['gameover_gov']}[/yellow]\n"
            f"    • {s['gameover_revolution']}\n"
            f"    • {s['gameover_coup']}\n\n"
            f"  [cyan]{s['gameover_ceo']}[/cyan]\n"
            f"    • {s['gameover_bankrupt']}\n"
            f"    • {s['gameover_intervention']}\n\n"
            f"[dim]─── {s['how_to_win']} ───[/dim]\n\n"
            f"  {s['win_survive']}\n\n"
            f"  [cyan]{s['win_ceo']}[/cyan]\n\n"
            f"  [yellow]{s['win_gov']}[/yellow]\n\n"
            f"  {s['win_rank']}\n"
            f"  {s['win_dual']}\n",
            title=f"[{STYLE_TITLE}]{s['conditions_title']}[/{STYLE_TITLE}]",
            border_style="red",
            width=62,
        ))
        read_enter(self._console, strings=self._s)

    def show_main_menu(self) -> tuple[GameMode, Role | None]:
        s = self._s
        self._console.clear()
        self._console.print(Panel(
            f"[bold]{s['menu_select']}[/bold]\n\n"
            f"  [bold]1[/bold] · {s['menu_dual']}\n"
            f"  [bold]2[/bold] · {s['menu_solo_ceo']}\n"
            f"  [bold]3[/bold] · {s['menu_solo_gov']}\n"
            f"  [bold]4[/bold] · {s['menu_ai_ceo']}\n"
            f"  [bold]5[/bold] · {s['menu_ai_gov']}\n",
            title=f"[{STYLE_TITLE}]{s['menu_title']}[/{STYLE_TITLE}]",
            border_style="white",
            width=62,
        ))

        while True:
            raw = self._console.input(f"[bold]{s['menu_prompt']}:[/bold] ").strip()
            if raw == "1":
                return GameMode.DUAL, None
            if raw == "2":
                return GameMode.SOLO, Role.CEO
            if raw == "3":
                return GameMode.SOLO, Role.GOVERNMENT
            if raw == "4":
                return GameMode.AI_LOCAL, Role.CEO
            if raw == "5":
                return GameMode.AI_LOCAL, Role.GOVERNMENT
            self._console.print(f"[red]{s['menu_invalid']}[/red]")

    def show_dashboard(self, state: GameState, role: Role) -> None:
        self._console.print()
        render_dashboard(self._console, state, role, self._s, prev_state=self._prev_state)
        self._prev_state = state

    def show_impact_summary(
        self, before: GameState, after: GameState, role: Role,
        narration: str | None = None, mid_state: GameState | None = None,
    ) -> None:
        render_impact_summary(self._console, before, after, role, narration or "", strings=self._s, mid_state=mid_state)
        read_enter(self._console, strings=self._s)

    def show_event(
        self, event: GameEvent, locked_options: set[str] | None = None,
        ai_mode: bool = False,
    ) -> str:
        locked = locked_options or set()
        render_event(self._console, event, locked_options=locked, strings=self._s)

        if ai_mode:
            return ""  # AI will choose externally

        valid = {
            o.id.upper()
            for o in event.options
            if o.id.upper() not in locked
        }
        return read_choice(self._console, valid_choices=valid, strings=self._s)

    def show_crisis(self, crisis: CrisisEvent, role: Role, ai_mode: bool = False) -> str:
        render_crisis(self._console, crisis, role, self._s)
        if ai_mode:
            return ""
        options = crisis.options_ceo if role == Role.CEO else crisis.options_gov
        valid = {o.id.upper() for o in options}
        return read_choice(self._console, valid_choices=valid, strings=self._s)

    def show_crisis_intro(self, crisis: CrisisEvent) -> None:
        self._console.print()
        crisis_title = self._s.get("crisis_prefix", "⚡ CRISIS")
        self._console.print(Panel(
            f"\n[bold red]{crisis_title}: {crisis.title}[/bold red]\n\n"
            f"[italic]{crisis.context}[/italic]\n",
            border_style="red",
            width=62,
        ))
        read_enter(self._console, strings=self._s)

    def show_people_event(self, event: PeopleEvent) -> None:
        self._console.print()
        self._console.print(Panel(
            f"[italic]{event.narration}[/italic]",
            title=f"[{STYLE_PEOPLE}]\U0001f4e2 {self._s['people_prefix']} · {event.title}[/{STYLE_PEOPLE}]",
            border_style=STYLE_PEOPLE,
            width=62,
            padding=(1, 2),
        ))
        read_enter(self._console, strings=self._s)

    def show_phase_summary(self, state: GameState, phase: Phase) -> None:
        self._console.print()
        render_phase_summary(self._console, state, phase, self._s)
        read_enter(self._console, strings=self._s)

    def show_game_over(self, reason: str, message: str, state: GameState) -> None:
        self._console.print()
        resolved_reason = self._s.get(reason, reason)
        resolved_message = self._s.get(message, message)
        render_game_over(self._console, resolved_reason, resolved_message, state)
        read_enter(self._console, strings=self._s)

    def show_results(
        self,
        state: GameState,
        ceo_score: float,
        gov_score: float,
        ceo_rank: Rank,
        gov_rank: Rank,
        winner: Role | None,
        mode: GameMode,
    ) -> None:
        self._console.print()
        render_results(
            self._console, state, ceo_score, gov_score,
            ceo_rank, gov_rank, winner, mode, strings=self._s,
        )
        read_enter(self._console, self._s["press_enter_exit"])

    def show_message(self, text: str) -> None:
        self._console.print(f"\n  {text}")

    def confirm_continue(self) -> None:
        read_enter(self._console, strings=self._s)

    def show_ai_setup(self) -> tuple[str, str]:
        """Show AI backend/model config screen. Returns (backend, model)."""
        s = self._s
        self._console.clear()
        self._console.print(Panel(
            f"[bold]{s['ai_backend_select']}[/bold]\n\n"
            f"  [bold]1[/bold] · {s['ai_backend_ollama']}\n"
            f"  [bold]2[/bold] · {s['ai_backend_openai']}\n",
            title=f"[{STYLE_TITLE}]{s['ai_backend_title']}[/{STYLE_TITLE}]",
            border_style="magenta",
            width=62,
        ))

        while True:
            raw = self._console.input(f"[bold]{s['ai_backend_prompt']}:[/bold] ").strip()
            if raw in ("1", "2"):
                backend = "ollama" if raw == "1" else "openai"
                break
            self._console.print(f"[red]{s['menu_invalid']}[/red]")

        model = self._console.input(f"\n[bold]{s['ai_model_prompt']}[/bold] ").strip()
        if not model:
            model = "llama3" if backend == "ollama" else "local-model"

        self._console.print(f"\n  {s['ai_connecting'].format(backend=backend, model=model)}")
        return backend, model

    def show_ai_connection_result(self, success: bool, error: str = "") -> bool:
        """Show connection test result. Returns True to proceed, False to abort."""
        s = self._s
        if success:
            self._console.print(f"  {s['ai_connection_ok']}")
            read_enter(self._console, strings=self._s)
            return True

        self._console.print(f"  {s['ai_connection_fail'].format(error=error)}")
        while True:
            raw = self._console.input(f"  [bold]{s['ai_continue_prompt']}:[/bold] ").strip().lower()
            if raw in ("s", "y", "si", "sí"):
                return True
            if raw in ("n", "no"):
                return False

    def show_ai_thinking(self) -> None:
        self._console.print(f"\n  {self._s['ai_thinking']}")

    def show_ai_choice(self, choice: str) -> None:
        self._console.print(f"  {self._s['ai_chose'].format(choice=choice)}")
        read_enter(self._console, strings=self._s)
