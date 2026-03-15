"""Automated game simulation — plays a full game with 'option A always' strategy,
then replays with random choices, logging everything for analysis."""
from __future__ import annotations

import io
import os
import random
import sys
from pathlib import Path

# Ensure stdout handles Unicode on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from game.application.crisis_manager import CrisisManager
from game.application.people_narrator import PeopleNarrator
from game.application.phase_manager import PhaseManager
from game.application.adaptive_event_selector import AdaptiveEventSelector
from game.domain.engine import displacement_engine, impact_applicator
from game.domain.engine.event_selector import EventSelector
from game.domain.engine.game_over_evaluator import GameOverResult, evaluate
from game.domain.engine.option_availability import is_available
from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent
from game.domain.events.people_event import PeopleEvent
from game.domain.model.enums import GameMode, Phase, Rank, Role
from game.domain.model.game_state import GameState
from game.domain.ports.game_presenter import GamePresenter
from game.domain.scoring import calculator
from game.infrastructure.json_event_repository import JsonEventRepository

DATA_DIR = Path(__file__).parent / "data" / "events"
TOTAL_TURNS = 12
CRISIS_AFTER_TURN = 8


class SimPresenter:
    """Mock presenter that auto-selects options and logs everything."""

    def __init__(self, strategy: str = "A") -> None:
        self.strategy = strategy  # "A", "B", "C", or "random"
        self.log: list[str] = []

    def _log(self, msg: str) -> None:
        self.log.append(msg)
        print(msg)

    def show_language_selector(self) -> str:
        return "es"

    def show_title_screen(self) -> None:
        self._log("═══ EL GRAN DESPLAÇAMENT — Simulación ═══")

    def show_intro(self) -> None:
        self._log("[Intro pantalla 1 y 2 mostradas]")

    def show_main_menu(self) -> tuple[GameMode, Role | None]:
        self._log("[Modo: DUAL]")
        return GameMode.DUAL, None

    def show_dashboard(self, state: GameState, role: Role) -> None:
        gov = state.government
        corp = state.corporation
        phase = state.current_phase
        self._log(f"\n{'─'*60}")
        self._log(f"  Turno {state.current_turn}/12 · Fase {phase.value}: {phase.name} · {role.name}")
        self._log(f"  GOV ▸ Aprob={gov.aprobacion.value:.0f} Tens={gov.tension_social.value:.0f} "
                   f"Presup={gov.presupuesto.value:.0f} PWC={gov.paro_white_collar.value:.1f} "
                   f"PBC={gov.paro_blue_collar.value:.1f} Legit={gov.legitimidad.value:.0f}")
        self._log(f"  CEO ▸ Valor={corp.valor_accion.value:.0f} Cash={corp.cash.value:.0f} "
                   f"Img={corp.imagen.value:.0f} Tech={corp.nivel_tech.value:.0f} "
                   f"Riesgo={corp.riesgo_regulatorio.value:.0f} Moral={corp.moral_interna.value:.0f}")

    def show_event(self, event: GameEvent, locked_options: set[str] | None = None, ai_mode: bool = False) -> str:
        locked = locked_options or set()
        self._log(f"  📋 Evento: [{event.id}] {event.title}")
        for opt in event.options:
            lock = " 🔒" if opt.id.upper() in locked else ""
            self._log(f"     [{opt.id}]{lock} {opt.text[:60]}...")
            self_d = {k: v for k, v in opt.impact_self.deltas.items() if abs(v) > 0}
            rival_d = {k: v for k, v in opt.impact_rival.deltas.items() if abs(v) > 0}
            if self_d:
                self._log(f"         Self: {self_d}")
            if rival_d:
                self._log(f"         Rival: {rival_d}")

        valid = {o.id.upper() for o in event.options if o.id.upper() not in locked}
        if self.strategy == "random":
            choice = random.choice(list(valid))
        else:
            choice = self.strategy.upper()
            if choice not in valid:
                choice = sorted(valid)[0]
        self._log(f"  → Elección: {choice}")
        return choice

    def show_crisis(self, crisis: CrisisEvent, role: Role, ai_mode: bool = False) -> str:
        options = crisis.options_ceo if role == Role.CEO else crisis.options_gov
        self._log(f"  ⚡ Crisis ({role.name}): {crisis.title}")
        for opt in options:
            self._log(f"     [{opt.id}] {opt.text[:60]}...")
        valid = {o.id.upper() for o in options}
        if self.strategy == "random":
            choice = random.choice(list(valid))
        else:
            choice = self.strategy.upper()
            if choice not in valid:
                choice = sorted(valid)[0]
        self._log(f"  → Elección crisis: {choice}")
        return choice

    def show_people_event(self, event: PeopleEvent) -> None:
        self._log(f"  📢 PUEBLO: {event.title}")
        self._log(f"     {event.narration[:80]}...")

    def show_impact_summary(self, before: GameState, after: GameState, role: Role, narration: str | None = None, mid_state: GameState | None = None) -> None:
        if narration:
            self._log(f"  💬 \"{narration[:80]}...\"")
        changes = []
        for entity_name, before_e, after_e in [
            ("GOV", before.government, after.government),
            ("CEO", before.corporation, after.corporation),
        ]:
            for field_name in dir(before_e):
                if field_name.startswith("_"):
                    continue
                old_attr = getattr(before_e, field_name, None)
                new_attr = getattr(after_e, field_name, None)
                if hasattr(old_attr, "value") and hasattr(new_attr, "value"):
                    delta = new_attr.value - old_attr.value
                    if abs(delta) > 0.1:
                        sign = "+" if delta > 0 else ""
                        changes.append(f"{entity_name}.{field_name}: {sign}{delta:.1f}")
        if changes:
            self._log(f"  Δ {', '.join(changes)}")

    def show_phase_summary(self, state: GameState, phase: Phase) -> None:
        self._log(f"\n  ═══ FIN FASE {phase.value}: {phase.name} ═══")

    def show_game_over(self, reason: str, message: str, state: GameState) -> None:
        from game.presentation.i18n import get_strings
        s = get_strings("es")
        self._log(f"\n  ☠ GAME OVER: {s.get(reason, reason)}")
        self._log(f"  «{s.get(message, message)}»")

    def show_results(self, state: GameState, ceo_score: float, gov_score: float,
                     ceo_rank: Rank, gov_rank: Rank, winner: Role | None, mode: GameMode) -> None:
        self._log(f"\n  ═══ RESULTADOS FINALES ═══")
        self._log(f"  CEO Score: {ceo_score:.1f} ({ceo_rank.name})")
        self._log(f"  GOV Score: {gov_score:.1f} ({gov_rank.name})")
        if winner:
            self._log(f"  🏆 Ganador: {winner.name}")

    def show_message(self, text: str) -> None:
        self._log(f"  📌 {text}")

    def show_crisis_intro(self, crisis: CrisisEvent) -> None:
        self._log(f"  ⚡ CRISIS: {crisis.title}")
        self._log(f"     {crisis.context[:80]}...")

    def confirm_continue(self) -> None:
        pass

    def show_ai_thinking(self) -> None:
        self._log("  🤖 IA pensando...")

    def show_ai_choice(self, choice: str) -> None:
        self._log(f"  🤖 IA elige: {choice}")


def _check_conditional_crises(
    state: GameState,
    repo: JsonEventRepository,
    crisis_manager: CrisisManager,
) -> GameState:
    if state.current_turn < 3:
        return state
    for cc in repo.get_conditional_crises():
        if cc.crisis.id in state.crisis_fired_ids:
            continue
        if state.current_turn < cc.min_turn:
            continue
        if cc.trigger(state):
            state = state.mark_crisis_fired(cc.crisis.id)
            state = crisis_manager.resolve_specific(state, cc.crisis)
            if state.is_finished:
                return state
            break
    return state


def run_simulation(strategy: str = "A", seed: int | None = 42) -> SimPresenter:
    if seed is not None:
        random.seed(seed)

    repo = JsonEventRepository(DATA_DIR)
    presenter = SimPresenter(strategy=strategy)
    event_selector = EventSelector()
    phase_manager = PhaseManager(presenter)
    crisis_manager = CrisisManager(repo, presenter)
    adaptive_selector = AdaptiveEventSelector(repo)
    people_narrator = PeopleNarrator(repo, presenter)

    presenter.show_title_screen()
    mode, solo_role = presenter.show_main_menu()
    state = GameState.initial()
    crisis_triggered = False
    event_selector.reset()
    people_narrator.reset()

    for turn_number in range(1, TOTAL_TURNS + 1):
        state = GameState(
            government=state.government,
            corporation=state.corporation,
            current_turn=turn_number,
            game_over_reason=state.game_over_reason,
            decision_log=state.decision_log,
            consecutive_b_ceo=state.consecutive_b_ceo,
            consecutive_b_gov=state.consecutive_b_gov,
            crisis_fired_ids=state.crisis_fired_ids,
        )
        if state.is_finished:
            break

        phase_manager.check_transition(state)

        if not crisis_triggered and turn_number == CRISIS_AFTER_TURN + 1:
            state = crisis_manager.resolve(state)
            crisis_triggered = True
            if state.is_finished:
                break

        roles = [Role.CEO, Role.GOVERNMENT]
        for role in roles:
            if state.is_finished:
                break

            # Resolve event (mirrors game_session._resolve_event)
            event = None
            if turn_number == TOTAL_TURNS:
                adaptive = adaptive_selector.select(state, role)
                if adaptive:
                    event = adaptive

            if event is None:
                try:
                    event = repo.get_event(turn_number, role)
                except KeyError:
                    pass

            if event is None:
                phase = Phase.from_turn(turn_number)
                pool = repo.get_event_pool(phase, role)
                event = event_selector.select(pool, state, role)

            if event is None:
                for fallback_phase in Phase:
                    if fallback_phase == Phase.from_turn(turn_number):
                        continue
                    pool = repo.get_event_pool(fallback_phase, role)
                    event = event_selector.select(pool, state, role)
                    if event:
                        break

            if event is None:
                event_selector.reset()
                phase = Phase.from_turn(turn_number)
                pool = repo.get_event_pool(phase, role)
                event = event_selector.select(pool, state, role)

            if event is None:
                raise RuntimeError(f"No event for T{turn_number} {role.name}")

            # Execute turn
            presenter.show_dashboard(state, role)
            locked = {
                o.id.upper()
                for o in event.options
                if not is_available(o, state, role)
            }
            choice = presenter.show_event(event, locked)
            option_map = {o.id.upper(): o for o in event.options}
            selected = option_map[choice]

            state_before = state
            state = state.record_choice(role, choice)
            state = impact_applicator.apply(state, selected)
            state = state.log_decision(f"T{turn_number} [{role.name}] {event.id} → {selected.id}")
            state = displacement_engine.run(state)
            presenter.show_impact_summary(state_before, state, role, narration=selected.narration)

            game_over = evaluate(state)
            if game_over:
                state = state.with_game_over(game_over.reason)
                presenter.show_game_over(game_over.reason, game_over.loser_message, state)
                ceo_score = calculator.calculate_ceo_score(state.corporation)
                gov_score = calculator.calculate_gov_score(state.government)
                ceo_rank = calculator.rank_from_score(ceo_score)
                gov_rank = calculator.rank_from_score(gov_score)
                winner = calculator.determine_winner(ceo_score, gov_score)
                presenter.show_results(state, ceo_score, gov_score, ceo_rank, gov_rank, winner, mode)
                return presenter

        if not state.is_finished:
            state = _check_conditional_crises(state, repo, crisis_manager)
            if state.is_finished:
                result = evaluate(state)
                if result:
                    presenter.show_game_over(result.reason, result.loser_message, state)
                ceo_score = calculator.calculate_ceo_score(state.corporation)
                gov_score = calculator.calculate_gov_score(state.government)
                ceo_rank = calculator.rank_from_score(ceo_score)
                gov_rank = calculator.rank_from_score(gov_score)
                winner = calculator.determine_winner(ceo_score, gov_score)
                presenter.show_results(state, ceo_score, gov_score, ceo_rank, gov_rank, winner, mode)
                return presenter

        if not state.is_finished:
            state = people_narrator.check_and_fire(state)

    # Final results
    phase_manager.show_final_phase_summary(state)
    ceo_score = calculator.calculate_ceo_score(state.corporation)
    gov_score = calculator.calculate_gov_score(state.government)
    ceo_rank = calculator.rank_from_score(ceo_score)
    gov_rank = calculator.rank_from_score(gov_score)
    winner = calculator.determine_winner(ceo_score, gov_score)
    presenter.show_results(state, ceo_score, gov_score, ceo_rank, gov_rank, winner, mode)

    return presenter


if __name__ == "__main__":
    print("=" * 60)
    print("SIMULACIÓN 1: Siempre opción A")
    print("=" * 60)
    p1 = run_simulation(strategy="A", seed=42)

    print("\n\n" + "=" * 60)
    print("SIMULACIÓN 2: Siempre opción B")
    print("=" * 60)
    p2 = run_simulation(strategy="B", seed=42)

    print("\n\n" + "=" * 60)
    print("SIMULACIÓN 3: Opciones aleatorias")
    print("=" * 60)
    p3 = run_simulation(strategy="random", seed=123)
