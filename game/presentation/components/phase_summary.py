from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from game.domain.model.enums import Phase
from game.domain.model.game_state import GameState
from game.presentation.i18n import Strings
from game.presentation.theme import STYLE_PHASE


def render_phase_summary(console: Console, state: GameState, phase: Phase, strings: Strings | None = None) -> None:
    phase_name = strings[f"phase_{phase.value}"] if strings else "???"
    title_text = strings["phase_end_title"].format(n=phase.value, name=phase_name) if strings else f"Fin de Fase {phase.value}: {phase_name}"
    state_title = strings["phase_state_title"] if strings else "Estado al final de la fase"
    col_metric = strings["col_metric"] if strings else "Métrica"
    col_gov = strings["col_gov"] if strings else "Gobierno"
    col_corp = strings["col_corp"] if strings else "Corporación"

    table = Table(title=state_title, show_header=True,
                  header_style="bold", width=56)
    table.add_column(col_metric, width=22)
    table.add_column(col_gov, justify="right", width=12)
    table.add_column(col_corp, justify="right", width=12)

    gov = state.government
    corp = state.corporation

    lbl = strings if strings else {}
    rows = [
        (lbl.get("lbl_aprobacion", "Aprobación"), f"{gov.aprobacion.value:.0f}", "—"),
        (lbl.get("lbl_tension_social", "Tensión Social"), f"{gov.tension_social.value:.0f}", "—"),
        (lbl.get("lbl_presupuesto", "Presupuesto (M)"), f"{gov.presupuesto.value:.0f}", "—"),
        (lbl.get("lbl_paro_white_collar", "Paro WC (%)"), f"{gov.paro_white_collar.value:.1f}", "—"),
        (lbl.get("lbl_paro_blue_collar", "Paro BC (%)"), f"{gov.paro_blue_collar.value:.1f}", "—"),
        (lbl.get("lbl_legitimidad", "Legitimidad"), f"{gov.legitimidad.value:.0f}", "—"),
        (lbl.get("lbl_valor_accion", "Valor Acción"), "—", f"{corp.valor_accion.value:.0f}"),
        (lbl.get("lbl_cash", "Cash (M)"), "—", f"{corp.cash.value:.0f}"),
        (lbl.get("lbl_imagen", "Imagen"), "—", f"{corp.imagen.value:.0f}"),
        (lbl.get("lbl_nivel_tech", "Nivel Tech"), "—", f"{corp.nivel_tech.value:.0f}"),
        (lbl.get("lbl_riesgo_regulatorio", "Riesgo Reg."), "—", f"{corp.riesgo_regulatorio.value:.0f}"),
        (lbl.get("lbl_moral_interna", "Moral Interna"), "—", f"{corp.moral_interna.value:.0f}"),
    ]

    for label, gov_val, corp_val in rows:
        table.add_row(label, gov_val, corp_val)

    console.print(Panel(
        table,
        title=f"[{STYLE_PHASE}]{title_text}[/{STYLE_PHASE}]",
        border_style=STYLE_PHASE,
        width=62,
    ))
