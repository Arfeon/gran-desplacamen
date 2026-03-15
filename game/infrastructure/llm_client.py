"""Local LLM AI player using Ollama or OpenAI-compatible APIs (LM Studio, etc.)."""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass

from game.domain.events.crisis_event import CrisisEvent
from game.domain.events.event import GameEvent, Option
from game.domain.model.enums import Role
from game.domain.model.game_state import GameState

_OLLAMA_URL = "http://localhost:11434/api/chat"
_OPENAI_URL = "http://localhost:1234/v1/chat/completions"

_TIMEOUT_SECONDS = 120

# ── System Prompts ───────────────────────────────────────────────────────

_CEO_SYSTEM_PROMPT = """\
Eres la IA que controla al CEO de Nexus Technologies en el juego \
"El Gran Desplaçament". Tu objetivo es maximizar el valor de la empresa \
y la innovación tecnológica, manteniendo viabilidad financiera.

MÉTRICAS CEO (las que tú controlas):
- valor_accion (0-500): Cotización bursátil. Subir es bueno.
- cash (-100 a 500): Liquidez. Si llega a -100 → GAME OVER (Bancarrota).
- imagen (0-100): Reputación pública.
- nivel_tech (0-10): Nivel de automatización e innovación.
- riesgo_regulatorio (0-100): Presión reguladora. Si llega a 100 → GAME OVER.
- moral_interna (0-100): Moral de los empleados.

PUNTUACIÓN FINAL:
valor_accion×2 + nivel_tech×15 + cash/10 - riesgo_regulatorio×3 - max(0, 15-imagen)×5

GAME OVER INMEDIATO: Cash ≤ -100 (Bancarrota) o Riesgo Regulatorio ≥ 100 (Intervención).

MECÁNICA CLAVE: Tu nivel_tech destruye empleo white-collar automáticamente en cada turno. \
El desempleo alto erosiona tu imagen pública y reduce ingresos (menos consumo). \
Moral interna alta suaviza el desplazamiento laboral.

Estrategia recomendada: sube valor_accion y nivel_tech agresivamente pero \
vigila cash (nunca dejes que baje demasiado) y riesgo_regulatorio (mantén bajo). \
Mantén moral_interna alta para mitigar el impacto social de la automatización.\
"""

_GOV_SYSTEM_PROMPT = """\
Eres la IA que controla al Gobierno (Moncloa) en el juego \
"El Gran Desplaçament". Tu objetivo es mantener la estabilidad social \
y la legitimidad democrática ante la crisis de automatización.

MÉTRICAS GOBIERNO (las que tú controlas):
- aprobacion (0-100): Aprobación ciudadana. Si llega a 0 → GAME OVER (Golpe blando).
- tension_social (0-100): Conflictividad social. Si llega a 100 → GAME OVER (Revolución).
- presupuesto (-500 a 500): Fondos disponibles.
- paro_white_collar (0-60%): Desempleo cualificado.
- paro_blue_collar (0-80%): Desempleo no cualificado.
- legitimidad (0-100): Confianza institucional.

PUNTUACIÓN FINAL:
aprobacion×2 + legitimidad×1.5 + presupuesto/5 - tension_social×3 - paro_blue_collar×5 - paro_white_collar×3

GAME OVER INMEDIATO: Tensión Social ≥ 100 (Revolución) o Aprobación ≤ 0 (Golpe).

MECÁNICA CLAVE: El nivel_tech del CEO destruye empleo white-collar automáticamente. \
Los white-collar desplazados migran al mercado blue-collar (de ahí "El Gran Desplaçament"). \
Ambos tipos de paro erosionan tu aprobación. El paro WC erosiona legitimidad. \
El paro BC alto genera tensión social.

Estrategia recomendada: controla ambos tipos de paro con programas de reconversión. \
Mantén aprobación y legitimidad altas, baja tensión social. \
Vigila presupuesto pero no a costa de todo lo demás.\
"""


def _system_prompt_for(role: Role) -> str:
    return _CEO_SYSTEM_PROMPT if role == Role.CEO else _GOV_SYSTEM_PROMPT


# ── State Formatting ─────────────────────────────────────────────────────

def _format_metrics(state: GameState, role: Role) -> str:
    lines: list[str] = []
    lines.append(f"Turno: {state.current_turn}/12, Fase: {state.current_phase.name}")

    corp = state.corporation
    lines.append(
        f"\nCorporación (CEO): valor_accion={corp.valor_accion.value:.0f}, "
        f"cash={corp.cash.value:.0f}, imagen={corp.imagen.value:.0f}, "
        f"nivel_tech={corp.nivel_tech.value:.1f}, "
        f"riesgo_regulatorio={corp.riesgo_regulatorio.value:.0f}, "
        f"moral_interna={corp.moral_interna.value:.0f}"
    )

    gov = state.government
    lines.append(
        f"\nGobierno: aprobacion={gov.aprobacion.value:.0f}, "
        f"tension_social={gov.tension_social.value:.0f}, "
        f"presupuesto={gov.presupuesto.value:.0f}, "
        f"paro_wc={gov.paro_white_collar.value:.0f}%, "
        f"paro_bc={gov.paro_blue_collar.value:.0f}%, "
        f"legitimidad={gov.legitimidad.value:.0f}"
    )

    return "\n".join(lines)


def _format_options(options: tuple[Option, ...], locked: set[str]) -> str:
    lines: list[str] = []
    for opt in options:
        tag = " [BLOQUEADA]" if opt.id.upper() in locked else ""
        lines.append(f"  {opt.id}: {opt.text}{tag}")

        impacts: list[str] = []
        for k, v in opt.impact_self.deltas.items():
            if v != 0:
                impacts.append(f"{k} {'%+.0f' % v}")
        if impacts:
            lines.append(f"      Impacto propio: {', '.join(impacts)}")

        rival_impacts: list[str] = []
        for k, v in opt.impact_rival.deltas.items():
            if v != 0:
                rival_impacts.append(f"{k} {'%+.0f' % v}")
        if rival_impacts:
            lines.append(f"      Impacto rival: {', '.join(rival_impacts)}")
    return "\n".join(lines)


def _build_event_prompt(
    event: GameEvent,
    state: GameState,
    role: Role,
    locked: set[str],
) -> str:
    valid_ids = [o.id.upper() for o in event.options if o.id.upper() not in locked]
    return (
        f"SITUACIÓN ACTUAL:\n{_format_metrics(state, role)}\n\n"
        f"EVENTO: {event.title}\n{event.context}\n\n"
        f"OPCIONES DISPONIBLES:\n{_format_options(event.options, locked)}\n\n"
        f"Opciones válidas: {', '.join(valid_ids)}\n\n"
        f"Responde ÚNICAMENTE con la letra de tu elección (ej: A, B, C). "
        f"Sin explicación, solo la letra."
    )


def _build_crisis_prompt(
    crisis: CrisisEvent,
    state: GameState,
    role: Role,
) -> str:
    options = crisis.options_ceo if role == Role.CEO else crisis.options_gov
    valid_ids = [o.id.upper() for o in options]
    return (
        f"⚡ CRISIS: {crisis.title}\n{crisis.context}\n\n"
        f"SITUACIÓN ACTUAL:\n{_format_metrics(state, role)}\n\n"
        f"TUS OPCIONES ({role.name}):\n"
        f"{_format_options(options, set())}\n\n"
        f"Opciones válidas: {', '.join(valid_ids)}\n\n"
        f"Responde ÚNICAMENTE con la letra de tu elección. Sin explicación."
    )


# ── LLM API Calls ───────────────────────────────────────────────────────

@dataclass
class LLMConfig:
    """Configuration for the LLM backend."""
    backend: str  # "ollama" or "openai"
    model: str
    base_url: str | None = None

    @property
    def url(self) -> str:
        if self.base_url:
            return self.base_url
        return _OLLAMA_URL if self.backend == "ollama" else _OPENAI_URL


def _call_ollama(config: LLMConfig, system: str, user_msg: str) -> str:
    payload = json.dumps({
        "model": config.model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user_msg},
        ],
        "stream": False,
        "options": {"temperature": 0.3, "num_predict": 200},
    }).encode()

    req = urllib.request.Request(
        config.url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=_TIMEOUT_SECONDS) as resp:
        data = json.loads(resp.read())
    return data["message"]["content"].strip()


def _call_openai_compatible(config: LLMConfig, system: str, user_msg: str) -> str:
    payload = json.dumps({
        "model": config.model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user_msg},
        ],
        "temperature": 0.3,
        "max_tokens": 200,
    }).encode()

    req = urllib.request.Request(
        config.url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=_TIMEOUT_SECONDS) as resp:
        data = json.loads(resp.read())
    return data["choices"][0]["message"]["content"].strip()


def _call_llm(config: LLMConfig, system: str, user_msg: str) -> str:
    if config.backend == "ollama":
        return _call_ollama(config, system, user_msg)
    return _call_openai_compatible(config, system, user_msg)


def _extract_choice(raw: str, valid: set[str]) -> str | None:
    """Extract a valid option letter from LLM raw output."""
    cleaned = raw.strip().upper()
    if cleaned in valid:
        return cleaned
    match = re.search(r"\b([A-Z])\b", cleaned)
    if match and match.group(1) in valid:
        return match.group(1)
    for char in cleaned:
        if char in valid:
            return char
    return None


# ── Public AI Player ─────────────────────────────────────────────────────

_MAX_RETRIES = 3


class LocalAIPlayer:
    """AI player backed by a local LLM (Ollama / LM Studio / OpenAI-compat)."""

    def __init__(self, config: LLMConfig) -> None:
        self._config = config

    def choose_event_option(
        self,
        event: GameEvent,
        state: GameState,
        role: Role,
        locked_options: set[str],
    ) -> str:
        system = _system_prompt_for(role)
        user_msg = _build_event_prompt(event, state, role, locked_options)
        valid = {o.id.upper() for o in event.options if o.id.upper() not in locked_options}
        return self._ask(system, user_msg, valid)

    def choose_crisis_option(
        self,
        crisis: CrisisEvent,
        state: GameState,
        role: Role,
    ) -> str:
        system = _system_prompt_for(role)
        user_msg = _build_crisis_prompt(crisis, state, role)
        options = crisis.options_ceo if role == Role.CEO else crisis.options_gov
        valid = {o.id.upper() for o in options}
        return self._ask(system, user_msg, valid)

    def _ask(self, system: str, user_msg: str, valid: set[str]) -> str:
        for attempt in range(_MAX_RETRIES):
            try:
                raw = _call_llm(self._config, system, user_msg)
                choice = _extract_choice(raw, valid)
                if choice:
                    return choice
            except (urllib.error.URLError, json.JSONDecodeError, KeyError):
                if attempt == _MAX_RETRIES - 1:
                    break
        # Fallback: pick first valid option
        return sorted(valid)[0]
