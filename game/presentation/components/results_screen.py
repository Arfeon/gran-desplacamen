from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from game.domain.model.enums import GameMode, Rank, Role
from game.domain.model.game_state import GameState
from game.presentation.i18n import Strings
from game.presentation.theme import STYLE_CEO, STYLE_GOV, STYLE_TITLE


_GAME_OVER_ART = """
 ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗
██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗
██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
"""


def render_game_over(console: Console, reason: str, message: str, state: GameState) -> None:
    body = Text()
    body.append(_GAME_OVER_ART, style="red bold")
    body.append(f"\n{reason}\n", style="red bold")
    body.append(f"\n«{message}»\n", style="italic dim")

    console.print(Panel(body, border_style="red", width=78))


def render_results(
    console: Console,
    state: GameState,
    ceo_score: float,
    gov_score: float,
    ceo_rank: Rank,
    gov_rank: Rank,
    winner: Role | None,
    mode: GameMode,
    strings: Strings | None = None,
) -> None:
    col_gov = strings["role_gov"] if strings else "Gobierno"
    results_title = strings["results_title"] if strings else "RESULTADOS FINALES"
    row_score = strings["row_score"] if strings else "Puntuación"
    row_rank = strings["row_rank"] if strings else "Rango"
    row_title = strings["row_title_rank"] if strings else "Título"

    table = Table(show_header=True, header_style="bold", width=56)
    table.add_column("", width=20)
    table.add_column("CEO", justify="center", style=STYLE_CEO, width=15)
    table.add_column(col_gov, justify="center", style=STYLE_GOV, width=15)

    table.add_row(row_score, f"{ceo_score:.1f}", f"{gov_score:.1f}")
    table.add_row(row_rank, ceo_rank.name, gov_rank.name)

    ceo_title = strings.get(f"rank_{ceo_rank.name}", ceo_rank.value) if strings else ceo_rank.value
    gov_title = strings.get(f"rank_{gov_rank.name}", gov_rank.value) if strings else gov_rank.value
    table.add_row(row_title, ceo_title, gov_title)

    console.print(Panel(table, title=f"[{STYLE_TITLE}]{results_title}[/{STYLE_TITLE}]",
                        border_style="white", width=62))

    if mode == GameMode.DUAL and winner:
        label = strings["role_ceo"] if strings and winner == Role.CEO else (strings["role_gov"] if strings else ("CEO" if winner == Role.CEO else "GOBIERNO"))
        style = STYLE_CEO if winner == Role.CEO else STYLE_GOV
        winner_text = strings["winner_label"].format(who=label) if strings else f"★ GANADOR: {label}"
        console.print(f"\n  [{style}]{winner_text}[/{style}]\n")

    best_rank = ceo_rank if ceo_score >= gov_score else gov_rank
    msg = strings.get(f"rankmsg_{best_rank.name}", "") if strings else ""
    if not msg:
        msg = ""
    if msg:
        console.print(f"  [italic dim]«{msg}»[/italic dim]\n")

    # Decision log
    if state.decision_log:
        log_title = strings.get("decision_log_title", "📜 REGISTRO DE DECISIONES") if strings else "📜 REGISTRO DE DECISIONES"
        log_text = Text()
        for entry in state.decision_log:
            log_text.append(f"  {entry}\n", style="dim")
        console.print(Panel(
            log_text,
            title=f"[dim]{log_title}[/dim]",
            border_style="dim",
            width=62,
        ))
