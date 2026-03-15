"""Translate 9 new CEO + 9 new GOV events from Spanish to Catalan and append to CA files."""

import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "events"

# ── New CEO events (Catalan) ─────────────────────────────────────────────────

NEW_CEO_CA = [
    {
        "id": "ciberataque_industrial",
        "phase": 1,
        "role": "ceo",
        "title": "El Hackeig del Segle",
        "context": "Un grup d'hacktivistes ha penetrat els servidors de Nexus Technologies i amenaça amb publicar el codi font del motor d'IA. L'FBI ofereix ajuda a canvi d'accés als teus sistemes. El rellotge corre: 72 hores abans que les dades es publiquin a la dark web.",
        "options": [
            {
                "id": "A",
                "text": "Col·laborar amb l'FBI (accés total)",
                "impact_self": {"riesgo_regulatorio": 10, "imagen": -5},
                "impact_rival": {"legitimidad": 5},
                "narration": "Els agents de l'FBI instal·len els seus equips a la sala de servidors. El hackeig s'atura però ara el govern té accés directe a la teva infraestructura. Un preu alt per la seguretat."
            },
            {
                "id": "B",
                "text": "Contenir internament",
                "impact_self": {"cash": -25, "moral_interna": 5},
                "impact_rival": {},
                "narration": "El teu equip de ciberseguretat treballa 72 hores sense dormir. El hackeig es conté però 3 servidors es perden. La premsa no se n'assabenta mai, i això ja és una victòria."
            },
            {
                "id": "C",
                "text": "Pagar el rescat",
                "impact_self": {"cash": -40, "imagen": -10},
                "impact_rival": {"tension_social": 5},
                "narration": "Els 15 milions en Bitcoin desapareixen a la blockchain. Les dades no es publiquen. Un precedent perillós que altres hacktivistes observen amb interès."
            }
        ]
    },
    {
        "id": "patente_troll_amenaza",
        "phase": 1,
        "role": "ceo",
        "title": "L'Emboscada Legal",
        "context": "Una empresa pantalla de Silicon Valley reclama la titularitat de tres patents fonamentals del teu motor d'IA. Si perds el judici, el cost seria devastador. El teu departament legal demana instruccions mentre el preu de les accions tremola.",
        "options": [
            {
                "id": "A",
                "text": "Litigar agressivament",
                "impact_self": {"cash": -30, "riesgo_regulatorio": -5, "valor_accion": 10},
                "impact_rival": {},
                "narration": "El judici dura 8 mesos. Guanyes en totes les instàncies. El precedent legal protegeix Nexus durant una dècada. Els patent trolls busquen víctimes més fàcils."
            },
            {
                "id": "B",
                "text": "Acord extrajudicial",
                "impact_self": {"cash": -15},
                "impact_rival": {},
                "narration": "L'acord es firma en silenci. 15 milions a canvi que desapareguin. El teu CFO ho anomena \"el cost de fer negocis a Amèrica\". Els accionistes ni se n'assabenten."
            },
            {
                "id": "C",
                "text": "Publicar les patents com a codi obert",
                "impact_self": {"imagen": 15, "valor_accion": -10},
                "impact_rival": {"tension_social": -3},
                "narration": "Les patents passen a domini públic. El patent troll perd tota base legal. La comunitat de codi obert celebra. Els inversors, no tant."
            }
        ]
    },
    {
        "id": "influencer_viral_critica",
        "phase": 1,
        "role": "ceo",
        "title": "La Tempesta Viral",
        "context": "Un influencer amb 20 milions de seguidors ha publicat un vídeo viral denunciant les condicions laborals a la planta de Nexus. El vídeo té 50 milions de reproduccions i el teu departament de comunicació està paralitzat. L'etiqueta #BoicotNexus és trending topic mundial.",
        "options": [
            {
                "id": "A",
                "text": "Convidar l'influencer a la planta",
                "impact_self": {"imagen": 10, "cash": -5},
                "impact_rival": {},
                "narration": "La visita a la planta dura 4 hores. L'influencer publica un segon vídeo: \"M'havia equivocat.\" 30 milions de reproduccions. La crisi es converteix en oportunitat."
            },
            {
                "id": "B",
                "text": "Comunicat oficial desmentint",
                "impact_self": {"imagen": -5},
                "impact_rival": {},
                "narration": "El comunicat corporatiu sona al que és: llenguatge legal fred. Els comentaris s'omplen de memes. La crisi s'allarga dues setmanes més."
            },
            {
                "id": "C",
                "text": "Demandar per difamació",
                "impact_self": {"imagen": -15, "cash": -10},
                "impact_rival": {"tension_social": 8},
                "narration": "La demanda genera l'efecte Streisand perfecte. Ara tothom coneix el vídeo. L'influencer recapta 2 milions per a la seva defensa legal en 24 hores."
            }
        ]
    },
    {
        "id": "espionaje_industrial",
        "phase": 2,
        "role": "ceo",
        "title": "El Talp",
        "context": "Contraintel·ligència corporativa ha identificat un enginyer sènior que fa 6 mesos que passa informació a Shenzhen Dynamics. El mal ja està fet: tenen accés al teu full de ruta dels pròxims 3 anys. La pregunta no és què has perdut, sinó què fas ara.",
        "options": [
            {
                "id": "A",
                "text": "Acomiadar i demandar el talp",
                "impact_self": {"moral_interna": -10, "riesgo_regulatorio": 5},
                "impact_rival": {"tension_social": 3},
                "narration": "La detenció a l'oficina es grava amb 4 mòbils. El vídeo arriba als informatius. Els empleats miren els companys amb desconfiança. La paranoia corroeix la planta del 22@."
            },
            {
                "id": "B",
                "text": "Desinformació (alimentar dades falses)",
                "impact_self": {"cash": -10, "nivel_tech": 1},
                "impact_rival": {},
                "narration": "Durant 3 mesos alimentes el talp amb un full de ruta fictici. Shenzhen Dynamics inverteix 200 milions en una direcció equivocada. L'art de la guerra corporativa."
            },
            {
                "id": "C",
                "text": "Oferir amnistia a canvi d'informació",
                "impact_self": {"moral_interna": -5},
                "impact_rival": {},
                "narration": "L'enginyer ho confessa tot: noms, contactes, diners rebuts. La xarxa d'espionatge es desmantella. Però la plantilla es pregunta: es pot trair i quedar impune?"
            }
        ]
    },
    {
        "id": "desastre_ambiental_ia",
        "phase": 2,
        "role": "ceo",
        "title": "La Petjada Invisible",
        "context": "Un informe filtrat revela que els centres de dades de Nexus consumeixen més aigua que tota la ciutat de Girona. Els reguladors europeus obren una investigació i Greenpeace desplega activistes davant la teva seu. El cost ambiental de la IA ja no és un secret.",
        "options": [
            {
                "id": "A",
                "text": "Transició a energia 100% renovable",
                "impact_self": {"cash": -40, "imagen": 20},
                "impact_rival": {"aprobacion": 5},
                "narration": "La inversió en renovables transforma la imatge de Nexus. Els panells solars cobreixen 50 hectàrees. El cost és brutal però la premsa mundial aplaudeix. Time: \"El gegant verd digital.\""
            },
            {
                "id": "B",
                "text": "Pla de compensació parcial",
                "impact_self": {"cash": -15, "imagen": 5},
                "impact_rival": {},
                "narration": "Crèdits de carboni, arbres plantats a Borneo i un comunicat de premsa brillant. Els ambientalistes ho anomenen greenwashing. Els inversors respiren alleujats."
            },
            {
                "id": "C",
                "text": "Ignorar i fer lobby contra la regulació",
                "impact_self": {"riesgo_regulatorio": 10, "imagen": -10},
                "impact_rival": {"legitimidad": -5},
                "narration": "Els lobbistes de Brussel·les treballen hores extra. La regulació es retarda un any. Però les fotos de rius secs al costat de centres de dades de Nexus circulen per totes les xarxes."
            }
        ]
    },
    {
        "id": "oferta_compra_hostil",
        "phase": 2,
        "role": "ceo",
        "title": "El Tauró",
        "context": "Un fons sobirà d'Orient Mitjà ofereix comprar el 51% de Nexus Technologies a un preu un 40% superior al mercat. La junta directiva està dividida: els accionistes volen vendre, però l'operació posaria el control de la IA més avançada del món en mans d'un govern autoritari.",
        "options": [
            {
                "id": "A",
                "text": "Acceptar l'oferta",
                "impact_self": {"cash": 80, "valor_accion": 50, "moral_interna": -20},
                "impact_rival": {"legitimidad": -15, "tension_social": 10},
                "narration": "La venda es tanca en 48 hores. Els nous propietaris envien \"observadors\" a la seu de Barcelona. Tres directius dimiteixen el primer dia. La sobirania tecnològica d'Europa canvia de mans."
            },
            {
                "id": "B",
                "text": "Contraproposta (minoria sense control)",
                "impact_self": {"cash": 30, "valor_accion": 15},
                "impact_rival": {},
                "narration": "El fons accepta un 20% sense seient al consell. Els diners arriben sense perdre el control. Un equilibri precari que depèn de la bona voluntat de les dues parts."
            },
            {
                "id": "C",
                "text": "Rebutjar públicament",
                "impact_self": {"imagen": 15, "valor_accion": -20},
                "impact_rival": {"aprobacion": 5},
                "narration": "El comunicat: \"Nexus Technologies no està en venda.\" La borsa castiga amb una caiguda del 12%. Però els empleats aplaudeixen i Europa respira. La sobirania té un preu."
            }
        ]
    },
    {
        "id": "exodo_talento_global",
        "phase": 3,
        "role": "ceo",
        "title": "La Gran Migració del Talent",
        "context": "Amb l'AGI a l'horitzó, els millors investigadors del món volen treballar a Nexus, però els governs també volen retenir els seus ciutadans. La Xina prohibeix l'emigració d'experts en IA. Els EUA ofereixen visats exprés. Barcelona podria convertir-se en la capital mundial del talent o perdre-ho tot.",
        "options": [
            {
                "id": "A",
                "text": "Campus global (fitxar els millors)",
                "requires": "cash >= 50",
                "impact_self": {"cash": -50, "nivel_tech": 2, "moral_interna": 10},
                "impact_rival": {"tension_social": 5},
                "narration": "500 dels millors cervells del planeta aterren a Barcelona en 3 mesos. Els lloguers es disparen. Les universitats locals perden professors. Nexus és ara més poderosa que la majoria d'estats."
            },
            {
                "id": "B",
                "text": "Programa de formació local",
                "impact_self": {"cash": -20, "imagen": 10},
                "impact_rival": {"aprobacion": 5},
                "narration": "El programa NexusAcademy forma 2.000 enginyers catalans en 18 mesos. No són els millors del món, però són locals, lleials i agraïts. La premsa ho aplaudeix."
            },
            {
                "id": "C",
                "text": "IA que substitueix investigadors",
                "impact_self": {"nivel_tech": 1, "moral_interna": -15},
                "impact_rival": {},
                "narration": "La IA de Nexus ara dissenya la seva pròpia evolució. Els investigadors humans es converteixen en supervisors. Un Nobel de Física dimiteix amb una carta: \"Ja no em necessiten.\""
            }
        ]
    },
    {
        "id": "red_electrica_colapso",
        "phase": 3,
        "role": "ceo",
        "title": "L'Apagada",
        "context": "Els centres de dades de Nexus consumeixen el 15% de l'electricitat d'Espanya. Una fallada en cascada deixa sense llum Barcelona durant 18 hores. Els hospitals funcionen amb generadors. La població exigeix respostes i el govern amenaça amb tallar el subministrament a Nexus.",
        "options": [
            {
                "id": "A",
                "text": "Construir central nuclear pròpia",
                "requires": "cash >= 60",
                "impact_self": {"cash": -60, "riesgo_regulatorio": 15, "valor_accion": 20},
                "impact_rival": {"tension_social": 15},
                "narration": "La proposta d'una central nuclear corporativa apareix a tots els informatius. Mig món ho veu com a progrés, l'altra meitat com la distopia final. El regulador no sap què fer."
            },
            {
                "id": "B",
                "text": "Reduir consum (eficiència extrema)",
                "impact_self": {"cash": -20, "imagen": 10},
                "impact_rival": {},
                "narration": "Els enginyers optimitzen cada watt. El consum baixa un 30% però la capacitat de computació també. Un sacrifici que la premsa aplaudeix però la borsa castiga."
            },
            {
                "id": "C",
                "text": "Deslocalitzar centres de dades",
                "impact_self": {"cash": -15, "imagen": -10},
                "impact_rival": {"paro_white_collar": 3},
                "narration": "Els centres de dades es traslladen a Islàndia, Noruega i Quebec. Barcelona perd 800 llocs de treball tècnics. L'electricitat torna però l'orgull tecnològic català s'apaga."
            }
        ]
    },
    {
        "id": "ia_justicia_predictiva",
        "phase": 3,
        "role": "ceo",
        "title": "El Jutge de Silici",
        "context": "La IA judicial de Nexus prediu el resultat de judicis amb un 94% de precisió i diversos països volen implementar-la. Els advocats protesten, els jutges dubten, però les dades són irrefutables: els humans són més lents, més cars i més esbiaixats.",
        "options": [
            {
                "id": "A",
                "text": "Desplegar globalment",
                "requires": "nivel_tech >= 7",
                "impact_self": {"cash": 40, "valor_accion": 30, "riesgo_regulatorio": 20},
                "impact_rival": {"legitimidad": -10, "tension_social": 10},
                "narration": "El primer judici dictat per IA té lloc a Singapur. L'acusat és absolt en 47 minuts. Els advocats de tot el món actualitzen els seus currículums. La justícia canvia per sempre."
            },
            {
                "id": "B",
                "text": "Només com a eina de suport",
                "impact_self": {"cash": 15, "imagen": 10},
                "impact_rival": {},
                "narration": "La IA assisteix però no decideix. Els jutges la fan servir com una segona opinió invisible. Ningú protesta, ningú aplaudeix. La revolució judicial arriba en silenci."
            },
            {
                "id": "C",
                "text": "Vendre a un consorci públic",
                "impact_self": {"cash": 25, "imagen": 15},
                "impact_rival": {"aprobacion": 5, "legitimidad": 5},
                "narration": "La tecnologia passa a un consorci de 30 països supervisat per l'ONU. Nexus cobra royalties modests però guanya quelcom més valuós: legitimitat global."
            }
        ]
    }
]

# ── New GOV events (Catalan) ─────────────────────────────────────────────────

NEW_GOV_CA = [
    {
        "id": "crisis_vivienda_tech",
        "phase": 1,
        "role": "government",
        "title": "La Bombolla del Silici Català",
        "context": "L'arribada massiva d'enginyers d'IA a Barcelona ha disparat els lloguers un 40% al 22@ i els voltants. Les famílies locals no poden pagar i les protestes es multipliquen. L'ajuntament demana ajuda al govern central mentre els desnonaments s'acumulen.",
        "options": [
            {
                "id": "A",
                "text": "Control de lloguers estricte",
                "impact_self": {"aprobacion": 10, "presupuesto": -15},
                "impact_rival": {"imagen": -5},
                "narration": "La llei de control de lloguers entra en vigor en 48 hores. Els propietaris retiren pisos del mercat. Els lloguers baixen però l'oferta desapareix. Un alleujament temporal amb efectes secundaris."
            },
            {
                "id": "B",
                "text": "Habitatge públic per a desplaçats",
                "impact_self": {"presupuesto": -30, "aprobacion": 5, "legitimidad": 5},
                "impact_rival": {},
                "narration": "El pla de 5.000 habitatges públics triga 2 anys a materialitzar-se. Els afectats agraeixen la intenció però necessiten solucions avui. Els pressupostos pateixen."
            },
            {
                "id": "C",
                "text": "Impost a empreses tech per habitatge",
                "impact_self": {"presupuesto": 20, "legitimidad": -5},
                "impact_rival": {"riesgo_regulatorio": 5, "tension_social": -5},
                "narration": "L'impost del 2% sobre nòmines tech genera 200 milions l'any. Les empreses amenacen amb marxar a Lisboa. Tres startups compleixen l'amenaça. El debat nacional s'encén."
            }
        ]
    },
    {
        "id": "fake_news_ia",
        "phase": 1,
        "role": "government",
        "title": "La Fàbrica de Mentides",
        "context": "Una xarxa de bots alimentats per IA genera desinformació massiva sobre la política del govern. Les eleccions municipals són a 3 mesos i les enquestes es desplomen. El CNI ha identificat l'origen però no pot actuar sense revelar els seus mètodes de vigilància.",
        "options": [
            {
                "id": "A",
                "text": "Llei d'emergència contra la desinformació",
                "impact_self": {"aprobacion": 5, "legitimidad": -10},
                "impact_rival": {"tension_social": 5},
                "narration": "La llei s'aprova per decret. Els bots desapareixen però també diversos mitjans independents cauen sota el nou filtre. Freedom House rebaixa la puntuació d'Espanya en llibertat de premsa."
            },
            {
                "id": "B",
                "text": "Campanya d'alfabetització digital",
                "impact_self": {"presupuesto": -15, "aprobacion": 3},
                "impact_rival": {},
                "narration": "La campanya \"Pensa Abans de Compartir\" arriba a 10 milions de llars. L'impacte és modest: els bots generen contingut més ràpid del que la gent aprèn a filtrar-lo."
            },
            {
                "id": "C",
                "text": "Exigir a Nexus que detecti els seus propis bots",
                "impact_self": {"legitimidad": 5},
                "impact_rival": {"riesgo_regulatorio": 10, "imagen": -5},
                "narration": "Nexus rep l'ordre judicial: investigar si la seva pròpia tecnologia alimenta la desinformació. Tres setmanes després, l'informe confirma que sí. La premsa exigeix responsabilitats."
            }
        ]
    },
    {
        "id": "exodo_rural_tech",
        "phase": 1,
        "role": "government",
        "title": "L'Espanya Buida 2.0",
        "context": "Els joves de zones rurals migren massivament a Barcelona buscant feina al sector tech. Els pobles es queden sense serveis bàsics. El mapa d'Espanya es divideix en dos: les ciutats que creixen i l'interior que agonitza. Els alcaldes rurals demanen un pla urgent.",
        "options": [
            {
                "id": "A",
                "text": "Hub tecnològic rural (descentralitzar)",
                "impact_self": {"presupuesto": -25, "aprobacion": 8},
                "impact_rival": {"imagen": 5},
                "narration": "Tres pobles de Terol reben fibra òptica i un campus satèl·lit de Nexus. En 2 anys, la població s'estabilitza. Un èxit modest que necessita escala per funcionar."
            },
            {
                "id": "B",
                "text": "Subsidis per a retenció rural",
                "impact_self": {"presupuesto": -15, "aprobacion": 3},
                "impact_rival": {},
                "narration": "Els subsidis de 500€/mes retenen alguns joves però la majoria prefereix les oportunitats de la ciutat. Els diners es gasten sense revertir la tendència."
            },
            {
                "id": "C",
                "text": "Concentrar la inversió a les ciutats",
                "impact_self": {"presupuesto": 10, "aprobacion": -5, "legitimidad": -5},
                "impact_rival": {},
                "narration": "L'aposta per les ciutats és eficient però cruel. 200 pobles perden el metge, l'escola i l'esperança. Un senador rural plora al Parlament. Les càmeres ho graven."
            }
        ]
    },
    {
        "id": "huelga_general_transportistas",
        "phase": 2,
        "role": "government",
        "title": "Les Carreteres en Flames",
        "context": "Els transportistes convoquen vaga indefinida després de l'anunci dels drons de càrrega de Nexus. Les autopistes estan bloquejades, els supermercats comencen a quedar-se sense productes i la pressió social és insuportable. L'exèrcit espera ordres.",
        "options": [
            {
                "id": "A",
                "text": "Enviar l'exèrcit (desbloquejar)",
                "impact_self": {"tension_social": 15, "aprobacion": -10, "legitimidad": -10},
                "impact_rival": {},
                "narration": "Els tancs a la M-30 són la imatge de l'any. La vaga es trenca en 3 dies però les ferides trigaran dècades a tancar-se. Espanya no oblidarà mai les fotos."
            },
            {
                "id": "B",
                "text": "Negociació amb pla de transició",
                "impact_self": {"presupuesto": -30, "tension_social": -5, "aprobacion": 5},
                "impact_rival": {},
                "narration": "La taula de negociació dura 5 dies. L'acord: reconversió professional garantida per a tots els transportistes menors de 55 anys. Costós però civilitzat."
            },
            {
                "id": "C",
                "text": "Prohibir drons de càrrega (moratòria)",
                "impact_self": {"aprobacion": 5, "legitimidad": 5},
                "impact_rival": {"valor_accion": -20, "riesgo_regulatorio": 10},
                "narration": "La moratòria de 2 anys paralitza els plans de Nexus. Els transportistes celebren. La borsa castiga. Europa es pregunta si Espanya ha triat el passat."
            }
        ]
    },
    {
        "id": "crisis_pensiones_ia",
        "phase": 2,
        "role": "government",
        "title": "La Bomba de les Pensions",
        "context": "Amb el 25% de treballadors desplaçats per la IA, les cotitzacions a la Seguretat Social han caigut un 30%. El sistema de pensions és matemàticament insostenible en 18 mesos. Els jubilats surten al carrer cada dilluns. La pressió és insuportable.",
        "options": [
            {
                "id": "A",
                "text": "Impost a l'automatització per a pensions",
                "impact_self": {"presupuesto": 25, "aprobacion": 5},
                "impact_rival": {"riesgo_regulatorio": 15, "valor_accion": -15},
                "narration": "Cada robot que substitueix un humà paga l'equivalent a les seves cotitzacions. Nexus anomena l'impost \"el fre al progrés\". Els jubilats l'anomenen \"justícia\"."
            },
            {
                "id": "B",
                "text": "Reformar l'edat de jubilació (72 anys)",
                "impact_self": {"presupuesto": 15, "aprobacion": -15, "tension_social": 10},
                "impact_rival": {},
                "narration": "La reforma s'aprova a les 3 de la matinada amb l'oposició cridant \"traïció\". Els espanyols de 65 anys descobreixen que els queden 7 anys més. Les enquestes es desplomen."
            },
            {
                "id": "C",
                "text": "Fons sobirà amb royalties d'IA",
                "impact_self": {"presupuesto": -10, "legitimidad": 5},
                "impact_rival": {"cash": -10},
                "narration": "El Fons Sobirà de Transició Digital neix amb l'1% de tots els ingressos d'IA. Els rendiments arribaran en 5 anys. Els jubilats d'avui necessiten menjar demà."
            }
        ]
    },
    {
        "id": "autonomias_rebelion",
        "phase": 2,
        "role": "government",
        "title": "La Fractura Territorial",
        "context": "Catalunya i el País Basc exigeixen competències exclusives sobre regulació d'IA al seu territori. Madrid s'hi nega. El conflicte territorial, adormit durant anys, ressorgeix amb força alimentat per l'economia digital. Les banderes tornen als balcons.",
        "options": [
            {
                "id": "A",
                "text": "Centralitzar la regulació d'IA",
                "impact_self": {"legitimidad": -10, "tension_social": 10},
                "impact_rival": {"riesgo_regulatorio": -5},
                "narration": "La llei de regulació centralitzada s'aprova amb els vots del PP i Vox. Catalunya anuncia recurs davant el Constitucional. Els manifestants omplen la Via Laietana de Barcelona."
            },
            {
                "id": "B",
                "text": "Model federal (competències compartides)",
                "impact_self": {"legitimidad": 5, "presupuesto": -10},
                "impact_rival": {},
                "narration": "El pacte territorial és històric: regulació compartida entre Estat i autonomies. Els juristes l'anomenen \"la millor solució a un problema sense solució\". Ningú n'està content, tothom coopera."
            },
            {
                "id": "C",
                "text": "Delegar a la UE",
                "impact_self": {"legitimidad": -5, "aprobacion": -3},
                "impact_rival": {"riesgo_regulatorio": 5},
                "narration": "Espanya remet la qüestió a Brussel·les. Les autonomies acusen el govern de covardia. La UE triga 2 anys a respondre. Mentrestant, la regulació és terra de ningú."
            }
        ]
    },
    {
        "id": "referendum_ia_gobernanza",
        "phase": 3,
        "role": "government",
        "title": "La Democràcia Digital",
        "context": "Un moviment ciutadà amb 3 milions de signatures exigeix un referèndum: ha de participar la IA en la presa de decisions polítiques? Les enquestes estan dividides al 50%. Els constitucionalistes adverteixen que és una línia vermella democràtica.",
        "options": [
            {
                "id": "A",
                "text": "Convocar el referèndum",
                "impact_self": {"legitimidad": 10, "tension_social": -5},
                "impact_rival": {"riesgo_regulatorio": 10},
                "narration": "El referèndum es convoca per al 15 d'octubre. La campanya divideix famílies, amics i partits. Per primera vegada, la humanitat decideix formalment si vol compartir el poder amb les màquines."
            },
            {
                "id": "B",
                "text": "Comissió tècnica (no vinculant)",
                "impact_self": {"legitimidad": -5, "aprobacion": -5},
                "impact_rival": {},
                "narration": "La comissió de 30 experts es reuneix durant 6 mesos. L'informe de 500 pàgines diu \"depèn\". Els moviments ciutadans parlen de \"segrest democràtic\"."
            },
            {
                "id": "C",
                "text": "Prohibir constitucionalment la IA al govern",
                "impact_self": {"legitimidad": 5, "tension_social": -3},
                "impact_rival": {"riesgo_regulatorio": 5, "imagen": -5},
                "narration": "L'esmena constitucional s'aprova amb el 80% dels vots: \"Cap intel·ligència no humana exercirà funcions de govern.\" Els advocats debaten durant dècades què significa exactament \"funcions de govern\"."
            }
        ]
    },
    {
        "id": "colapso_sistema_educativo",
        "phase": 3,
        "role": "government",
        "title": "L'Escola Obsoleta",
        "context": "El 70% de les carreres universitàries ja no tenen sortida laboral gràcies a la IA. Els estudiants deixen les aules massivament. Les universitats demanen rescat públic. El sistema educatiu dissenyat al segle XIX agonitza davant la realitat del segle XXI.",
        "options": [
            {
                "id": "A",
                "text": "Redissenyar tot el sistema educatiu",
                "impact_self": {"presupuesto": -40, "aprobacion": 5, "legitimidad": 10},
                "impact_rival": {},
                "narration": "La \"Revolució Educativa\" és el projecte més ambiciós del govern. Nous currículums, formació en IA des de primària i 200.000 professors reciclats. El cost és astronòmic però el futur ho exigeix."
            },
            {
                "id": "B",
                "text": "Aliança publicoprivada amb Nexus",
                "impact_self": {"presupuesto": -10, "aprobacion": 3},
                "impact_rival": {"imagen": 10, "cash": -10},
                "narration": "Nexus Academy forma 50.000 estudiants l'any amb currículums dissenyats per IA. Els crítics ho anomenen adoctrinament corporatiu. Els pares ho anomenen oportunitats per als seus fills."
            },
            {
                "id": "C",
                "text": "Tancar universitats no viables",
                "impact_self": {"presupuesto": 20, "aprobacion": -10, "tension_social": 10},
                "impact_rival": {},
                "narration": "Quinze universitats tanquen en un any. 40.000 professors queden sense feina. Les ciutats universitàries agonitzen. Però els pressupostos respiren i el sistema que sobreviu és més eficient."
            }
        ]
    },
    {
        "id": "migracion_climatica_ia",
        "phase": 3,
        "role": "government",
        "title": "Els Refugiats de l'Algoritme",
        "context": "Una combinació de crisi climàtica i automatització provoca una onada migratòria sense precedents: 2 milions de persones del nord d'Àfrica arriben a les costes espanyoles en 6 mesos. Els centres d'acollida estan desbordats. La IA de Nexus podria gestionar la crisi, però a quin preu humà.",
        "options": [
            {
                "id": "A",
                "text": "Acollida massiva amb gestió per IA",
                "impact_self": {"presupuesto": -35, "aprobacion": -5, "legitimidad": 10},
                "impact_rival": {"imagen": 5},
                "narration": "La IA de Nexus gestiona la distribució de refugiats per municipis. És eficient, impersonal i estadísticament òptima. Els alcaldes obeeixen l'algoritme. Els refugiats són números en una base de dades que els salva la vida."
            },
            {
                "id": "B",
                "text": "Quotes controlades",
                "impact_self": {"presupuesto": -15, "aprobacion": 3},
                "impact_rival": {},
                "narration": "El sistema de quotes mensualitza l'arribada. És ordenat, previsible i cruel amb els que esperen a l'altre costat de l'Estret. Un compromís que no satisfà ningú però funciona."
            },
            {
                "id": "C",
                "text": "Mur tecnològic (vigilància fronterera)",
                "impact_self": {"aprobacion": 5, "legitimidad": -15, "tension_social": 5},
                "impact_rival": {"cash": -5},
                "narration": "Drons, sensors i IA de reconeixement facial segellen la frontera. Les imatges de famílies repel·lides circulen per les xarxes. Amnistia Internacional emet un informe demolidor. La UE mira cap a un altre costat."
            }
        ]
    }
]


def main():
    # Load existing Catalan files
    ceo_path = DATA / "ca" / "ceo_events.json"
    gov_path = DATA / "ca" / "government_events.json"

    with open(ceo_path, "r", encoding="utf-8") as f:
        ceo_ca = json.load(f)
    with open(gov_path, "r", encoding="utf-8") as f:
        gov_ca = json.load(f)

    print(f"CEO CA before: {len(ceo_ca)} events")
    print(f"GOV CA before: {len(gov_ca)} events")

    # Verify no duplicates
    existing_ceo_ids = {e["id"] for e in ceo_ca}
    existing_gov_ids = {e["id"] for e in gov_ca}

    for ev in NEW_CEO_CA:
        assert ev["id"] not in existing_ceo_ids, f"Duplicate CEO id: {ev['id']}"
    for ev in NEW_GOV_CA:
        assert ev["id"] not in existing_gov_ids, f"Duplicate GOV id: {ev['id']}"

    # Append
    ceo_ca.extend(NEW_CEO_CA)
    gov_ca.extend(NEW_GOV_CA)

    # Save
    with open(ceo_path, "w", encoding="utf-8") as f:
        json.dump(ceo_ca, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(gov_path, "w", encoding="utf-8") as f:
        json.dump(gov_ca, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"CEO CA after:  {len(ceo_ca)} events")
    print(f"GOV CA after:  {len(gov_ca)} events")
    print("Done.")


if __name__ == "__main__":
    main()
