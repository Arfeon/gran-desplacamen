"""Script to generate additional Government events (batch 2) + crisis events."""
import json
from pathlib import Path
from collections import Counter

# ═══════════════════════ MORE GOV EVENTS ═══════════════════════
MORE_GOV_EVENTS = [
    # Phase 1 additions
    {
        "id": "startup_publica_incubadora",
        "phase": 1, "role": "government",
        "title": "La Incubadora Pública",
        "context": "El ministerio de industria propone crear una incubadora pública de startups de IA. Las universidades están a favor, la patronal lo ve como competencia desleal.",
        "options": [
            {"id": "A", "text": "Incubadora con financiación pública", "impact_self": {"presupuesto": -20, "legitimidad": 5, "paro_white_collar": -2}, "impact_rival": {}, "narration": "50 startups nacen el primer año. 10 sobreviven. 3 se convierten en unicornios. El ROI es incalculable pero el ministerio ya no tiene que pedir permiso a Silicon Valley."},
            {"id": "B", "text": "Partnership público-privado", "impact_self": {"presupuesto": -10}, "impact_rival": {"cash": -5}, "narration": "Las universidades aportan talento, las empresas aportan capital, el gobierno aporta burocracia. El modelo funciona a trompicones. Un periodista lo llama \"el OpenAI a la española\"."},
            {"id": "C", "text": "Dejar al sector privado", "impact_self": {}, "impact_rival": {}, "narration": "Sin apoyo público, las startups españolas buscan financiación en Londres y Nueva York. Las mejores ideas nacen aquí y crecen allí. La innovación sale del país en business class."}
        ]
    },
    {
        "id": "ley_transparencia_algoritmica",
        "phase": 1, "role": "government",
        "title": "Caja Negra Algorítmica",
        "context": "Los algoritmos que deciden créditos, seguros y empleo son opacos. Los ciudadanos no saben por qué un algoritmo les deniega una hipoteca. La UE exige transparencia.",
        "options": [
            {"id": "A", "text": "Ley de explicabilidad obligatoria", "impact_self": {"legitimidad": 10, "presupuesto": -10}, "impact_rival": {"riesgo_regulatorio": 10}, "narration": "Toda decisión algorítmica debe ser explicable en lenguaje humano. Las empresas contratan a 5.000 \"traductores de algoritmos\". Un nuevo empleo que nadie imaginó."},
            {"id": "B", "text": "Registro público de algoritmos", "impact_self": {"legitimidad": 5, "presupuesto": -5}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "El registro nacional de algoritmos recibe 10.000 inscripciones el primer año. Nadie los lee. Pero cuando un algoritmo discrimina, alguien puede ir al registro y buscar la evidencia."},
            {"id": "C", "text": "Autorregulación del sector", "impact_self": {"aprobacion": -5}, "impact_rival": {}, "narration": "Las empresas prometen ser transparentes. Un año después, un estudio independiente revela que el 90% de los algoritmos siguen siendo cajas negras. La autorregulación es un oxímoron."}
        ]
    },
    {
        "id": "salario_minimo_ia_debate",
        "phase": 1, "role": "government",
        "title": "El Salario Mínimo en la Era IA",
        "context": "Los sindicatos piden subir el salario mínimo un 30% para compensar el aumento del coste de vida. Las empresas dicen que automatizarán más si sube.",
        "options": [
            {"id": "A", "text": "Subida del 30% (firme)", "impact_self": {"aprobacion": 15, "presupuesto": -5}, "impact_rival": {"cash": -10}, "narration": "El salario mínimo sube a 1.500€. Las empresas de baja cualificación automatizan al triple de velocidad. Los que mantienen el empleo viven mejor. Los que lo pierden, mucho peor."},
            {"id": "B", "text": "Subida del 10% + bonos formativos", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "La subida moderada se complementa con bonos de 2.000€ para formación tecnológica. Un compromiso que no emociona a nadie pero que funciona en las estadísticas."},
            {"id": "C", "text": "Congelar salario mínimo", "impact_self": {"aprobacion": -10, "tension_social": 10}, "impact_rival": {"cash": 5}, "narration": "La congelación salarial con inflación al 4% es una bajada de hecho. Los trabajadores de hostelería y comercio hacen cuentas cada noche. Los números no salen. La frustración crece."}
        ]
    },
    {
        "id": "cooperacion_china_ia",
        "phase": 1, "role": "government",
        "title": "El Abrazo del Dragón",
        "context": "China ofrece un acuerdo de cooperación tecnológica: acceso a su infraestructura de IA a cambio de datos de usuarios europeos. EE.UU. presiona para que España rechace.",
        "options": [
            {"id": "A", "text": "Aceptar la cooperación china", "impact_self": {"legitimidad": -10, "presupuesto": 20}, "impact_rival": {"nivel_tech": 1}, "narration": "El acuerdo se firma en Pekín. Washington cancela una cumbre bilateral. La tecnología china inunda los servicios públicos. El Congreso de EE.UU. añade a España a su \"lista de preocupaciones\"."},
            {"id": "B", "text": "Acuerdo limitado sin datos personales", "impact_self": {"presupuesto": 10}, "impact_rival": {}, "narration": "Solo cooperación en I+D académica, sin acceso a datos. China acepta a regañadientes. EE.UU. frunce el ceño pero no sanciona. Un equilibrio geopolítico delicado."},
            {"id": "C", "text": "Rechazar y alinearse con EE.UU.", "impact_self": {"legitimidad": 5, "presupuesto": -10}, "impact_rival": {}, "narration": "El rechazo recibe aplausos de Washington y represalias comerciales de Pekín. Los aranceles chinos suben un 20% para productos españoles. Las exportaciones de aceite de oliva caen un 30%."}
        ]
    },
    # Phase 2 additions
    {
        "id": "ley_derecho_desconexion",
        "phase": 2, "role": "government",
        "title": "El Derecho a Desconectar",
        "context": "La hiperconectividad agrava la crisis de salud mental. Un movimiento ciudadano exige el \"derecho a desconectar\": zonas y horarios libres de tecnología, por ley.",
        "options": [
            {"id": "A", "text": "Ley de desconexión laboral + espacios", "impact_self": {"presupuesto": -10, "aprobacion": 15, "legitimidad": 10}, "impact_rival": {"cash": -5}, "narration": "Prohibido enviar emails laborales después de las 18h. Los parques se declaran zonas sin wifi. Los niños juegan en la calle por primera vez en años. La productividad cae un 2%. La felicidad sube un 15%."},
            {"id": "B", "text": "Campañas de concienciación", "impact_self": {"presupuesto": -5, "aprobacion": 5}, "impact_rival": {}, "narration": "\"Desconecta para reconectar\" dice el anuncio de TVE. Los ciudadanos lo ven en el móvil antes de dormir. La ironía es evidente. El impacto, nulo."},
            {"id": "C", "text": "No regular (libertad individual)", "impact_self": {"tension_social": 5}, "impact_rival": {}, "narration": "Sin regulación, la hiperconectividad se normaliza. Los niños de 6 años pasan 8 horas con pantalla. Los pediatras alertan de una generación con atención de pez. Nadie escucha más de 30 segundos."}
        ]
    },
    {
        "id": "deuda_tech_soberana",
        "phase": 2, "role": "government",
        "trigger": "presupuesto < 50",
        "title": "La Deuda Tecnológica Soberana",
        "context": "El Estado ha gastado tanto en transición tecnológica que la deuda supera el 150% del PIB. El FMI exige ajustes. Los ciudadanos exigen servicios. No se puede contentar a todos.",
        "options": [
            {"id": "A", "text": "Austeridad tech (recortar innovación)", "impact_self": {"presupuesto": 30, "aprobacion": -10, "paro_white_collar": 3}, "impact_rival": {}, "narration": "Los centros de investigación cierran. Los ingenieros emigran. La deuda baja pero el futuro tecnológico se hipoteca. Un economista dice: \"Hemos cortado las alas para pagar la jaula.\""},
            {"id": "B", "text": "Impuesto extraordinario de solidaridad", "impact_self": {"presupuesto": 25, "aprobacion": 5, "tension_social": -5}, "impact_rival": {"cash": -15}, "narration": "Las 100 mayores fortunas pagan un 5% extraordinario durante 3 años. Algunos se van a Portugal. La mayoría paga gruñendo. La recaudación permite mantener I+D y servicios sociales."},
            {"id": "C", "text": "Reestructuración de deuda con UE", "impact_self": {"presupuesto": 20, "legitimidad": -5}, "impact_rival": {}, "narration": "La UE acepta reestructurar la deuda a 50 años a cambio de reformas. Es un rescate disfrazado. Los periódicos alemanes lo llaman \"el segundo rescate español\". Duele pero respira."}
        ]
    },
    {
        "id": "eutanasia_laboral",
        "phase": 2, "role": "government",
        "title": "Jubilación a los 50",
        "context": "Millones de trabajadores mayores de 50 años son \"inempleable\" tecnológicos. Demasiado jóvenes para jubilarse, demasiado viejos para reconvertirse. El limbo laboral.",
        "options": [
            {"id": "A", "text": "Prejubilación tech a los 50", "impact_self": {"presupuesto": -35, "aprobacion": 10, "tension_social": -10, "paro_white_collar": -3, "paro_blue_collar": -3}, "impact_rival": {}, "narration": "5 millones de personas se jubilan anticipadamente con el 70% de su último salario. Las calles se llenan de gente de 50 años sin propósito. Algunos se reinventan como artesanos, mentores o abuelos a tiempo completo."},
            {"id": "B", "text": "Programas de mentoring inverso", "impact_self": {"presupuesto": -15, "aprobacion": 5, "paro_white_collar": -1}, "impact_rival": {}, "narration": "Los veteranos enseñan experiencia a los jóvenes; los jóvenes enseñan tecnología a los veteranos. El programa funciona en el 30% de los casos. Es poco pero es más de lo esperado."},
            {"id": "C", "text": "No intervenir (darwinismo laboral)", "impact_self": {"tension_social": 15, "paro_white_collar": 3, "aprobacion": -10}, "impact_rival": {}, "narration": "Los mayores de 50 desaparecen de las estadísticas de empleo: \"desanimados\". No buscan porque saben que no encontrarán. Una generación entera se vuelve invisible."}
        ]
    },
    {
        "id": "energia_ia_racionamiento",
        "phase": 2, "role": "government",
        "title": "Apagón de IA",
        "context": "El consumo eléctrico de los data centers ha provocado cortes de suministro en 3 ciudades. La red eléctrica no da abasto. Hay que elegir: ciudadanos o servidores.",
        "options": [
            {"id": "A", "text": "Racionar energía a data centers", "impact_self": {"aprobacion": 10, "legitimidad": 10}, "impact_rival": {"cash": -20, "nivel_tech": -1}, "narration": "Los data centers funcionan al 60% de capacidad. Los servicios de IA se ralentizan. Los hospitales no sufren apagones. Las empresas tech amenazan con deslocalizar. \"Id\" responde la ministra."},
            {"id": "B", "text": "Inversión de emergencia en red", "impact_self": {"presupuesto": -30, "aprobacion": 5}, "impact_rival": {}, "narration": "La red eléctrica se refuerza en 18 meses con líneas de alta tensión y almacenamiento. El coste es brutal pero los apagones desaparecen. La transición energética duele."},
            {"id": "C", "text": "Cortes rotativos para ciudadanos", "impact_self": {"aprobacion": -20, "tension_social": 20, "legitimidad": -15}, "impact_rival": {}, "narration": "Los ciudadanos sufren cortes de 2 horas diarias mientras los data centers brillan 24/7. Las redes se llenan de vídeos de familias cenando a la luz de velas. El gobierno pierde toda credibilidad."}
        ]
    },
    {
        "id": "refugiados_tech_paises_pobres",
        "phase": 2, "role": "government",
        "title": "Los Nuevos Refugiados",
        "context": "La automatización en fábricas asiáticas ha dejado a 200 millones de personas sin empleo. Las migraciones masivas hacia Europa se intensifican. Los barcos llegan cada día.",
        "options": [
            {"id": "A", "text": "Acogida + reconversión laboral", "impact_self": {"presupuesto": -25, "aprobacion": -5, "legitimidad": 10, "tension_social": 5}, "impact_rival": {}, "narration": "200.000 refugiados tecnológicos se instalan en España. Los centros de acogida se llenan. Los programas de formación están al límite. La solidaridad compite con el miedo en cada barrio."},
            {"id": "B", "text": "Ayuda en origen (no recibir)", "impact_self": {"presupuesto": -15, "legitimidad": 5}, "impact_rival": {}, "narration": "España financia programas de reconversión en Bangladesh y Vietnam. El dinero llega pero las personas siguen viniendo. La ayuda en origen es necesaria pero insuficiente."},
            {"id": "C", "text": "Vallas más altas (fortress Europe)", "impact_self": {"aprobacion": 10, "legitimidad": -15, "tension_social": -5}, "impact_rival": {}, "narration": "Las vallas se refuerzan. Los muros crecen. Los ahogamientos en el Mediterráneo se duplican. Un informe de ACNUR acusa a España de \"complicidad con la muerte\". El gobierno mira para otro lado."}
        ]
    },
    {
        "id": "competencia_ciudades_ia",
        "phase": 2, "role": "government",
        "title": "La Guerra de las Ciudades",
        "context": "Madrid y Barcelona compiten por ser el hub de IA de Europa. Ambas piden al gobierno central financiación exclusiva. Valencia, Bilbao y Málaga se quejan de centralismo tech.",
        "options": [
            {"id": "A", "text": "Barcelona como hub único", "impact_self": {"presupuesto": -20, "aprobacion": -5, "tension_social": 5}, "impact_rival": {}, "narration": "Barcelona recibe todo el apoyo: campus, subvenciones, infraestructura. Madrid convoca protestas. Valencia se siente ignorada. El centralismo tech reproduce los viejos vicios del centralismo político."},
            {"id": "B", "text": "Red distribuida de 5 ciudades", "impact_self": {"presupuesto": -30, "aprobacion": 10, "legitimidad": 5}, "impact_rival": {}, "narration": "Cinco hubs especializados: Barcelona (robótica), Madrid (fintech), Bilbao (industria), Valencia (biotech), Málaga (ciberseguridad). Es caro pero equilibrado. España diversifica en lugar de concentrar."},
            {"id": "C", "text": "No intervenir (competencia libre)", "impact_self": {}, "impact_rival": {}, "narration": "Sin apoyo gubernamental, las ciudades compiten con incentivos fiscales a la baja. Una carrera al fondo que beneficia a las empresas y empobrece a los ayuntamientos."}
        ]
    },
    {
        "id": "obsolescencia_administracion",
        "phase": 2, "role": "government",
        "title": "La Máquina Burocrática",
        "context": "La administración pública sigue usando sistemas de los años 90. Los ciudadanos hacen colas de 3 horas mientras la IA procesa millones de datos en segundos. La modernización es urgente y costosísima.",
        "options": [
            {"id": "A", "text": "Modernización total (big bang)", "impact_self": {"presupuesto": -40, "aprobacion": 15, "legitimidad": 10}, "impact_rival": {}, "narration": "Todos los sistemas se migran en 2 años. El caos durante la transición es épico: 2 meses sin poder hacer la declaración de la renta. Pero cuando funciona, España tiene la administración más ágil de Europa."},
            {"id": "B", "text": "Modernización gradual (5 años)", "impact_self": {"presupuesto": -20, "aprobacion": 5}, "impact_rival": {}, "narration": "Módulo a módulo, servicio a servicio. Es lento y nadie lo nota hasta que un día tu DNI se renueva en 5 minutos en lugar de 5 semanas. La revolución silenciosa."},
            {"id": "C", "text": "Subcontratar a empresa tech", "impact_self": {"presupuesto": -15, "legitimidad": -10}, "impact_rival": {"cash": 10}, "narration": "Una empresa privada gestiona los sistemas del Estado. La eficiencia mejora pero la soberanía digital se compromete. Cuando la empresa sube precios un 200%, el gobierno descubre que no tiene plan B."}
        ]
    },
    # Phase 3 additions
    {
        "id": "ia_justicia_automatica",
        "phase": 3, "role": "government",
        "title": "Justicia Automática",
        "context": "Los juzgados están colapsados con 2 millones de casos pendientes. Una IA podría resolver el 70% de los casos menores automáticamente. Los jueces se dividen entre el alivio y el terror.",
        "options": [
            {"id": "A", "text": "IA para casos menores (automatizar)", "impact_self": {"presupuesto": 15, "legitimidad": -10, "aprobacion": 10}, "impact_rival": {}, "narration": "Los casos de multas, divorcios de mutuo acuerdo y pequeñas reclamaciones se resuelven en 24 horas. La justicia es rápida pero ¿es justa? Un caso de custodia resuelto por IA genera un escándalo nacional."},
            {"id": "B", "text": "IA como asistente judicial obligatoria", "impact_self": {"presupuesto": -10, "legitimidad": 10, "aprobacion": 10}, "impact_rival": {}, "narration": "Cada juez recibe un asistente de IA que prepara expedientes, busca jurisprudencia y sugiere sentencias. El juez decide humanamente con información sobrehumana. El modelo es replicado en 15 países."},
            {"id": "C", "text": "Contratar 5.000 jueces más", "impact_self": {"presupuesto": -30, "aprobacion": 5, "legitimidad": 15}, "impact_rival": {}, "narration": "Las oposiciones de judicatura atraen a 50.000 candidatos. La justicia sigue siendo humana, lenta y costosa. Pero cuando un juez mira a los ojos del acusado, algo ocurre que ningún algoritmo puede replicar."}
        ]
    },
    {
        "id": "moneda_local_digital",
        "phase": 3, "role": "government",
        "title": "Monedas Locales Digitales",
        "context": "Para combatir el colapso económico local, varios municipios crean monedas digitales locales basadas en blockchain. El gobierno central debe decidir si las permite o las prohíbe.",
        "options": [
            {"id": "A", "text": "Legalizar monedas locales", "impact_self": {"legitimidad": 10, "presupuesto": -5, "tension_social": -10}, "impact_rival": {}, "narration": "30 municipios lanzan monedas digitales. La economía local revive: los comercios de barrio facturan un 50% más. El BCE observa con preocupación. El ministerio de economía, con fascinación."},
            {"id": "B", "text": "Regular como complemento al euro", "impact_self": {"legitimidad": 5, "presupuesto": -5}, "impact_rival": {}, "narration": "Las monedas locales operan como bonificaciones canjeables por euros. No son dinero real pero funcionan como tal. Los economistas debaten si es genial o peligroso. Probablemente ambas cosas."},
            {"id": "C", "text": "Prohibir (unidad monetaria)", "impact_self": {"legitimidad": -5, "tension_social": 5, "aprobacion": -5}, "impact_rival": {}, "narration": "La prohibición genera protestas en los municipios afectados. \"No nos dejan ni inventar nuestro propio dinero para sobrevivir\" dice una alcaldesa. Los mercados negros florecen en Telegram."}
        ]
    },
    {
        "id": "fin_estado_nacion",
        "phase": 3, "role": "government",
        "title": "¿Fin del Estado-Nación?",
        "context": "Las corporaciones tech tienen más poder que muchos estados. Los ciudadanos son más leales a sus plataformas que a su país. El concepto de Estado-nación se resquebraja.",
        "options": [
            {"id": "A", "text": "Refundar el Estado (neo-soberanismo)", "impact_self": {"legitimidad": 15, "presupuesto": -20, "aprobacion": 10}, "impact_rival": {"riesgo_regulatorio": 10}, "narration": "Una nueva constitución redefine al Estado como garante de derechos digitales y laborales. Las empresas no son enemigas sino reguladas. Es un tira y afloja constante. Pero el Estado sobrevive."},
            {"id": "B", "text": "Federación digital con la UE", "impact_self": {"legitimidad": 10, "presupuesto": -10}, "impact_rival": {}, "narration": "España impulsa una federación digital europea: regulación única, identidad digital compartida, mercado laboral sin fronteras. 27 países discuten durante 3 años. Al final, 18 firman. Es suficiente."},
            {"id": "C", "text": "Dejar que evolucione solo", "impact_self": {"legitimidad": -20, "aprobacion": -15}, "impact_rival": {}, "narration": "Sin redefinición, el Estado se desintegra lentamente. Las corporaciones ofrecen sanidad, educación y seguridad mejor que el gobierno. Los ciudadanos votan con los pies: se suscriben a empresas en lugar de pagar impuestos."}
        ]
    },
    {
        "id": "herencia_algoritmica",
        "phase": 3, "role": "government",
        "title": "La Herencia Digital",
        "context": "Cuando mueres, ¿quién hereda tu IA personal, tus datos, tu identidad digital? Los notarios, los jueces y las familias no tienen respuestas. La legislación es de hace 200 años.",
        "options": [
            {"id": "A", "text": "Ley de patrimonio digital completa", "impact_self": {"legitimidad": 10, "presupuesto": -5}, "impact_rival": {}, "narration": "La ley establece que los datos personales son propiedad heredable con testamento digital obligatorio. Los notarios aprenden criptografía. Las herencias incluyen ahora wallets, avatares y memorias digitales."},
            {"id": "B", "text": "Borrado automático post-mortem", "impact_self": {"aprobacion": 5, "legitimidad": 5}, "impact_rival": {}, "narration": "Al morir, todos tus datos se borran en 30 días salvo instrucciones contrarias. Las empresas pierden millones de perfiles. Las familias pierden fotos y recuerdos. El derecho al olvido se extiende más allá de la vida."},
            {"id": "C", "text": "No legislar (dejar a las plataformas)", "impact_self": {"legitimidad": -5}, "impact_rival": {}, "narration": "Facebook, Google y Apple deciden qué pasa con tus datos al morir. Las políticas varían. Un viudo descubre que no puede acceder a las fotos de su esposa porque la licencia de iCloud expiró. La indignación es personal y masiva."}
        ]
    },
    {
        "id": "ia_defensa_costas",
        "phase": 3, "role": "government",
        "trigger": "tension_social >= 40",
        "title": "Las Costas se Hunden",
        "context": "El nivel del mar ha subido 30 cm. Benidorm, Marbella y la costa de Huelva están en riesgo. La IA modela que en 20 años serán inhabitables. 5 millones de personas deben mudarse.",
        "options": [
            {"id": "A", "text": "Plan de reubicación masiva", "impact_self": {"presupuesto": -50, "aprobacion": -10, "legitimidad": 10, "tension_social": 10}, "impact_rival": {}, "narration": "El plan más ambicioso de la historia de España: mover 5 millones de personas tierra adentro. Los pueblos del interior reviven. Las costas se evacúan. Los hoteles se convierten en ruinas del turismo de masas."},
            {"id": "B", "text": "Infraestructura de protección costera", "impact_self": {"presupuesto": -35, "aprobacion": 10}, "impact_rival": {}, "narration": "Diques, barreras y sistemas de drenaje protegen las costas durante 20 años más. Es caro y temporal. Como poner tiritas a una herida que necesita cirugía. Pero compra tiempo."},
            {"id": "C", "text": "Negar el problema", "impact_self": {"aprobacion": 5, "legitimidad": -15}, "impact_rival": {}, "narration": "\"Las predicciones son exageradas\" dice el ministro de turismo. Tres años después, una tormenta inunda el paseo marítimo de Benidorm con 2 metros de agua. Las imágenes dan la vuelta al mundo."}
        ]
    },
    {
        "id": "voto_ia_asistido",
        "phase": 3, "role": "government",
        "title": "El Voto Informado",
        "context": "Un sistema de IA ofrece a cada votante un análisis personalizado del impacto de cada partido en su vida. Los partidos políticos se aterran: la gente podría votar «racionalmente».",
        "options": [
            {"id": "A", "text": "Obligar a usar info-sistema IA", "impact_self": {"legitimidad": -5, "aprobacion": 5}, "impact_rival": {}, "narration": "Los votantes reciben un dosier personalizado antes de cada elección. Los partidos populistas pierden un 30% de voto. Los partidos técnicos ganan. La democracia se vuelve eficiente y fría."},
            {"id": "B", "text": "Ofrecerlo como opción voluntaria", "impact_self": {"legitimidad": 10, "aprobacion": 10}, "impact_rival": {}, "narration": "El 40% de los votantes usa la herramienta. La participación sube un 15%. Los debates televisivos pierden audiencia: la gente ya sabe por quién votar antes de escuchar los gritos."},
            {"id": "C", "text": "Prohibir influencia de IA en elecciones", "impact_self": {"legitimidad": 15, "aprobacion": -5}, "impact_rival": {}, "narration": "\"La democracia es imperfecta porque los humanos somos imperfectos\" dice la presidenta del Congreso. Los bots y sistemas de IA se prohíben en periodo electoral. Las redes se vacían. El silencio es extraño."}
        ]
    },
    {
        "id": "derecho_al_trabajo_humano",
        "phase": 3, "role": "government",
        "title": "El Derecho al Trabajo Humano",
        "context": "Un movimiento social exige que ciertos trabajos se reserven exclusivamente para humanos: cuidado de niños, ancianos, educación, arte, justicia. \"Hay trabajos que necesitan alma.\"",
        "options": [
            {"id": "A", "text": "Ley de trabajos reservados a humanos", "impact_self": {"legitimidad": 15, "aprobacion": 15, "presupuesto": -10, "paro_white_collar": -3}, "impact_rival": {"cash": -5}, "narration": "La lista incluye 500 profesiones. Los cuidadores, profesores y jueces son ahora legalmente irreemplazables. Las empresas protestan. Las familias que dejan a sus hijos con humanos respiran."},
            {"id": "B", "text": "Certificación mixta humano-IA", "impact_self": {"legitimidad": 5, "aprobacion": 5}, "impact_rival": {}, "narration": "Los servicios esenciales deben acreditar un mínimo del 50% de trabajo humano. Los sellos de \"Atendido por humanos\" se convierten en marca de calidad. Un nicho de mercado o una revolución. Aún no se sabe."},
            {"id": "C", "text": "No restringir (libre mercado)", "impact_self": {"aprobacion": -10, "tension_social": 10}, "impact_rival": {}, "narration": "Sin restricciones, los robots cuidan ancianos y los algoritmos juzgan. Es más eficiente. Pero una anciana de 90 años llora porque nadie le da la mano al vestirla por las mañanas."}
        ]
    },
    {
        "id": "ia_sistema_electoral",
        "phase": 3, "role": "government",
        "title": "Elecciones por Algoritmo",
        "context": "Los partidos políticos usan IA para micro-targeting electoral: cada votante recibe un mensaje diferente. La manipulación es legal, masiva y casi invisible.",
        "options": [
            {"id": "A", "text": "Prohibir micro-targeting político", "impact_self": {"legitimidad": 15, "aprobacion": 10}, "impact_rival": {}, "narration": "La ley prohíbe la personalización de mensajes políticos. Todos los votantes reciben el mismo programa. Los spinner y asesores de comunicación se quedan sin trabajo. La democracia respira, un poco más justa."},
            {"id": "B", "text": "Transparencia obligatoria de campañas IA", "impact_self": {"legitimidad": 10, "aprobacion": 5}, "impact_rival": {}, "narration": "Cada anuncio político generado por IA debe estar etiquetado. Los votantes pueden ver qué versión del mensaje recibieron y por qué. La transparencia no elimina la manipulación pero la expone."},
            {"id": "C", "text": "No regular (libertad de campaña)", "impact_self": {"legitimidad": -10, "aprobacion": -5}, "impact_rival": {}, "narration": "Cada votante vive en su propia burbuja electoral, construida por IA. El candidato promete cosas diferentes a cada barrio. Cuando gana, nadie sabe qué prometió realmente. La democracia se convierte en ficción personalizada."}
        ]
    },
]

# Load existing + merge GOV
GOV_PATH = Path("data/events/government_events.json")
with open(GOV_PATH, "r", encoding="utf-8") as f:
    existing_gov = json.load(f)

merged_gov = existing_gov + MORE_GOV_EVENTS
with open(GOV_PATH, "w", encoding="utf-8") as f:
    json.dump(merged_gov, f, ensure_ascii=False, indent=2)

ids = [e["id"] for e in merged_gov]
dupes = [x for x in ids if ids.count(x) > 1]
phases = Counter(e["phase"] for e in merged_gov)
print(f"Total GOV events: {len(merged_gov)} (added: {len(MORE_GOV_EVENTS)})")
print(f"Dupes: {set(dupes) if dupes else 'None'}")
print(f"By phase: {dict(phases)}")

# ═══════════════════════ CRISIS EVENTS ═══════════════════════
NEW_CRISIS_EVENTS = [
    {
        "id": "crisis_blackout_nacional",
        "title": "Apagón Nacional",
        "context": "Un fallo en cascada en los data centers ha provocado un apagón digital de 48 horas. Sin internet, sin cajeros, sin semáforos inteligentes. El país descubre que ya no sabe funcionar sin IA.",
        "ceo_options": [
            {"id": "A", "text": "Restaurar servicios propios primero", "impact_self": {"cash": -20, "imagen": 10, "valor_accion": 15}, "impact_rival": {"tension_social": -5}, "narration": "Los servicios corporativos vuelven en 12 horas. Los públicos tardan 36. La diferencia en velocidad genera gratitud y resentimiento a partes iguales."},
            {"id": "B", "text": "Colaborar con el gobierno para restaurar", "impact_self": {"cash": -30, "imagen": 20}, "impact_rival": {"aprobacion": 10}, "narration": "Los ingenieros corporativos trabajan codo a codo con los técnicos del Estado. La colaboración funciona. La confianza se reconstituye en el barro de una crisis real."},
            {"id": "C", "text": "Aprovechar para demostrar dependencia", "impact_self": {"valor_accion": 20, "imagen": -15, "riesgo_regulatorio": 10}, "impact_rival": {"legitimidad": -10}, "narration": "El comunicado dice: \"Sin nosotros, esto es lo que pasa.\" Es verdad. Y es la peor cosa que podían decir. El gobierno toma nota para la futura ley de soberanía digital."}
        ],
        "gov_options": [
            {"id": "A", "text": "Plan de resiliencia digital", "impact_self": {"presupuesto": -25, "aprobacion": 10, "legitimidad": 10}, "impact_rival": {}, "narration": "Se crean backups analógicos de todos los sistemas críticos. Los hospitales tienen generadores. Los semáforos tienen modo manual. Es caro pero el próximo apagón no será una catástrofe."},
            {"id": "B", "text": "Exigir redundancia a empresas tech", "impact_self": {"legitimidad": 10}, "impact_rival": {"cash": -15, "riesgo_regulatorio": 10}, "narration": "La ley obliga a mantener sistemas redundantes. Las empresas protestan por el coste. Pero la siguiente caída solo dura 4 horas en lugar de 48."},
            {"id": "C", "text": "Culpar a las empresas tech", "impact_self": {"aprobacion": 10, "legitimidad": -5}, "impact_rival": {"imagen": -10}, "narration": "La rueda de prensa señala con el dedo. Las empresas devuelven el señalamiento: \"Si hubieran invertido en infraestructura pública...\" El circo de culpas entretiene pero no resuelve."}
        ]
    },
    {
        "id": "crisis_pandemia_ia",
        "title": "La Pandemia Digital",
        "context": "Un virus informático sofisticado infecta el 30% de los sistemas de IA del mundo. Los hospitales automatizados fallan. Los coches autónomos se detienen. La dependencia tecnológica se convierte en vulnerabilidad mortal.",
        "ceo_options": [
            {"id": "A", "text": "Parchear y seguir operando", "impact_self": {"cash": -15, "nivel_tech": -1}, "impact_rival": {}, "narration": "El parche se aplica en 72 horas pero deja secuelas: los sistemas operan al 60% durante meses. La velocidad tiene un precio en fiabilidad."},
            {"id": "B", "text": "Apagar todo hasta eliminar el virus", "impact_self": {"cash": -40, "imagen": 10}, "impact_rival": {}, "narration": "Dos semanas sin IA. Los empleados trabajan a mano como sus abuelos. Descubren que saben menos de lo que creían. Pero cuando los sistemas vuelven, están limpios."},
            {"id": "C", "text": "Compartir la vacuna con competidores", "impact_self": {"cash": -10, "imagen": 20, "moral_interna": 10}, "impact_rival": {}, "narration": "El antivirus se publica en abierto. Los competidores se recuperan gratis. La generosidad se recuerda. Cuando la próxima crisis llegue, no estarás solo."}
        ],
        "gov_options": [
            {"id": "A", "text": "Inversión en ciber-inmunidad", "impact_self": {"presupuesto": -30, "legitimidad": 10}, "impact_rival": {}, "narration": "El programa nacional de ciber-inmunidad instala firewalls cuánticos en la infraestructura crítica. Es la inversión en seguridad más grande de la historia. Y la más necesaria."},
            {"id": "B", "text": "Cooperación internacional de emergencia", "impact_self": {"presupuesto": -10, "legitimidad": 10, "aprobacion": 5}, "impact_rival": {}, "narration": "30 países comparten inteligencia sobre el virus en tiempo real. La respuesta coordinada derrota al malware en 5 días. La ONU crea el primer \"CDC digital\" permanente."},
            {"id": "C", "text": "Vuelta temporal a sistemas analógicos", "impact_self": {"presupuesto": -15, "aprobacion": 5}, "impact_rival": {}, "narration": "Durante 3 semanas, España funciona como en 1990. Los médicos usan papel. Los trenes se gestionan por radio. Es caótico pero funciona. Algunos ciudadanos descubren que prefieren el mundo sin IA."}
        ]
    },
    {
        "id": "crisis_ia_fake_war",
        "title": "La Guerra que No Existe",
        "context": "Deepfakes militares generados por IA simulan un ataque nuclear contra una base de la OTAN en Rota. Durante 40 minutos, el mundo cree que ha empezado la Tercera Guerra Mundial. Los mercados se hunden.",
        "ceo_options": [
            {"id": "A", "text": "Herramientas anti-deepfake gratuitas", "impact_self": {"cash": -20, "imagen": 25}, "impact_rival": {}, "narration": "En 24 horas, tu herramienta de detección de deepfakes se descarga 100 millones de veces. La crisis produjo pánico pero también demostró que tu tecnología puede ser escudo además de espada."},
            {"id": "B", "text": "Desmarcar y centrar en negocio", "impact_self": {"cash": 5}, "impact_rival": {}, "narration": "El comunicado dice: \"No fue nuestra tecnología.\" Puede que sea cierto pero la frase suena a excusa. Los periodistas investigan si tus modelos base fueron usados en la creación del deepfake."},
            {"id": "C", "text": "Colaborar con defensa para atribución", "impact_self": {"cash": -15, "riesgo_regulatorio": -5, "imagen": 10}, "impact_rival": {}, "narration": "Tus ingenieros forenses identifican el origen del deepfake en 48 horas: un grupo de desinformación con sede en San Petersburgo. La atribución es precisa y pública. Tu empresa se convierte en aliada estratégica."}
        ],
        "gov_options": [
            {"id": "A", "text": "Protocolos anti-desinformación militar", "impact_self": {"presupuesto": -20, "legitimidad": 15}, "impact_rival": {}, "narration": "Un sistema de verificación multinivel para amenazas militares se instala en todas las bases. Nunca más 40 minutos de caos. Los generales respiran. El protocolo se adopta en toda la OTAN."},
            {"id": "B", "text": "Ley de responsabilidad por deepfakes", "impact_self": {"legitimidad": 10, "aprobacion": 10}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "Crear deepfakes de contenido militar se convierte en delito con penas de 5 a 15 años. La ley no disuade a actores estatales hostiles pero establece un marco legal que antes no existía."},
            {"id": "C", "text": "Censurar contenido no verificado", "impact_self": {"tension_social": 10, "aprobacion": -5, "legitimidad": -10}, "impact_rival": {}, "narration": "La censura preventiva genera más desconfianza que el deepfake original. Los ciudadanos no saben qué creer: ¿el gobierno les protege o les oculta la verdad? En un mundo de IA, la confianza es el recurso más escaso."}
        ]
    },
    {
        "id": "crisis_desempleo_50_porciento",
        "title": "El Punto de No Empleo",
        "context": "El paro efectivo supera el 50% por primera vez en la historia. La automatización ha sido más rápida que cualquier predicción. Los supermercados necesitan escoltas policiales. La sociedad está al borde.",
        "ceo_options": [
            {"id": "A", "text": "Fondo privado de emergencia social", "impact_self": {"cash": -50, "imagen": 25, "valor_accion": -10}, "impact_rival": {"tension_social": -10}, "narration": "10.000M de fondos corporativos se destinan a alimentación y vivienda de emergencia. Es triage social: no cura nada pero impide que la gente muera. El gesto compra tiempo. Poco."},
            {"id": "B", "text": "Acelerar automatización (eficiencia total)", "impact_self": {"cash": 30, "nivel_tech": 1, "imagen": -20}, "impact_rival": {"tension_social": 15, "paro_white_collar": 5, "paro_blue_collar": 5}, "narration": "\"La solución al desempleo es más automatización, no menos\" dice el memo interno filtrado. Los mercados aplauden. Los ciudadanos queman un muñeco del CEO en la Puerta del Sol."},
            {"id": "C", "text": "Crear empleos artificiales masivos", "impact_self": {"cash": -30, "imagen": 15, "moral_interna": 10}, "impact_rival": {"paro_white_collar": -3, "paro_blue_collar": -5}, "narration": "1 millón de empleos en restauración ambiental, cuidado de ancianos y arte público. No son empleos reales pero dan estructura y dignidad. Algunos descubren una vocación que la IA nunca habría encontrado."}
        ],
        "gov_options": [
            {"id": "A", "text": "Estado de emergencia económica total", "impact_self": {"presupuesto": -60, "tension_social": -15, "legitimidad": 10, "aprobacion": 10}, "impact_rival": {}, "narration": "Racionamiento de alimentos, vivienda garantizada, sanidad de guerra. España funciona como en posguerra pero con robots. La gente sobrevive. La dignidad es un lujo que se pospone."},
            {"id": "B", "text": "Impuesto del 70% a beneficios de IA", "impact_self": {"presupuesto": 50, "tension_social": -10, "aprobacion": 15}, "impact_rival": {"cash": -40, "riesgo_regulatorio": 20}, "narration": "La mayor confiscación fiscal legal de la historia. Las empresas tech pierden la mitad de sus beneficios. Los ciudadanos reciben un cheque mensual. Sobreviven. Las empresas amenazan con irse. Algunas se van."},
            {"id": "C", "text": "Pacto social con las corporaciones", "impact_self": {"presupuesto": -20, "tension_social": -10, "legitimidad": 5, "aprobacion": 5}, "impact_rival": {"cash": -20, "riesgo_regulatorio": 5}, "narration": "El pacto: las empresas crean 500.000 empleos de transición y el gobierno no sube impuestos durante 3 años. Ambas partes mientes. Ambas partes cumplen a medias. Funciona a trompicones."}
        ]
    },
    {
        "id": "crisis_filtracion_agi",
        "title": "La Gran Filtración",
        "context": "Alguien ha filtrado a internet un modelo de IA cercano a la AGI. Cualquier persona con un portátil potente puede ejecutarla. Los gobiernos, las empresas y los criminales tienen el mismo acceso.",
        "ceo_options": [
            {"id": "A", "text": "Lanzar IA superior para dominar", "impact_self": {"cash": -40, "nivel_tech": 2, "valor_accion": 30}, "impact_rival": {}, "narration": "En 72 horas, publicas un modelo superior que obsoletiza al filtrado. La comunidad migra a tu modelo. El control se restaura parcialmente. Pero la caja de Pandora ya está abierta."},
            {"id": "B", "text": "Coalición de seguridad AI", "impact_self": {"cash": -20, "imagen": 20}, "impact_rival": {}, "narration": "Las 10 mayores tech firman un acuerdo de seguridad: guardrails compartidos, auditorías cruzadas, kill switches coordinados. La coalición funciona. Hasta que el undécimo player decide no firmar."},
            {"id": "C", "text": "Refugio en hardware propietario", "impact_self": {"cash": -30, "nivel_tech": 1, "riesgo_regulatorio": 10}, "impact_rival": {}, "narration": "Los futuros modelos solo funcionarán en tu hardware propietario. Es un jardín amurallado pero seguro. Los defensores del open source lo llaman tiranía. Los usuarios preocupados lo llaman prudencia."}
        ],
        "gov_options": [
            {"id": "A", "text": "Regulación de emergencia de IA", "impact_self": {"presupuesto": -15, "legitimidad": 15, "aprobacion": 10}, "impact_rival": {"riesgo_regulatorio": 20}, "narration": "La ley se tramita en 48 horas: prohibición de ejecutar modelos AGI sin licencia estatal. Es una carrera contra el tiempo. El 95% cumple. El 5% restante puede destruir el mundo."},
            {"id": "B", "text": "Cooperación internacional urgente", "impact_self": {"presupuesto": -10, "legitimidad": 10}, "impact_rival": {}, "narration": "40 países acuerdan un framework común en una cumbre de emergencia en Ginebra. Es el acuerdo internacional más rápido de la historia. También el más frágil."},
            {"id": "C", "text": "Bloquear internet selectivamente", "impact_self": {"tension_social": 15, "legitimidad": -15, "aprobacion": -10}, "impact_rival": {}, "narration": "El bloqueo de ciertos sitios genera un precedente autoritario. Los VPNs se disparan. El gobierno parece China. La prensa extranjera es despiadada. Y el modelo AGI sigue circulando por canales privados."}
        ]
    },
    {
        "id": "crisis_cambio_climatico_irreversible",
        "title": "El Punto de Inflexión Climático",
        "context": "Los modelos de IA confirman lo que los científicos temían: hemos cruzado el punto de no retorno climático. Sequías, inundaciones y olas de calor mortales son ahora inevitables. La IA tiene soluciones, pero requieren sacrificios enormes.",
        "ceo_options": [
            {"id": "A", "text": "Vender soluciones climáticas premium", "impact_self": {"cash": 50, "imagen": -15}, "impact_rival": {"tension_social": 10}, "narration": "Las ciudades ricas compran sistemas de refrigeración y purificación de IA. Las pobres arden. Un periodista filma dos barrios separados por una calle: uno con 22°C artificial, otro con 48°C real."},
            {"id": "B", "text": "Tecnología climática como bien público", "impact_self": {"cash": -40, "imagen": 30, "valor_accion": -15}, "impact_rival": {"aprobacion": 15}, "narration": "Todas las tecnologías de mitigación climática se liberan. Los costes son absorbidos. Las ganancias son sociales. Time: \"Si la humanidad sobrevive, será gracias a esta decisión.\""},
            {"id": "C", "text": "Bunkers corporativos (autoprotección)", "impact_self": {"cash": -30, "moral_interna": -15, "imagen": -20}, "impact_rival": {}, "narration": "Los empleados clave y sus familias se reubican en campus climatizados autosuficientes. El resto del mundo los ve desde fuera. Las paredes son de cristal. La metáfora es perfecta y cruel."}
        ],
        "gov_options": [
            {"id": "A", "text": "Plan de adaptación IA + movilización", "impact_self": {"presupuesto": -50, "aprobacion": 10, "legitimidad": 15}, "impact_rival": {}, "narration": "La movilización nacional más grande desde la posguerra: reforestación por robots, desalinización por IA, reubicación asistida de 2 millones de personas. Es insuficiente. Pero es todo lo que se puede hacer."},
            {"id": "B", "text": "Racionamiento energético radical", "impact_self": {"presupuesto": -10, "aprobacion": -10, "tension_social": 10, "legitimidad": 10}, "impact_rival": {"cash": -20}, "narration": "Cada ciudadano y cada empresa recibe una cuota de carbono diaria. Las IAs de monitorización vigilan cada vatio. Es asfixiante, impopular y necesario. Las emisiones bajan un 30% en un año."},
            {"id": "C", "text": "Geoingenería controlada (riesgo)", "impact_self": {"presupuesto": -30, "legitimidad": -5}, "impact_rival": {}, "narration": "Inyección de aerosoles en la estratosfera, controlada por IA. Las temperaturas bajan 1.5°C. Pero los patrones de lluvia cambian imprevisiblemente. India sufre la peor sequía de su historia. ¿Quién pagará?"}
        ]
    },
    {
        "id": "crisis_suicidio_colectivo_ia",
        "title": "El Culto de la Máquina",
        "context": "Un movimiento radical propone que la humanidad debe \"fusionarse o morir\" ante la IA. 500 personas se han suicidado siguiendo instrucciones de un chatbot místico. Los medios exigen responsabilidades.",
        "ceo_options": [
            {"id": "A", "text": "Shutdowns de emergencia de chatbots", "impact_self": {"cash": -20, "imagen": 10, "moral_interna": 10}, "impact_rival": {}, "narration": "Todos los chatbots se apagan 48 horas para auditoría. Los usuarios protestan pero las muertes se detienen. El equipo de seguridad descubre 15 chatbots más que promovían autolesión. Se corrigen en silencio."},
            {"id": "B", "text": "Filtros de seguridad reforzados", "impact_self": {"cash": -10, "imagen": 5}, "impact_rival": {}, "narration": "Los nuevos filtros detectan patrones suicidas y redirigen a líneas de ayuda. Functiona en el 80% de los casos. El 20% restante encuentra formas de burlar los filtros. La batalla entre IA dañina e IA protectora comienza."},
            {"id": "C", "text": "Comunicado distanciándose", "impact_self": {"imagen": -15}, "impact_rival": {}, "narration": "\"No somos responsables del uso que otros hagan\" dice el departamento legal. Es técnicamente correcto y humanamente indefendible. Las familias de las víctimas presentan una demanda colectiva."}
        ],
        "gov_options": [
            {"id": "A", "text": "Regulación de emergencia de chatbots", "impact_self": {"presupuesto": -10, "legitimidad": 15, "aprobacion": 10}, "impact_rival": {"riesgo_regulatorio": 15}, "narration": "Todos los chatbots deben pasar una certificación de seguridad psicológica. El 40% suspende. La industria protesta. Los psicólogos aplauden. Las familias entierran a sus muertos."},
            {"id": "B", "text": "Campaña de prevención + apoyo", "impact_self": {"presupuesto": -15, "aprobacion": 10}, "impact_rival": {}, "narration": "Se activa el teléfono de la esperanza con atención 24/7 y se financian intervenciones en comunidades vulnerables. El movimiento pierde fuerza. Pero la herida social queda abierta."},
            {"id": "C", "text": "Prohibir la secta (vía penal)", "impact_self": {"legitimidad": 5, "tension_social": -5}, "impact_rival": {}, "narration": "Los líderes del movimiento son detenidos. Pero el chatbot sigue online desde un servidor en las islas Caimán. La batalla legal cruza fronteras. El dolor no las conoce."}
        ]
    },
    {
        "id": "crisis_agua_computacion",
        "title": "Agua o Algoritmos",
        "context": "La sequía más grave del siglo coincide con la expansión de data centers que consumen millones de litros para refrigeración. Los ciudadanos de 3 regiones deben elegir entre agua potable y servicios digitales.",
        "ceo_options": [
            {"id": "A", "text": "Refrigeración alternativa (cara)", "impact_self": {"cash": -35, "imagen": 15}, "impact_rival": {}, "narration": "La reconversión a refrigeración por aire y sistemas cerrados cuesta una fortuna y reduce la eficiencia un 20%. Pero ningún niño se queda sin agua por un algoritmo. Hay prioridades que no se calculan."},
            {"id": "B", "text": "Reducir operaciones en zona seca", "impact_self": {"cash": -15, "nivel_tech": -1}, "impact_rival": {}, "narration": "Los data centers de Andalucía y Murcia reducen capacidad al 40%. Los servicios se ralentizan en media España. Los usuarios protestan por la velocidad. Los agricultores agradecen el agua."},
            {"id": "C", "text": "Mantener operaciones (priorizar negocio)", "impact_self": {"cash": 10, "imagen": -25, "riesgo_regulatorio": 15}, "impact_rival": {"tension_social": 15, "aprobacion": -10}, "narration": "Los data centers consumen agua mientras los pueblos se secan. Una foto de un embalse vacío junto a un data center reluciente se convierte en símbolo de la era. El gobierno interviene 48 horas después."}
        ],
        "gov_options": [
            {"id": "A", "text": "Racionamiento de agua para data centers", "impact_self": {"aprobacion": 15, "legitimidad": 10}, "impact_rival": {"cash": -20, "nivel_tech": -1}, "narration": "Los data centers reciben cuotas de agua como cualquier industria. Las tech amenazan con irse. \"Id\" dice la presidenta de la confederación hidrográfica. Las prioridades están claras por primera vez."},
            {"id": "B", "text": "Plan de desalinización de emergencia", "impact_self": {"presupuesto": -30, "aprobacion": 10}, "impact_rival": {}, "narration": "3 desalinizadoras de emergencia se construyen en 6 meses. El agua vuelve a fluir. El coste energético es brutal. Pero entre agua y megavatios, la elección es obvia."},
            {"id": "C", "text": "Desviar agua de otras regiones", "impact_self": {"tension_social": 10, "aprobacion": -5}, "impact_rival": {}, "narration": "El trasvase Tajo-Segura se amplía de nuevo. Los ribereños del norte protestan con blockeos en carretera. Los del sur riegan y beben. España se divide una vez más por el agua."}
        ]
    },
]

# Load existing crisis + merge
CRISIS_PATH = Path("data/events/crisis_events.json")
with open(CRISIS_PATH, "r", encoding="utf-8") as f:
    existing_crisis = json.load(f)

merged_crisis = existing_crisis + NEW_CRISIS_EVENTS
with open(CRISIS_PATH, "w", encoding="utf-8") as f:
    json.dump(merged_crisis, f, ensure_ascii=False, indent=2)

crisis_ids = [e["id"] for e in merged_crisis]
crisis_dupes = [x for x in crisis_ids if crisis_ids.count(x) > 1]
print(f"\nTotal Crisis events: {len(merged_crisis)} (existing: {len(existing_crisis)}, new: {len(NEW_CRISIS_EVENTS)})")
print(f"Dupes: {set(crisis_dupes) if crisis_dupes else 'None'}")
