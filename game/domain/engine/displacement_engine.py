from __future__ import annotations

from game.domain.model.corporation_state import CorporationState
from game.domain.model.enums import Phase
from game.domain.model.game_state import GameState
from game.domain.model.government_state import GovernmentState

# ── R&D Costs ────────────────────────────────────────────────────────────
RD_COSTS_PER_PHASE = {Phase.BRETXA: 5.0, Phase.ALLAU: 10.0, Phase.NO_RETORN: 14.0}

# ── Tech → Unemployment (core cascade: automation destroys jobs) ─────────
# Every level of nivel_tech above the threshold pushes WC unemployment up.
# In later phases the effect intensifies (IA replaces more job categories).
TECH_WC_DISPLACEMENT_THRESHOLD = 3.0   # tech ≤ 3 = pre-automation, no displacement
TECH_WC_RATE_PER_PHASE = {Phase.BRETXA: 0.8, Phase.ALLAU: 1.5, Phase.NO_RETORN: 2.2}
# Moral interna cushions the blow (high morale = smoother transitions)
MORAL_DISPLACEMENT_CUSHION = 0.5  # reduction factor when moral ≥ 60

# ── White-Collar → Blue-Collar Migration ─────────────────────────────────
WHITE_COLLAR_MIGRATION_THRESHOLD = 12.0   # lowered from 20 — visible earlier
WHITE_COLLAR_MIGRATION_RATE = 0.30
WHITE_COLLAR_RETENTION_FACTOR = 0.3

# ── Blue-Collar Saturation → Tension ─────────────────────────────────────
BLUE_COLLAR_SATURATION_THRESHOLD = 25.0   # lowered from 35 — earlier pressure
TENSION_ESCALATION_FACTOR = 150.0         # increased from 120

# ── Unemployment → Approval Erosion ──────────────────────────────────────
# High total unemployment erodes government approval (people blame the govt)
TOTAL_UNEMPLOYMENT_APPROVAL_THRESHOLD = 30.0  # combined WC+BC at 30% = problems
UNEMPLOYMENT_APPROVAL_RATE = 0.15  # approval penalty per % above threshold

# ── Unemployment → Legitimacy Erosion ────────────────────────────────────
# Prolonged WC unemployment specifically erodes legitimacy (qualified people lose trust)
WC_LEGITIMACY_THRESHOLD = 15.0
WC_LEGITIMACY_RATE = 0.3

# ── Unemployment → CEO Feedback ──────────────────────────────────────────
# High BC unemployment reduces corporate image (public opinion turns against corp)
BC_IMAGE_EROSION_THRESHOLD = 30.0
BC_IMAGE_EROSION_RATE = 0.2
# High total unemployment reduces consumer spending → corporate revenue
UNEMPLOYMENT_CASH_DRAG_THRESHOLD = 25.0
UNEMPLOYMENT_CASH_DRAG_RATE = 0.02  # % of cash lost per % of unemployment above threshold

# ── Existing cascades ────────────────────────────────────────────────────
DEFICIT_EROSION_THRESHOLD = -100.0
DEFICIT_APPROVAL_PENALTY = -3.0

BOYCOTT_IMAGE_THRESHOLD = 15.0
BOYCOTT_CASH_DRAIN = 0.12

TECH_COST_REDUCTION_PER_LEVEL = 0.08
TECH_EFFICIENCY_MULTIPLIER = 0.1

# ── Stagnation Penalty (anti-B-spam) ─────────────────────────────────────
# Picking B repeatedly signals indecision; the world moves on without you.
# After 2 consecutive B picks, escalating penalties kick in.
STAGNATION_THRESHOLD = 2  # consecutive B picks before penalties start
# CEO stagnation: investors lose confidence, morale decays
CEO_STAGNATION_MORAL_PENALTY = 4.0      # per consecutive-B above threshold
CEO_STAGNATION_IMAGEN_PENALTY = 3.0     # per consecutive-B above threshold
CEO_STAGNATION_RIESGO_RATE = 2.0        # regulatory risk creeps up
# GOV stagnation: citizens lose trust, tension rises from inaction
GOV_STAGNATION_APPROVAL_PENALTY = 3.0   # per consecutive-B above threshold
GOV_STAGNATION_LEGITIMACY_PENALTY = 2.5 # per consecutive-B above threshold
GOV_STAGNATION_TENSION_RATE = 3.0       # social tension from indecision


def run(state: GameState) -> GameState:
    gov = state.government
    corp = state.corporation
    phase = state.current_phase

    # Core displacement: tech level destroys white-collar jobs
    gov = _tech_displaces_white_collar(gov, corp, phase)
    # WC overflow migrates to BC (desplaçament)
    gov = _migrate_white_to_blue_collar(gov)
    # BC saturation → tension
    gov = _apply_blue_collar_saturation(gov)
    # Total unemployment → approval erosion
    gov = _erode_approval_from_unemployment(gov)
    # WC unemployment → legitimacy erosion
    gov = _erode_legitimacy_from_wc(gov)
    # Budget deficit → approval erosion
    gov = _erode_approval_from_deficit(gov)
    # CEO: R&D costs
    corp = _deduct_rd_costs(corp, phase)
    # CEO: boycott drain
    corp = _apply_boycott_drain(corp)
    # CEO: tech efficiency savings
    corp = _apply_tech_cost_reduction(corp)
    # CEO: unemployment hurts image
    corp = _unemployment_erodes_image(corp, gov)
    # CEO: unemployment drags cash (less consumer spending)
    corp = _unemployment_drags_cash(corp, gov)
    # Stagnation penalties (anti-B-spam)
    corp = _apply_ceo_stagnation(corp, state.consecutive_b_ceo)
    gov = _apply_gov_stagnation(gov, state.consecutive_b_gov)

    return GameState(
        government=gov,
        corporation=corp,
        current_turn=state.current_turn,
        game_over_reason=state.game_over_reason,
        decision_log=state.decision_log,
        consecutive_b_ceo=state.consecutive_b_ceo,
        consecutive_b_gov=state.consecutive_b_gov,
        crisis_fired_ids=state.crisis_fired_ids,
    )


def _tech_displaces_white_collar(
    gov: GovernmentState, corp: CorporationState, phase: Phase,
) -> GovernmentState:
    """Each level of tech above threshold pushes WC unemployment up."""
    tech = corp.nivel_tech.value
    if tech <= TECH_WC_DISPLACEMENT_THRESHOLD:
        return gov
    excess_tech = tech - TECH_WC_DISPLACEMENT_THRESHOLD
    rate = TECH_WC_RATE_PER_PHASE[phase]
    displacement = excess_tech * rate
    # High moral interna cushions: retraining programs help
    if corp.moral_interna.value >= 60:
        displacement *= MORAL_DISPLACEMENT_CUSHION
    return gov.apply_deltas({"paro_white_collar": displacement})


def _migrate_white_to_blue_collar(gov: GovernmentState) -> GovernmentState:
    if gov.paro_white_collar.value <= WHITE_COLLAR_MIGRATION_THRESHOLD:
        return gov
    excess = gov.paro_white_collar.value - WHITE_COLLAR_MIGRATION_THRESHOLD
    migrating = excess * WHITE_COLLAR_MIGRATION_RATE
    return gov.apply_deltas({
        "paro_blue_collar": migrating,
        "paro_white_collar": -(migrating * WHITE_COLLAR_RETENTION_FACTOR),
    })


def _apply_blue_collar_saturation(gov: GovernmentState) -> GovernmentState:
    if gov.paro_blue_collar.value <= BLUE_COLLAR_SATURATION_THRESHOLD:
        return gov
    excess = gov.paro_blue_collar.value - BLUE_COLLAR_SATURATION_THRESHOLD
    tension_increase = excess * TENSION_ESCALATION_FACTOR / 100.0
    return gov.apply_deltas({"tension_social": tension_increase})


def _erode_approval_from_unemployment(gov: GovernmentState) -> GovernmentState:
    total = gov.paro_white_collar.value + gov.paro_blue_collar.value
    if total <= TOTAL_UNEMPLOYMENT_APPROVAL_THRESHOLD:
        return gov
    excess = total - TOTAL_UNEMPLOYMENT_APPROVAL_THRESHOLD
    penalty = excess * UNEMPLOYMENT_APPROVAL_RATE
    return gov.apply_deltas({"aprobacion": -penalty})


def _erode_legitimacy_from_wc(gov: GovernmentState) -> GovernmentState:
    if gov.paro_white_collar.value <= WC_LEGITIMACY_THRESHOLD:
        return gov
    excess = gov.paro_white_collar.value - WC_LEGITIMACY_THRESHOLD
    penalty = excess * WC_LEGITIMACY_RATE
    return gov.apply_deltas({"legitimidad": -penalty})


def _erode_approval_from_deficit(gov: GovernmentState) -> GovernmentState:
    if gov.presupuesto.value >= DEFICIT_EROSION_THRESHOLD:
        return gov
    return gov.apply_deltas({"aprobacion": DEFICIT_APPROVAL_PENALTY})


def _deduct_rd_costs(corp: CorporationState, phase: Phase) -> CorporationState:
    cost = RD_COSTS_PER_PHASE[phase]
    return corp.apply_deltas({"cash": -cost})


def _apply_boycott_drain(corp: CorporationState) -> CorporationState:
    if corp.imagen.value >= BOYCOTT_IMAGE_THRESHOLD:
        return corp
    drain = corp.cash.value * BOYCOTT_CASH_DRAIN
    return corp.apply_deltas({"cash": -drain})


def _apply_tech_cost_reduction(corp: CorporationState) -> CorporationState:
    saving_rate = corp.nivel_tech.value * TECH_COST_REDUCTION_PER_LEVEL
    gain = corp.cash.value * saving_rate * TECH_EFFICIENCY_MULTIPLIER
    return corp.apply_deltas({"cash": gain})


def _unemployment_erodes_image(
    corp: CorporationState, gov: GovernmentState,
) -> CorporationState:
    """High BC unemployment turns public opinion against the corporation."""
    if gov.paro_blue_collar.value <= BC_IMAGE_EROSION_THRESHOLD:
        return corp
    excess = gov.paro_blue_collar.value - BC_IMAGE_EROSION_THRESHOLD
    penalty = excess * BC_IMAGE_EROSION_RATE
    return corp.apply_deltas({"imagen": -penalty})


def _unemployment_drags_cash(
    corp: CorporationState, gov: GovernmentState,
) -> CorporationState:
    """High unemployment reduces consumer spending → less revenue."""
    total = gov.paro_white_collar.value + gov.paro_blue_collar.value
    if total <= UNEMPLOYMENT_CASH_DRAG_THRESHOLD:
        return corp
    excess = total - UNEMPLOYMENT_CASH_DRAG_THRESHOLD
    drag = corp.cash.value * excess * UNEMPLOYMENT_CASH_DRAG_RATE / 100.0
    return corp.apply_deltas({"cash": -drag})


def _apply_ceo_stagnation(
    corp: CorporationState, consecutive_b: int,
) -> CorporationState:
    """Consecutive B picks erode investor confidence and morale."""
    if consecutive_b < STAGNATION_THRESHOLD:
        return corp
    severity = consecutive_b - STAGNATION_THRESHOLD + 1  # 1, 2, 3...
    return corp.apply_deltas({
        "moral_interna": -(severity * CEO_STAGNATION_MORAL_PENALTY),
        "imagen": -(severity * CEO_STAGNATION_IMAGEN_PENALTY),
        "riesgo_regulatorio": severity * CEO_STAGNATION_RIESGO_RATE,
    })


def _apply_gov_stagnation(
    gov: GovernmentState, consecutive_b: int,
) -> GovernmentState:
    """Consecutive B picks erode public trust and raise tension."""
    if consecutive_b < STAGNATION_THRESHOLD:
        return gov
    severity = consecutive_b - STAGNATION_THRESHOLD + 1  # 1, 2, 3...
    return gov.apply_deltas({
        "aprobacion": -(severity * GOV_STAGNATION_APPROVAL_PENALTY),
        "legitimidad": -(severity * GOV_STAGNATION_LEGITIMACY_PENALTY),
        "tension_social": severity * GOV_STAGNATION_TENSION_RATE,
    })
