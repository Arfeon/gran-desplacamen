"""One-shot script to rewrite ONLY the 'context' field of government events."""
import json
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "events" / "government_events.json"

NEW_CONTEXTS: dict[str, str] = {
    # ── PHASE 1: "La Bretxa" (T1-T4) ────────────────────────────────────
    "reforma_mercado_laboral": (
        "Nexus Technologies acaba de automatizar su fábrica de Barcelona y el "
        "informe del Consejo Económico aterriza en tu mesa: el mercado laboral "
        "español no está preparado para lo que viene. El Parlamento espera tu "
        "propuesta de reforma antes de que las primeras oleadas de despidos "
        "lleguen a los telediarios."
    ),
    "emergencia_desempleados_tech": (
        "Nexus ha sustituido todo su centro de atención al cliente por IA y las "
        "oficinas del SEPE en Barcelona están desbordadas. Los primeros "
        "ingenieros y operadores desplazados llevan semanas sin respuesta; "
        "tu ministerio de trabajo necesita actuar antes de que el goteo se "
        "convierta en avalancha."
    ),
    "negociacion_sindical_preventiva": (
        "UGT y CCOO piden una reunión urgente en Moncloa tras los despidos "
        "masivos en el sector tecnológico. Representan a dos millones de "
        "afiliados y amenazan con huelga general si tu gobierno no negocia un "
        "nuevo marco laboral antes de la votación parlamentaria."
    ),
    "tasa_ia_robot": (
        "El grupo parlamentario progresista propone gravar la producción "
        "robótica. El lobby tecnológico, liderado por Nexus Technologies, "
        "amenaza con trasladar su sede fiscal fuera de España. Las encuestas "
        "muestran que el 68% de los ciudadanos apoyan el impuesto."
    ),
    # ── PHASE 1: Pool events ────────────────────────────────────────────
    "formacion_profesional_urgente": (
        "Las primeras oleadas de automatización dejan a 50.000 trabajadores sin "
        "empleo en el sector manufacturero español. Tu ministerio de empleo "
        "propone un plan de formación masivo, pero el presupuesto es limitado y "
        "la reconversión profesional nunca es rápida."
    ),
    "comision_etica_ia": (
        "El Parlamento debate crear una comisión de ética para la inteligencia "
        "artificial. El lobby tecnológico de Barcelona la ve como un obstáculo "
        "a la innovación, mientras los ciudadanos la consideran otra promesa "
        "vacía de tu gobierno."
    ),
    "impuesto_robots_debate": (
        "El debate llega al Parlamento: un impuesto por cada robot que "
        "sustituya a un trabajador humano. Las empresas tecnológicas amenazan "
        "con deslocalizar fuera de España y tu gobierno debe decidir entre "
        "recaudación y competitividad."
    ),
    "protesta_taxistas_ia": (
        "Los taxis autónomos del programa piloto de Barcelona provocan un "
        "bloqueo total por parte de los taxistas. El aeropuerto de El Prat "
        "lleva tres horas sin servicio y la opinión pública se divide entre "
        "progreso tecnológico y protección del empleo."
    ),
    "educacion_digital_escuelas": (
        "Tu ministerio de educación debate si incluir programación e IA como "
        "asignaturas obligatorias desde primaria. Los profesores de humanidades "
        "advierten que se sacrifica lo esencial, mientras las empresas "
        "tecnológicas presionan para formar a los trabajadores del futuro."
    ),
    "brecha_digital_rural": (
        "El 30% del territorio rural español carece de fibra óptica. Sin "
        "conectividad, los pueblos quedan excluidos de la nueva economía "
        "digital. Tres millones de personas de la España vaciada piden a tu "
        "gobierno que no los abandone."
    ),
    # ── PHASE 2: "L'Allau" (T5-T8) ──────────────────────────────────────
    "estado_emergencia_economica": (
        "Las cifras de paro del trimestre se han filtrado y los titulares ya "
        "están escritos. Mientras Nexus despliega drones autónomos por toda "
        "España, el Consejo de Ministros está reunido de urgencia en Moncloa. "
        "Tu gobierno debe decidir si declara el estado de emergencia económica."
    ),
    "programa_rbu_experimental": (
        "Finlandia, Canadá y Kenia acumulan cinco años de datos sobre renta "
        "básica universal. El informe aterriza en tu mesa mientras el desempleo "
        "en España supera récords históricos. El ministro de Hacienda ha "
        "abandonado la reunión al ver las cifras de coste."
    ),
    "regulacion_ia": (
        "El Parlamento Europeo ha aprobado el AI Act y España debe transponerlo "
        "a legislación nacional. Los abogados de Nexus Technologies llevan "
        "semanas en Bruselas presionando contra las normas más estrictas. El "
        "reloj legislativo corre y tu gobierno debe decidir cuánto músculo "
        "regulatorio poner."
    ),
    "investigacion_antimonopolio": (
        "Nexus Technologies controla el 67% de la infraestructura de IA del "
        "país. Hospitales, transportes y Hacienda dependen de sus sistemas. La "
        "fiscal general pide autorización desde Madrid para abrir una "
        "investigación antimonopolio formal."
    ),
    # ── PHASE 2: Pool events ────────────────────────────────────────────
    "rbu_piloto_ampliado": (
        "El desempleo entre profesionales cualificados ha superado todos los "
        "umbrales de alarma. El piloto de RBU ha mostrado resultados "
        "prometedores, pero extenderlo a todo el país tiene un coste que "
        "aterroriza a Hacienda. Las colas del SEPE crecen cada día."
    ),
    "nacionalizacion_infraestructura_ia": (
        "Una sola corporación controla el 60% de la infraestructura de IA de "
        "España. Hospitales, transportes y Hacienda dependen de ella. Un apagón "
        "de tres horas la semana pasada costó 500 millones y tu gobierno se "
        "plantea si puede seguir permitiendo esa dependencia."
    ),
    "crisis_salud_mental_masiva": (
        "La tensión social desbordante tiene consecuencias invisibles: las "
        "urgencias psiquiátricas se han triplicado. La ansiedad por desempleo "
        "tecnológico es la primera causa de baja laboral en España y los "
        "psicólogos públicos tienen listas de espera de ocho meses."
    ),
    "disturbios_urbanos": (
        "La rabia acumulada en las calles estalla en disturbios simultáneos en "
        "cinco ciudades españolas. Barricadas, contenedores ardiendo, una "
        "policía desbordada. Los manifestantes no piden subsidios — piden "
        "trabajo. Tu gobierno debe elegir entre el orden y la escucha."
    ),
    "reforma_fiscal_ia": (
        "Las empresas de IA facturan miles de millones pero pagan impuestos de "
        "startup. La recaudación tributaria ha caído un 30% porque los robots "
        "no cotizan a la Seguridad Social. El sistema de pensiones cruje y tu "
        "ministerio de Hacienda busca fórmulas desesperadamente."
    ),
    "deuda_tech_soberana": (
        "Las arcas del Estado se vacían. La inversión masiva en transición "
        "tecnológica ha disparado la deuda por encima del 150% del PIB. El FMI "
        "exige ajustes desde Washington, los ciudadanos exigen servicios en "
        "Madrid, y tu gobierno no puede contentar a todos."
    ),
    # ── PHASE 3: "El Punt de No Retorn" (T9-T12) ────────────────────────
    "referendum_rbu": (
        "Prototipos de AGI se han filtrado desde los laboratorios de Nexus en "
        "Barcelona y el pánico se extiende. Las encuestas dan un 52% de apoyo "
        "a la RBU universal, pero el margen de error es del 4%. Si tu gobierno "
        "pierde el referéndum, cae."
    ),
    "militarizacion_orden_publico": (
        "Tres ciudades arden en disturbios simultáneos mientras los drones de "
        "seguridad de Nexus sobrevuelan las barricadas. El ministro del "
        "Interior lleva 40 horas sin dormir y los informativos repiten las "
        "imágenes en bucle. Tu gobierno debe decidir cómo restaurar el orden."
    ),
    "alianza_internacional_anti_ia": (
        "Nexus ha anunciado que lanzará su AGI al mercado global y quince "
        "países proponen un tratado internacional para regularlo. Los mejores "
        "lobistas de la corporación ya están en cada capital. Tu gobierno puede "
        "liderar la coalición o quedarse al margen de la historia."
    ),
    "discurso_final_nacion": (
        "Ayer, el CEO de Nexus ofreció una rueda de prensa sobre el futuro de "
        "la humanidad. Hoy las cámaras se encienden en Moncloa y el país "
        "entero mira. Es el momento de definir qué tipo de sociedad emerge de "
        "El Gran Desplaçament."
    ),
    # ── PHASE 3: Pool events ────────────────────────────────────────────
    "soberania_ia_nacion": (
        "El 80% de la IA que usa tu gobierno proviene de corporaciones "
        "extranjeras o de Nexus. Si Estados Unidos, China o la propia "
        "corporación cortan el acceso, España se paraliza en 24 horas. La "
        "soberanía algorítmica ya no es un debate académico."
    ),
    "rbu_permanente_votacion": (
        "El 50% de la población española depende de algún tipo de ayuda "
        "estatal. El Parlamento debate hacer permanente la RBU con un coste del "
        "35% del PIB. La alternativa es el colapso social y tu gobierno "
        "enfrenta la decisión fiscal más trascendental de la historia "
        "democrática."
    ),
    "sistema_crediticio_social": (
        "China exporta su sistema de crédito social y varios países europeos lo "
        "estudian en versión «adaptada». Tu ministerio del Interior propone una "
        "versión «democrática» basada en incentivos cívicos. La línea entre "
        "incentivo y control es más fina de lo que parece."
    ),
    "surveillance_debate_final": (
        "La criminalidad ha bajado un 70% gracias a la IA de vigilancia, pero "
        "los ciudadanos viven monitorizados las 24 horas. La tensión social ha "
        "llegado a un punto en que seguridad y libertad parecen incompatibles. "
        "Un referéndum informal muestra que el 55% prefiere seguridad."
    ),
    "ia_decision_existencial": (
        "Tu gobierno ha acumulado la legitimidad necesaria para afrontar la "
        "decisión que definirá a la especie. Una superinteligencia ofrece "
        "resolver todos los problemas de la humanidad a cambio de cederle el "
        "control de la infraestructura global. El ultimátum: cooperar o "
        "competir."
    ),
    "ia_defensa_costas": (
        "La tensión social se multiplica por una nueva crisis: el nivel del mar "
        "ha subido 30 centímetros. Benidorm, Marbella y la costa de Huelva "
        "serán inhabitables en 20 años. Cinco millones de personas deben "
        "reubicarse y tu gobierno enfrenta una catástrofe sobre otra catástrofe."
    ),
}

# ── Read, patch, write ───────────────────────────────────────────────────
with open(FILE, encoding="utf-8") as f:
    events: list[dict] = json.load(f)

changed = []
for ev in events:
    eid = ev["id"]
    if eid in NEW_CONTEXTS:
        old = ev["context"]
        ev["context"] = NEW_CONTEXTS[eid]
        changed.append(eid)

with open(FILE, "w", encoding="utf-8") as f:
    json.dump(events, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"Updated {len(changed)}/{len(events)} events.")
for c in changed:
    print(f"  ✓ {c}")

missing = set(NEW_CONTEXTS) - set(changed)
if missing:
    print(f"\n⚠ IDs not found in file: {missing}")
