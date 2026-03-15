"""Internationalisation strings for ES (Castellano) and CA (Català)."""
from __future__ import annotations


Strings = dict[str, str]


def get_strings(lang: str) -> Strings:
    if lang == "ca":
        return _CA
    return _ES


# ── Spanish ──────────────────────────────────────────────────────────────
_ES: Strings = {
    # Title screen
    "title_line1": "E L   G R A N",
    "title_line2": "D E S P L A Ç A M E N T",
    "title_sub1": "Un simulador sociopolítico",
    "title_sub2": "sobre el fin del trabajo",
    "press_enter": "Pulsa ENTER para continuar",
    "press_enter_start": "Pulsa ENTER para comenzar",
    "press_enter_exit": "Pulsa ENTER para salir",

    # Language selector
    "lang_title": "IDIOMA / LLENGUA",
    "lang_prompt": "Elige / Tria [1/2]",
    "lang_invalid": "Opción no válida.",

    # Intro
    "intro_title": "EL GRAN DESPLAÇAMENT",
    "intro_what": "¿De qué va esto?",
    "intro_body": (
        "La IA ha llegado. Los empleos desaparecen.\n"
        "La sociedad se fractura entre los que automatizan\n"
        "y los que pierden su sustento."
    ),
    "intro_ceo": "Como CEO, diriges Nexus Technologies.",
    "intro_gov": "Como Gobierno, gestionas la crisis desde Moncloa.",
    "intro_structure": "Estructura",
    "intro_turns": "12 turnos divididos en 3 fases:",
    "intro_phase1": "La Bretxa",
    "intro_phase2": "L'Allau",
    "intro_phase3": "El Punt de No Retorn",
    "intro_decision": "Cada turno, ambos jugadores toman 1 decisión\nque afecta sus métricas y las del rival.",
    "intro_crisis": "Entre Fase 2 y 3 estalla una crisis global.",

    # Win/loss conditions screen
    "conditions_title": "CONDICIONES DE VICTORIA Y DERROTA",
    "gameover_header": "⚠ GAME OVER INSTANTÁNEO",
    "gameover_desc": "Si cualquiera de estas métricas llega al límite,\nla partida termina inmediatamente:",
    "gameover_gov": "GOBIERNO",
    "gameover_ceo": "CEO",
    "gameover_revolution": "Tensión Social ≥ 100 → Revolución",
    "gameover_coup": "Aprobación ≤ 0 → Golpe de Estado",
    "gameover_bankrupt": "Cash ≤ -100 → Bancarrota",
    "gameover_intervention": "Riesgo Regulatorio ≥ 100 → Intervención Estatal",
    "how_to_win": "¿Cómo se gana?",
    "win_survive": "Si sobrevives los 12 turnos, se calcula tu puntuación.",
    "win_ceo": "CEO: Valor×2 + Tech×15 + Cash/10\n         - Riesgo×3 - (Imagen<15 penaliza)",
    "win_gov": "GOV: Aprobación×2 + Legitimidad×1.5 + Presupuesto/5\n         - Tensión×2 - Paro BC×5 - Paro WC×3",
    "win_rank": "Tu rango final: S > A > B > C > F",
    "win_dual": "En modo dual, gana quien tenga mayor puntuación.",

    # Main menu
    "menu_title": "MENÚ PRINCIPAL",
    "menu_select": "Selecciona modo de juego:",
    "menu_dual": "Modo Dual (2 jugadores, mismo teclado)",
    "menu_solo_ceo": "Modo Solitario — CEO",
    "menu_solo_gov": "Modo Solitario — Gobierno",
    "menu_ai_ceo": "IA Local — Tú CEO, IA Gobierno",
    "menu_ai_gov": "IA Local — Tú Gobierno, IA CEO",
    "menu_prompt": "Elige [1/2/3/4/5]",
    "menu_invalid": "Opción no válida.",
    "ai_thinking": "🤖 La IA está pensando...",
    "ai_chose": "🤖 La IA ha elegido: {choice}",
    "ai_backend_title": "CONFIGURACIÓN IA LOCAL",
    "ai_backend_select": "Selecciona backend:",
    "ai_backend_ollama": "Ollama (localhost:11434)",
    "ai_backend_openai": "OpenAI-Compatible / LM Studio (localhost:1234)",
    "ai_backend_prompt": "Elige [1/2]",
    "ai_model_prompt": "Nombre del modelo (ej: llama3, mistral, qwen2.5):",
    "ai_connecting": "Conectando con {backend} modelo '{model}'...",
    "ai_connection_ok": "✅ Conexión exitosa.",
    "ai_connection_fail": "❌ No se pudo conectar: {error}. ¿Seguro que quieres continuar?",
    "ai_continue_prompt": "Continuar igualmente [s/n]",

    # Dashboard
    "turn_header": "Turno {turn}/12 · Fase {phase}: {phase_name}",
    "ceo_turn": "TURNO DEL CEO",
    "gov_turn": "TURNO DEL GOBIERNO",
    "objective_label": "Objetivo",
    "ceo_objective": "Sube Valor Acción y Nivel Tech. ¡Cuidado! Cash ≤ -100 o Riesgo Reg. ≥ 100 = Game Over.",
    "gov_objective": "Sube Aprobación y Legitimidad. ¡Cuidado! Tensión ≥ 100 o Aprobación ≤ 0 = Game Over.",

    # Dashboard labels
    "lbl_aprobacion": "Aprobación",
    "lbl_tension_social": "Tensión Social",
    "lbl_presupuesto": "Presupuesto (M)",
    "lbl_paro_white_collar": "Paro White Collar (%)",
    "lbl_paro_blue_collar": "Paro Blue Collar (%)",
    "lbl_legitimidad": "Legitimidad",
    "lbl_valor_accion": "Valor Acción ($)",
    "lbl_cash": "Cash (M)",
    "lbl_imagen": "Imagen Pública",
    "lbl_nivel_tech": "Nivel Tecnológico",
    "lbl_riesgo_regulatorio": "Riesgo Regulatorio",
    "lbl_moral_interna": "Moral Interna",

    # Event panel
    "choose_prompt": "Elige [{label}]",
    "invalid_choice": "Opción no válida. Introduce {label}.",
    "rival_label": "Rival",
    "requires_label": "Requiere",
    "locked_icon": "🔒",

    # Impact summary
    "consequences": "Consecuencias",
    "your_metrics": "TUS MÉTRICAS",
    "rival_gov": "RIVAL (Gobierno)",
    "rival_ceo": "RIVAL (CEO)",
    "no_changes": "Sin cambios",
    "engine_effects": "⚙ EFECTOS SISTÉMICOS",

    # Metric short names (for impact arrows)
    "short_valor_accion": "Valor",
    "short_cash": "Cash",
    "short_imagen": "Imagen",
    "short_nivel_tech": "Tech",
    "short_riesgo_regulatorio": "Riesgo Reg.",
    "short_moral_interna": "Moral",
    "short_aprobacion": "Aprobación",
    "short_tension_social": "Tensión",
    "short_presupuesto": "Presupuesto",
    "short_paro_white_collar": "Paro WC",
    "short_paro_blue_collar": "Paro BC",
    "short_legitimidad": "Legitimidad",

    # Crisis
    "crisis_response_turn": "Turno de respuesta: {role}",
    "crisis_prefix": "⚡ CRISIS",

    # Phase summary
    "phase_end_title": "Fin de Fase {n}: {name}",
    "phase_state_title": "Estado al final de la fase",
    "col_metric": "Métrica",
    "col_gov": "Gobierno",
    "col_corp": "Corporación",

    # Results
    "results_title": "RESULTADOS FINALES",
    "row_score": "Puntuación",
    "row_rank": "Rango",
    "row_title_rank": "Título",
    "winner_label": "★ GANADOR: {who}",
    "decision_log_title": "📜 REGISTRO DE DECISIONES",

    # Rank titles
    "rank_S": "Arquitecto del Futuro",
    "rank_A": "Gestor de la Crisis",
    "rank_B": "Guardián del Status Quo",
    "rank_C": "Cómplice del Colapso",
    "rank_F": "Fracaso Sistémico",

    # Rank messages
    "rankmsg_S": "Has dominado el caos. La historia recordará tu nombre… si queda alguien para escribirla.",
    "rankmsg_A": "Sobreviviste. No es poco. El sistema sigue en pie, herido pero funcional.",
    "rankmsg_B": "Mantuviste el equilibrio precario que el mundo espera de ti. Por ahora.",
    "rankmsg_C": "Las decisiones que tomaste aceleran lo que intentabas evitar. El reloj sigue corriendo.",
    "rankmsg_F": "El Gran Desplaçament te ha devorado. Como a todos los demás.",

    # Phase names
    "phase_1": "La Bretxa",
    "phase_2": "L'Allau",
    "phase_3": "El Punt de No Retorn",

    # People event
    "people_prefix": "EL PUEBLO",

    # Game over reasons
    "gameover_revolution": "Revolución",
    "gameover_revolution_msg": "Las calles arden. El Estado ha perdido el monopolio de la violencia.",
    "gameover_coup": "Golpe de Estado",
    "gameover_coup_msg": "Las Fuerzas Armadas han disuelto el gobierno constitucional.",
    "gameover_bankruptcy": "Bancarrota",
    "gameover_bankruptcy_msg": "La junta directiva ha solicitado suspensión de pagos.",
    "gameover_intervention": "Intervención Estatal",
    "gameover_intervention_msg": "El Gobierno ha aprobado la ley de nacionalización de emergencia.",

    # Role labels
    "role_ceo": "CEO",
    "role_gov": "GOBIERNO",
    "role_corp": "CORPORACIÓN",
}


# ── Catalan ──────────────────────────────────────────────────────────────
_CA: Strings = {
    # Title screen
    "title_line1": "E L   G R A N",
    "title_line2": "D E S P L A Ç A M E N T",
    "title_sub1": "Un simulador sociopolític",
    "title_sub2": "sobre la fi del treball",
    "press_enter": "Prem ENTER per continuar",
    "press_enter_start": "Prem ENTER per començar",
    "press_enter_exit": "Prem ENTER per sortir",

    # Language selector
    "lang_title": "IDIOMA / LLENGUA",
    "lang_prompt": "Elige / Tria [1/2]",
    "lang_invalid": "Opció no vàlida.",

    # Intro
    "intro_title": "EL GRAN DESPLAÇAMENT",
    "intro_what": "De què va això?",
    "intro_body": (
        "La IA ha arribat. Les feines desapareixen.\n"
        "La societat es fractura entre els que automatitzen\n"
        "i els que perden el seu sustent."
    ),
    "intro_ceo": "Com a CEO, dirigeixes Nexus Technologies.",
    "intro_gov": "Com a Govern, gestiones la crisi des de Moncloa.",
    "intro_structure": "Estructura",
    "intro_turns": "12 torns dividits en 3 fases:",
    "intro_phase1": "La Bretxa",
    "intro_phase2": "L'Allau",
    "intro_phase3": "El Punt de No Retorn",
    "intro_decision": "Cada torn, ambdós jugadors prenen 1 decisió\nque afecta les pròpies mètriques i les del rival.",
    "intro_crisis": "Entre la Fase 2 i la 3, esclata una crisi global.",

    # Win/loss conditions screen
    "conditions_title": "CONDICIONS DE VICTÒRIA I DERROTA",
    "gameover_header": "⚠ GAME OVER INSTANTANI",
    "gameover_desc": "Si qualsevol d'aquestes mètriques arriba al límit,\nla partida acaba immediatament:",
    "gameover_gov": "GOVERN",
    "gameover_ceo": "CEO",
    "gameover_revolution": "Tensió Social ≥ 100 → Revolució",
    "gameover_coup": "Aprovació ≤ 0 → Cop d'Estat",
    "gameover_bankrupt": "Cash ≤ -100 → Fallida",
    "gameover_intervention": "Risc Regulatori ≥ 100 → Intervenció Estatal",
    "how_to_win": "Com es guanya?",
    "win_survive": "Si sobrevius els 12 torns, es calcula la teva puntuació.",
    "win_ceo": "CEO: Valor×2 + Tech×15 + Cash/10\n         - Risc×3 - (Imatge<15 penalitza)",
    "win_gov": "GOV: Aprovació×2 + Legitimitat×1.5 + Pressupost/5\n         - Tensió×2 - Atur BC×5 - Atur WC×3",
    "win_rank": "El teu rang final: S > A > B > C > F",
    "win_dual": "En mode dual, guanya qui tingui major puntuació.",

    # Main menu
    "menu_title": "MENÚ PRINCIPAL",
    "menu_select": "Selecciona mode de joc:",
    "menu_dual": "Mode Dual (2 jugadors, mateix teclat)",
    "menu_solo_ceo": "Mode Solitari — CEO",
    "menu_solo_gov": "Mode Solitari — Govern",
    "menu_ai_ceo": "IA Local — Tu CEO, IA Govern",
    "menu_ai_gov": "IA Local — Tu Govern, IA CEO",
    "menu_prompt": "Tria [1/2/3/4/5]",
    "menu_invalid": "Opció no vàlida.",
    "ai_thinking": "🤖 La IA està pensant...",
    "ai_chose": "🤖 La IA ha triat: {choice}",
    "ai_backend_title": "CONFIGURACIÓ IA LOCAL",
    "ai_backend_select": "Selecciona backend:",
    "ai_backend_ollama": "Ollama (localhost:11434)",
    "ai_backend_openai": "OpenAI-Compatible / LM Studio (localhost:1234)",
    "ai_backend_prompt": "Tria [1/2]",
    "ai_model_prompt": "Nom del model (ex: llama3, mistral, qwen2.5):",
    "ai_connecting": "Connectant amb {backend} model '{model}'...",
    "ai_connection_ok": "✅ Connexió exitosa.",
    "ai_connection_fail": "❌ No s'ha pogut connectar: {error}. Segur que vols continuar?",
    "ai_continue_prompt": "Continuar igualment [s/n]",

    # Dashboard
    "turn_header": "Torn {turn}/12 · Fase {phase}: {phase_name}",
    "ceo_turn": "TORN DEL CEO",
    "gov_turn": "TORN DEL GOVERN",
    "objective_label": "Objectiu",
    "ceo_objective": "Puja Valor Acció i Nivell Tech. Compte! Cash ≤ -100 o Risc Reg. ≥ 100 = Game Over.",
    "gov_objective": "Puja Aprovació i Legitimitat. Compte! Tensió ≥ 100 o Aprovació ≤ 0 = Game Over.",

    # Dashboard labels
    "lbl_aprobacion": "Aprovació",
    "lbl_tension_social": "Tensió Social",
    "lbl_presupuesto": "Pressupost (M)",
    "lbl_paro_white_collar": "Atur White Collar (%)",
    "lbl_paro_blue_collar": "Atur Blue Collar (%)",
    "lbl_legitimidad": "Legitimitat",
    "lbl_valor_accion": "Valor Acció ($)",
    "lbl_cash": "Cash (M)",
    "lbl_imagen": "Imatge Pública",
    "lbl_nivel_tech": "Nivell Tecnològic",
    "lbl_riesgo_regulatorio": "Risc Regulatori",
    "lbl_moral_interna": "Moral Interna",

    # Event panel
    "choose_prompt": "Tria [{label}]",
    "invalid_choice": "Opció no vàlida. Introdueix {label}.",
    "rival_label": "Rival",
    "requires_label": "Requereix",
    "locked_icon": "🔒",

    # Impact summary
    "consequences": "Conseqüències",
    "your_metrics": "LES TEVES MÈTRIQUES",
    "rival_gov": "RIVAL (Govern)",
    "rival_ceo": "RIVAL (CEO)",
    "no_changes": "Sense canvis",
    "engine_effects": "⚙ EFECTES SISTÈMICS",

    # Metric short names
    "short_valor_accion": "Valor",
    "short_cash": "Cash",
    "short_imagen": "Imatge",
    "short_nivel_tech": "Tech",
    "short_riesgo_regulatorio": "Risc Reg.",
    "short_moral_interna": "Moral",
    "short_aprobacion": "Aprovació",
    "short_tension_social": "Tensió",
    "short_presupuesto": "Pressupost",
    "short_paro_white_collar": "Atur WC",
    "short_paro_blue_collar": "Atur BC",
    "short_legitimidad": "Legitimitat",

    # Crisis
    "crisis_response_turn": "Torn de resposta: {role}",
    "crisis_prefix": "⚡ CRISI",

    # Phase summary
    "phase_end_title": "Fi de Fase {n}: {name}",
    "phase_state_title": "Estat al final de la fase",
    "col_metric": "Mètrica",
    "col_gov": "Govern",
    "col_corp": "Corporació",

    # Results
    "results_title": "RESULTATS FINALS",
    "row_score": "Puntuació",
    "row_rank": "Rang",
    "row_title_rank": "Títol",
    "winner_label": "★ GUANYADOR: {who}",
    "decision_log_title": "📜 REGISTRE DE DECISIONS",

    # Rank titles
    "rank_S": "Arquitecte del Futur",
    "rank_A": "Gestor de la Crisi",
    "rank_B": "Guardià de l'Statu Quo",
    "rank_C": "Còmplice del Col·lapse",
    "rank_F": "Fracàs Sistèmic",

    # Rank messages
    "rankmsg_S": "Has dominat el caos. La història recordarà el teu nom… si queda algú per escriure-la.",
    "rankmsg_A": "Has sobreviscut. No és poc. El sistema segueix dret, ferit però funcional.",
    "rankmsg_B": "Has mantingut l'equilibri precari que el món espera de tu. De moment.",
    "rankmsg_C": "Les decisions que has pres acceleren allò que intentaves evitar. El rellotge segueix.",
    "rankmsg_F": "El Gran Desplaçament t'ha devorat. Com a tots els altres.",

    # Phase names
    "phase_1": "La Bretxa",
    "phase_2": "L'Allau",
    "phase_3": "El Punt de No Retorn",

    # People event
    "people_prefix": "EL POBLE",

    # Game over reasons
    "gameover_revolution": "Revolució",
    "gameover_revolution_msg": "Els carrers cremen. L'Estat ha perdut el monopoli de la violència.",
    "gameover_coup": "Cop d'Estat",
    "gameover_coup_msg": "Les Forces Armades han dissolt el govern constitucional.",
    "gameover_bankruptcy": "Bancarrota",
    "gameover_bankruptcy_msg": "La junta directiva ha sol·licitat suspensió de pagaments.",
    "gameover_intervention": "Intervenció Estatal",
    "gameover_intervention_msg": "El Govern ha aprovat la llei de nacionalització d'emergència.",

    # Role labels
    "role_ceo": "CEO",
    "role_gov": "GOVERN",
    "role_corp": "CORPORACIÓ",
}
