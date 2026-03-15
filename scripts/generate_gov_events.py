"""Script to generate additional Government events for El Gran Desplaçament."""
import json
from pathlib import Path

NEW_GOV_EVENTS = [
    # ═══════════════════════════ PHASE 1: La Bretxa (28 events) ═══════════════════════════
    {
        "id": "formacion_profesional_urgente",
        "phase": 1, "role": "government",
        "title": "Reconversión Profesional",
        "context": "Las primeras olas de automatización dejan 50.000 trabajadores sin empleo en el sector manufacturero. El ministerio de empleo propone un plan de formación masivo pero el presupuesto es limitado.",
        "options": [
            {"id": "A", "text": "Programa de formación intensivo (caro)", "impact_self": {"presupuesto": -40, "aprobacion": 10, "paro_blue_collar": -3}, "impact_rival": {}, "narration": "Los centros de formación abren en 30 ciudades. 50.000 trabajadores aprenden programación y robótica. El 40% consigue empleo en 6 meses. El 60% restante descubre que aprender Python a los 55 no es tan fácil."},
            {"id": "B", "text": "Subsidio de transición temporal", "impact_self": {"presupuesto": -20, "paro_blue_collar": -1, "tension_social": -5}, "impact_rival": {}, "narration": "Los 800€ mensuales calman la ansiedad inmediata. Pero sin formación, los trabajadores siguen igual en 12 meses. El subsidio se convierte en dependencia. Los titulares hablan de \"paguita tech\"."},
            {"id": "C", "text": "Dejar que el mercado se ajuste solo", "impact_self": {"paro_blue_collar": 3, "tension_social": 10}, "impact_rival": {}, "narration": "\"El mercado siempre se adapta\" dice el ministro de economía. Pero las colas del INEM crecen cada semana. Los anaqueles de los bancos de alimentos se vacían más rápido de lo que se llenan."}
        ]
    },
    {
        "id": "comision_etica_ia",
        "phase": 1, "role": "government",
        "title": "La Comisión de los Sabios",
        "context": "El parlamento debate crear una comisión de ética para la IA. Los lobbies tech la ven como un obstáculo. Los ciudadanos la ven como una promesa vacía.",
        "options": [
            {"id": "A", "text": "Comisión con poder vinculante", "impact_self": {"legitimidad": 10, "presupuesto": -15, "aprobacion": 5}, "impact_rival": {"riesgo_regulatorio": 15}, "narration": "Los 15 miembros incluyen filósofos, ingenieros y un albañil desempleado. Su primer dictamen prohíbe el reconocimiento facial en escuelas. La industria protesta. Los padres aplauden."},
            {"id": "B", "text": "Comisión consultiva (sin poder)", "impact_self": {"presupuesto": -5, "legitimidad": 5}, "impact_rival": {}, "narration": "La comisión publica informes que nadie lee. Los miembros dimiten uno a uno. El último en irse dice: \"Éramos un adorno democrático para la foto.\" Tenía razón."},
            {"id": "C", "text": "No crear comisión (evitar burocracia)", "impact_self": {"tension_social": 5}, "impact_rival": {"riesgo_regulatorio": -5}, "narration": "Sin comisión, sin guía. Las empresas tech operan sin restricciones. Un reportaje de Salvados muestra cómo una IA deniega hipotecas a barrios enteros. El gobierno no tiene respuesta."}
        ]
    },
    {
        "id": "impuesto_robots_debate",
        "phase": 1, "role": "government",
        "title": "¿Gravar a las Máquinas?",
        "context": "Bill Gates lo propuso, la UE lo debatió. Ahora tu parlamento discute un impuesto sobre cada robot que sustituya a un trabajador humano. Las empresas amenazan con deslocalizar.",
        "options": [
            {"id": "A", "text": "Impuesto del 30% por robot", "impact_self": {"presupuesto": 30, "aprobacion": 10}, "impact_rival": {"cash": -20, "riesgo_regulatorio": 10}, "narration": "Las empresas giran las facturas con ira. Siemens amenaza con irse a Irlanda. Pero la recaudación de 3.000M financia 50 escuelas técnicas. Los niños de hoy serán los ingenieros de mañana."},
            {"id": "B", "text": "Incentivo fiscal por empleo + robot", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "Las empresas que mantienen empleos humanos junto a robots reciben desgravaciones. El modelo mixto gusta a todos sin entusiasmar a nadie. El compromiso español por excelencia."},
            {"id": "C", "text": "No al impuesto (pro-innovación)", "impact_self": {"aprobacion": -5, "tension_social": 5}, "impact_rival": {"cash": 10}, "narration": "\"No vamos a frenar el progreso\" dice la ministra. Las empresas tech celebran. Los sindicatos convocan una manifestación silenciosa con robots de cartón gigantes frente al congreso."}
        ]
    },
    {
        "id": "protesta_taxistas_ia",
        "phase": 1, "role": "government",
        "title": "La Revolución de los Taxistas",
        "context": "Los taxis autónomos piloto de Barcelona provocan un bloqueo total por parte de los taxistas. El aeropuerto lleva 3 horas sin servicio. La opinión pública se divide.",
        "options": [
            {"id": "A", "text": "Prohibir taxis autónomos (ceder)", "impact_self": {"aprobacion": 5, "legitimidad": -5}, "impact_rival": {"imagen": -5}, "narration": "Los taxistas celebran con cláxones. Pero la prohibición deja a España fuera del mercado de movilidad autónoma. Uber y Waymo se instalan en Lisboa. Barcelona pierde el tren."},
            {"id": "B", "text": "Mesa de diálogo (temporizar)", "impact_self": {"aprobacion": 5, "tension_social": -5}, "impact_rival": {}, "narration": "La mesa de diálogo dura 6 meses sin conclusiones. Los taxistas levantan el bloqueo pero mantienen el enfado. Una solución de mentirijillas que compra tiempo. Valioso tiempo."},
            {"id": "C", "text": "Imponer orden y permitir piloto", "impact_self": {"tension_social": 10, "legitimidad": 5}, "impact_rival": {"imagen": 5}, "narration": "Los antidisturbios abren paso a los taxis autónomos. Las imágenes son duras. Pero el precedente legal se sienta: la tecnología no se detiene por bloqueo. Los taxistas juran venganza electoral."}
        ]
    },
    {
        "id": "educacion_digital_escuelas",
        "phase": 1, "role": "government",
        "title": "Aulas del Siglo XXI",
        "context": "El ministerio de educación debate si incluir programación e IA como asignaturas obligatorias desde primaria. Los profesores de humanidades dicen que se olvida lo esencial.",
        "options": [
            {"id": "A", "text": "Obligatoria desde los 8 años", "impact_self": {"presupuesto": -25, "aprobacion": 10, "legitimidad": 5}, "impact_rival": {}, "narration": "Los niños de 8 años aprenden Python mientras los de artes se quedan sin horas. Un profesor de filosofía en huelga de hambre se hace viral. El debate sobre qué es \"esencial\" divide al país."},
            {"id": "B", "text": "Optativa con incentivos", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "El 60% de los alumnos elige la optativa. Los centros rurales no tienen ni ordenadores ni profesores cualificados. La brecha digital se amplía entre ciudad y campo."},
            {"id": "C", "text": "No reformar (mantener currículo actual)", "impact_self": {"tension_social": 5}, "impact_rival": {}, "narration": "\"La educación no debe servir al mercado\" dice el sindicato de profesores. Pero cuando los alumnos terminan bachillerato sin saber qué es un algoritmo, el mercado no los espera."}
        ]
    },
    {
        "id": "brecha_digital_rural",
        "phase": 1, "role": "government",
        "title": "La España Desconectada",
        "context": "El 30% del territorio rural no tiene fibra óptica. Sin conectividad, los pueblos no pueden participar en la nueva economía digital. 3 millones de personas están digitalmente excluidas.",
        "options": [
            {"id": "A", "text": "Plan de fibra universal (inversión)", "impact_self": {"presupuesto": -35, "aprobacion": 10, "legitimidad": 5}, "impact_rival": {}, "narration": "Las zanjas se abren en 2.000 pueblos. En 18 meses, Soria tiene mejor internet que algunas zonas de Madrid. Los abuelos aprenden videollamadas. Las startups rurales florecen."},
            {"id": "B", "text": "Satélite (Starlink) subsidiado", "impact_self": {"presupuesto": -15, "aprobacion": 5}, "impact_rival": {}, "narration": "Los platos de Starlink aparecen en los tejados de los pueblos. La conexión funciona pero depender de Elon Musk para la conectividad nacional incomoda. La soberanía digital se cuestiona."},
            {"id": "C", "text": "Priorizar zonas urbanas", "impact_self": {"aprobacion": -5, "tension_social": 10}, "impact_rival": {}, "narration": "Las ciudades aceleran al 5G mientras los pueblos siguen con ADSL de 2010. La España vaciada organiza manifestaciones con pancartas que dicen: \"Aquí también vivimos. Cuando hay cobertura.\""}
        ]
    },
    {
        "id": "ciberseguridad_nacional",
        "phase": 1, "role": "government",
        "title": "Escudo Digital",
        "context": "Un ciberataque ha paralizado tres hospitales y el sistema de semáforos de Valencia. La ciberseguridad nacional es un colador. El CNI pide 500M de urgencia.",
        "options": [
            {"id": "A", "text": "Inversión masiva en ciberdefensa", "impact_self": {"presupuesto": -40, "legitimidad": 10, "tension_social": -5}, "impact_rival": {}, "narration": "El Centro Nacional de Ciberseguridad triplica su plantilla. Los hospitales se blindan. Valencia recupera sus semáforos. Pero el coste es brutal y la próxima amenaza siempre está al acecho."},
            {"id": "B", "text": "Contratar empresa privada", "impact_self": {"presupuesto": -20, "legitimidad": -5}, "impact_rival": {"cash": 15}, "narration": "La adjudicación a una tech privada genera debate sobre soberanía. La seguridad mejora pero las claves del Estado están ahora en manos de una empresa. ¿Quién protege al protector?"},
            {"id": "C", "text": "Medidas mínimas y esperar", "impact_self": {"presupuesto": -5, "tension_social": 5}, "impact_rival": {}, "narration": "Parcheado rápido, solución lenta. Tres meses después, un nuevo ataque tumba Hacienda durante la campaña de la renta. El caos es absoluto. La ministra dimite."}
        ]
    },
    {
        "id": "migracion_talento_digital",
        "phase": 1, "role": "government",
        "title": "Fuga de Talento",
        "context": "5.000 ingenieros españoles se han ido a Silicon Valley, Berlín y Londres este año. Las universidades los forman, el extranjero los contrata. La hemorragia de talento acelera.",
        "options": [
            {"id": "A", "text": "Incentivos fiscales para tech español", "impact_self": {"presupuesto": -20, "paro_white_collar": -2}, "impact_rival": {}, "narration": "Los ingenieros que se quedan reciben una reducción del 40% en IRPF durante 5 años. Algunos vuelven. Otros dicen: \"No es solo el dinero, es el ecosistema.\" Tienen razón, pero menos."},
            {"id": "B", "text": "Visa especial para atraer talento", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "La \"Digital Nomad Visa\" española atrae a 10.000 profesionales de todo el mundo. Bangkok, Medellín y Barcelona compiten por los mismos nómadas digitales con wifi y café."},
            {"id": "C", "text": "No intervenir (mercado libre)", "impact_self": {"paro_white_collar": 2, "tension_social": 5}, "impact_rival": {}, "narration": "La fuga continúa. En 3 años, el 20% de los graduados en ingeniería trabajan fuera. Las universidades se preguntan para quién están formando. La respuesta duele."}
        ]
    },
    {
        "id": "regulacion_gig_economy",
        "phase": 1, "role": "government",
        "title": "La Ley Rider 2.0",
        "context": "La primera Ley Rider reguló a los repartidores. Ahora, 300.000 trabajadores de la \"gig economy\" (diseñadores IA, transcriptores, etiquetadores de datos) exigen los mismos derechos.",
        "options": [
            {"id": "A", "text": "Ley laboral estricta (son empleados)", "impact_self": {"aprobacion": 10, "presupuesto": -10, "legitimidad": 10}, "impact_rival": {"cash": -15, "riesgo_regulatorio": 10}, "narration": "Las plataformas tech amenazan con irse. Algunas se van. Pero 300.000 trabajadores ganan vacaciones, baja médica y cotización a la seguridad social. El coste se nota. La dignidad también."},
            {"id": "B", "text": "Regulación intermedia (autónomos+)", "impact_self": {"aprobacion": 5, "legitimidad": 5}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "Un nuevo estatuto de \"trabajador digital\" ofrece protecciones parciales sin las obligaciones de un contrato completo. Los sindicatos lo llaman \"precariedad con nombre bonito\". No se equivocan del todo."},
            {"id": "C", "text": "Mantener como autónomos", "impact_self": {"tension_social": 10, "aprobacion": -5}, "impact_rival": {"cash": 5}, "narration": "La desprotección continúa. Un etiquetador de datos de Barcelona trabaja 60 horas semanales sin vacaciones para ganar 900€. Su historia se hace viral. La imagen del gobierno se resiente."}
        ]
    },
    {
        "id": "ia_servicios_publicos",
        "phase": 1, "role": "government",
        "title": "El Funcionario Digital",
        "context": "El ministerio de transformación digital propone automatizar el 40% de los trámites administrativos con IA. Los sindicatos de funcionarios se levantan en armas.",
        "options": [
            {"id": "A", "text": "Automatización total sin despidos", "impact_self": {"presupuesto": -25, "aprobacion": 10}, "impact_rival": {}, "narration": "Los trámites que tardaban 3 meses se resuelven en 3 minutos. Los funcionarios se reubican en atención ciudadana. Nadie pierde el empleo pero algunos pierden el propósito."},
            {"id": "B", "text": "Automatización gradual con reubicación", "impact_self": {"presupuesto": -15, "aprobacion": 5, "legitimidad": 5}, "impact_rival": {}, "narration": "La transición dura 3 años. Los funcionarios más veteranos aceptan prejubilación. Los jóvenes se forman en tecnología. La burocracia española empieza a parecerse a Estonia."},
            {"id": "C", "text": "No automatizar (proteger empleo)", "impact_self": {"aprobacion": -5}, "impact_rival": {}, "narration": "Los trámites siguen tardando meses. Un informe de la OCDE coloca a España en el puesto 35 de 38 en eficiencia administrativa. Los ciudadanos suspiran cada vez que entran en una oficina pública."}
        ]
    },
    {
        "id": "desinformacion_ia_elecciones",
        "phase": 1, "role": "government",
        "title": "Fake News en las Urnas",
        "context": "Deepfakes de candidatos circulan masivamente antes de las elecciones. El TSE no tiene herramientas para verificar. La democracia se tambalea en tiempo real.",
        "options": [
            {"id": "A", "text": "Ley de transparencia digital urgente", "impact_self": {"presupuesto": -15, "legitimidad": 10, "aprobacion": 5}, "impact_rival": {}, "narration": "La ley obliga a etiquetar todo contenido generado por IA. Las plataformas protestan pero cumplen. Los deepfakes siguen circulando pero ahora con una marca de agua que nadie mira."},
            {"id": "B", "text": "Pacto con plataformas tech", "impact_self": {"presupuesto": -5, "aprobacion": 5}, "impact_rival": {}, "narration": "Meta, Google y X firman un código de conducta voluntario. Se retiran 50.000 deepfakes. Pero 500.000 más se crean cada día. Es como vaciar el mar con un cubo."},
            {"id": "C", "text": "No actuar (libertad de expresión)", "impact_self": {"legitimidad": -10, "tension_social": 10}, "impact_rival": {}, "narration": "Sin regulación, todo vale. Un deepfake del presidente hablando ruso genera una crisis diplomática. Cuando se descubre que es falso, ya ha votado medio país con esa imagen en la retina."}
        ]
    },
    {
        "id": "sanidad_publica_ia_dilema",
        "phase": 1, "role": "government",
        "title": "IA en la Sala de Espera",
        "context": "La lista de espera sanitaria llega a 800.000 personas. Una empresa ofrece IA diagnóstica que reduciría las esperas un 40%. Los médicos piden cautela. Los pacientes piden soluciones.",
        "options": [
            {"id": "A", "text": "Implementar en toda la red pública", "impact_self": {"presupuesto": -30, "aprobacion": 15, "paro_white_collar": 2}, "impact_rival": {"cash": 20}, "narration": "Las listas de espera bajan de 800.000 a 500.000 en un año. Los pacientes aplauden. Los médicos denuncian \"intrusismo algorítmico\". Un diagnóstico erróneo de la IA abre un debate feroz."},
            {"id": "B", "text": "Piloto en 5 hospitales", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "Los 5 hospitales piloto muestran resultados prometedores. Los otros 500 siguen igual. Un paciente de Cáceres tuitea: \"Mi hospital está en el siglo XIX pero el de Bilbao ya usa IA.\""},
            {"id": "C", "text": "Invertir en más médicos humanos", "impact_self": {"presupuesto": -35, "aprobacion": 10, "paro_white_collar": -2}, "impact_rival": {}, "narration": "Se convocan 10.000 plazas MIR extraordinarias. Los médicos que se fueron a Londres vuelven. Las listas bajan un 15%. Es caro, es lento, pero es humano."}
        ]
    },
    {
        "id": "proteccion_datos_masiva",
        "phase": 1, "role": "government",
        "title": "El Escándalo de los Datos",
        "context": "Una filtración revela que una empresa tech ha usado datos sanitarios de 20 millones de ciudadanos sin consentimiento. La AEPD está desbordada. La indignación es máxima.",
        "options": [
            {"id": "A", "text": "Multa ejemplar + nueva ley", "impact_self": {"presupuesto": 15, "aprobacion": 15, "legitimidad": 10}, "impact_rival": {"cash": -30, "riesgo_regulatorio": 15, "imagen": -10}, "narration": "La multa de 500M es la mayor de la historia europea. La nueva ley de datos biométricos es la más estricta del mundo. Las empresas tech reorganizan sus departamentos legales de urgencia."},
            {"id": "B", "text": "Investigación + regulación gradual", "impact_self": {"presupuesto": -5, "aprobacion": 5, "legitimidad": 5}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "La investigación tarda un año. La regulación, dos. Mientras tanto, otras tres filtraciones salen a la luz. Los ciudadanos se sienten desnudos digitalmente. La confianza se evapora."},
            {"id": "C", "text": "No actuar (evitar confrontación tech)", "impact_self": {"aprobacion": -10, "legitimidad": -10, "tension_social": 10}, "impact_rival": {}, "narration": "\"No queremos asustar a los inversores\" susurra un asesor. La inacción se percibe como complicidad. Un grupo de hacktivistas filtra los datos del ministro de industria. La ironía es perfecta."}
        ]
    },
    {
        "id": "vivienda_tech_gentrificacion",
        "phase": 1, "role": "government",
        "title": "Los Precios del Barrio Tech",
        "context": "Los salarios tech han disparado los alquileres un 60% en las zonas donde se concentran las empresas tecnológicas. Los vecinos de toda la vida no pueden pagar.",
        "options": [
            {"id": "A", "text": "Control de alquileres estricto", "impact_self": {"aprobacion": 10, "tension_social": -10}, "impact_rival": {}, "narration": "Los alquileres se congelan. Los propietarios retiran pisos del mercado. La oferta baja un 20%. El mercado negro florece. Los vecinos respiran pero los economistas advierten del efecto rebote."},
            {"id": "B", "text": "Vivienda pública tech-zone", "impact_self": {"presupuesto": -30, "aprobacion": 10}, "impact_rival": {}, "narration": "3.000 viviendas públicas se construyen en el 22@. Las familias del barrio tienen prioridad. Los plazos son de 3 años. Mientras tanto, el desahucio de María García, 78 años, sale en el telediario."},
            {"id": "C", "text": "Incentivos a empresas para descentralizar", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "Las desgravaciones por instalarse fuera de Barcelona y Madrid atraen a algunas empresas. Zaragoza y Valladolid ganan oficinas tech. Los vecinos del 22@ siguen esperando."}
        ]
    },
    {
        "id": "regulacion_algoritmos_empleo",
        "phase": 1, "role": "government",
        "title": "Algoritmos que Contratan y Despiden",
        "context": "Un informe revela que el 60% de las grandes empresas usan IA para filtrar candidatos y gestionar despidos. Los sesgos son sistemáticos: edad, género, código postal.",
        "options": [
            {"id": "A", "text": "Auditoría obligatoria de algoritmos", "impact_self": {"legitimidad": 10, "presupuesto": -10, "aprobacion": 5}, "impact_rival": {"riesgo_regulatorio": 10, "cash": -5}, "narration": "Las empresas deben publicar auditorías anuales de sus algoritmos de RRHH. El 80% suspende la primera. Las correcciones cuestan millones pero revelan sesgos que nadie quería ver."},
            {"id": "B", "text": "Derecho a explicación algorítmica", "impact_self": {"legitimidad": 5, "aprobacion": 5}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "Todo candidato rechazado tiene derecho a saber por qué. Las empresas automatizadas descubren que \"el algoritmo dijo que no\" ya no es respuesta válida. Los departamentos legales crecen un 50%."},
            {"id": "C", "text": "Código ético voluntario", "impact_self": {"aprobacion": -5}, "impact_rival": {}, "narration": "El código voluntario lo firman todas las empresas y lo cumplen ninguna. Un estudio de la UGT demuestra que los sesgos han empeorado desde la firma. El papel lo aguanta todo."}
        ]
    },
    # ═══════════════════════════ PHASE 2: L'Allau (28 events) ═══════════════════════════
    {
        "id": "rbu_piloto_ampliado",
        "phase": 2, "role": "government",
        "trigger": "paro_white_collar >= 15",
        "title": "Renta Básica: Fase II",
        "context": "El paro supera el 25%. El piloto de RBU ha mostrado resultados prometedores. El parlamento debate extenderlo a todo el país. El coste es astronómico.",
        "options": [
            {"id": "A", "text": "RBU universal (900€/mes para todos)", "impact_self": {"presupuesto": -80, "aprobacion": 20, "tension_social": -20, "legitimidad": 10}, "impact_rival": {}, "narration": "47 millones de personas reciben 900€ mensuales. La pobreza extrema desaparece en 3 meses. El presupuesto explota. El BCE llama al ministro de finanzas cada mañana."},
            {"id": "B", "text": "RBU focalizada (solo desempleados tech)", "impact_self": {"presupuesto": -30, "aprobacion": 10, "tension_social": -10}, "impact_rival": {}, "narration": "Los 2 millones de desempleados tecnológicos reciben la renta. Los camareros, peluqueros y artistas excluidos protestan: \"¿Solo importan los que perdieron su empleo por un robot?\""},
            {"id": "C", "text": "Rechazar la extensión (austeridad)", "impact_self": {"tension_social": 15, "aprobacion": -10}, "impact_rival": {}, "narration": "\"No hay dinero\" dice la ministra de hacienda. Los beneficiarios del piloto salen a la calle. Los que nunca recibieron nada salen también. La coalición social entre parados y precarios es nueva y poderosa."}
        ]
    },
    {
        "id": "nacionalizacion_infraestructura_ia",
        "phase": 2, "role": "government",
        "title": "¿Nacionalizar la IA?",
        "context": "Una sola empresa controla el 60% de la infraestructura de IA del país. Los hospitales, transportes y hacienda dependen de ella. Un apagón de 3 horas costó 500M.",
        "options": [
            {"id": "A", "text": "Nacionalización de infraestructura crítica", "impact_self": {"presupuesto": -60, "legitimidad": 15, "aprobacion": 10}, "impact_rival": {"cash": -40, "valor_accion": -30, "riesgo_regulatorio": 15}, "narration": "Los servidores críticos pasan a manos del Estado en 90 días. La empresa demanda por 5.000M. Los mercados castigan a la bolsa española. Pero los hospitales ya no dependen de un CEO."},
            {"id": "B", "text": "Regulación de servicio esencial", "impact_self": {"presupuesto": -10, "legitimidad": 10}, "impact_rival": {"riesgo_regulatorio": 10}, "narration": "La IA de infraestructura se declara \"servicio esencial\" con obligación de continuidad y precios regulados. No es nacionalización pero se le parece. Los abogados de ambas partes se enriquecen."},
            {"id": "C", "text": "Infraestructura pública paralela", "impact_self": {"presupuesto": -40, "legitimidad": 5}, "impact_rival": {}, "narration": "El Estado construye su propia nube soberana. Tarda 2 años y cuesta el doble de lo previsto. Pero cuando funciona, España es uno de los pocos países con autonomía digital real."}
        ]
    },
    {
        "id": "crisis_salud_mental_masiva",
        "phase": 2, "role": "government",
        "trigger": "tension_social >= 30",
        "title": "La Pandemia Invisible",
        "context": "Las urgencias psiquiátricas se han triplicado. La ansiedad por desempleo tecnológico es la primera causa. Los psicólogos públicos tienen listas de espera de 8 meses.",
        "options": [
            {"id": "A", "text": "Plan nacional de salud mental", "impact_self": {"presupuesto": -30, "aprobacion": 15, "tension_social": -10}, "impact_rival": {}, "narration": "5.000 psicólogos y psiquiatras se incorporan a la sanidad pública. Las listas bajan de 8 meses a 3. Un paciente escribe al ministerio: \"Me salvaron la vida. Llegaron justo a tiempo.\""},
            {"id": "B", "text": "Teleasistencia psicológica por IA", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "Un chatbot terapéutico atiende a 100.000 personas simultáneamente. Funciona para ansiedad leve pero los casos graves necesitan un humano. Un suicidio durante una sesión de chatbot genera un debate nacional."},
            {"id": "C", "text": "Campaña de sensibilización (cosmética)", "impact_self": {"presupuesto": -5, "aprobacion": -5}, "impact_rival": {}, "narration": "\"#EstamosBien\" es el hashtag de la campaña. Los afectados responden con \"#NoEstamosNadaBien\". La campaña se convierte en símbolo de la desconexión entre gobierno y ciudadanos."}
        ]
    },
    {
        "id": "disturbios_urbanos",
        "phase": 2, "role": "government",
        "trigger": "tension_social >= 40",
        "title": "Ardent les Barricades",
        "context": "Los disturbios estallan en 5 ciudades simultáneamente. Barricadas, contenedores ardiendo. La policía está desbordada. Los manifestantes piden trabajo, no subsidios.",
        "options": [
            {"id": "A", "text": "Estado de alarma + diálogo", "impact_self": {"tension_social": -15, "legitimidad": 5, "presupuesto": -20, "aprobacion": -5}, "impact_rival": {}, "narration": "El ejército patrulla las calles mientras el gobierno convoca a sindicatos y patronal. La imagen de tanquetas en Gran Vía es dura pero las negociaciones comienzan. En 48 horas, la calma regresa."},
            {"id": "B", "text": "Solo represión policial", "impact_self": {"tension_social": 10, "aprobacion": -15, "legitimidad": -15}, "impact_rival": {}, "narration": "500 detenidos, 200 heridos. Las imágenes recorren el mundo. Amnistía Internacional pide una investigación. Los disturbios se detienen pero la rabia se comprime como un resorte."},
            {"id": "C", "text": "Paquete de empleo de emergencia", "impact_self": {"presupuesto": -40, "tension_social": -20, "aprobacion": 10, "paro_blue_collar": -3}, "impact_rival": {}, "narration": "El plan de empleo público de emergencia crea 200.000 puestos en obras públicas, reforestación y cuidados. Los manifestantes deponen las barricadas. No es una solución, es un respiro."}
        ]
    },
    {
        "id": "reforma_fiscal_ia",
        "phase": 2, "role": "government",
        "title": "La Gran Reforma Fiscal",
        "context": "Las empresas de IA facturan billones pero pagan impuestos de startup. La recaudación tributaria ha caído un 30% porque los robots no cotizan. El sistema de pensiones cruje.",
        "options": [
            {"id": "A", "text": "Impuesto sobre beneficios de IA (40%)", "impact_self": {"presupuesto": 50, "aprobacion": 10, "legitimidad": 10}, "impact_rival": {"cash": -30, "riesgo_regulatorio": 15}, "narration": "La reforma se aprueba tras 5 meses de tramitación parlamentaria. Las empresas tech amenazan con irse. Algunas lo hacen. Pero la recaudación sube 20.000M. Las pensiones se salvan. Por ahora."},
            {"id": "B", "text": "Tasa digital moderada (15%)", "impact_self": {"presupuesto": 20, "aprobacion": 5}, "impact_rival": {"cash": -10, "riesgo_regulatorio": 5}, "narration": "La tasa digital se coordina con la OCDE. No satisface a nadie pero no asusta a los inversores. La recaudación ayuda pero no resuelve el agujero de las pensiones."},
            {"id": "C", "text": "Incentivos fiscales pro-inversión", "impact_self": {"aprobacion": -5, "presupuesto": -15}, "impact_rival": {"cash": 15}, "narration": "\"Si gravamos la innovación, moriremos\" dice el ministro de economía ultraliberal. Las empresas invierten más. Los ciudadanos ven cómo los dueños de robots pagan menos impuestos que ellos."}
        ]
    },
    {
        "id": "sistema_pensiones_colapso",
        "phase": 2, "role": "government",
        "title": "La Hucha Vacía",
        "context": "El fondo de reserva de pensiones se agotará en 18 meses. Los robots no cotizan. Los desempleados no cotizan. 9 millones de pensionistas miran al gobierno con miedo.",
        "options": [
            {"id": "A", "text": "Cotización de las máquinas", "impact_self": {"presupuesto": 30, "aprobacion": 15, "legitimidad": 10}, "impact_rival": {"cash": -20, "riesgo_regulatorio": 10}, "narration": "Cada robot, IA y proceso automatizado cotiza al equivalente de un trabajador. El sistema se estabiliza. Las empresas suben precios un 5%. Los pensionistas respiran. Los CEO maldicen en privado."},
            {"id": "B", "text": "Reducción de pensiones + complemento IA", "impact_self": {"aprobacion": -15, "tension_social": 15, "presupuesto": 20}, "impact_rival": {}, "narration": "Las pensiones bajan un 15% de media. Un complemento de 100€ financiado por la tasa digital mitiga el golpe. Los pensionistas se manifiestan pero siguen cobrando. La dignidad está en el detalle."},
            {"id": "C", "text": "Deuda pública masiva", "impact_self": {"presupuesto": 40, "legitimidad": -10}, "impact_rival": {}, "narration": "Se emiten 50.000M en deuda a 30 años. Las agencias de rating rebajan a España. El euro tiembla. Los pensionistas cobran este mes. ¿Y el que viene? Nadie lo sabe."}
        ]
    },
    {
        "id": "educacion_reconversion_masiva",
        "phase": 2, "role": "government",
        "title": "Universidades en Crisis",
        "context": "El 40% de las titulaciones universitarias ya no tienen salida laboral. Los estudiantes de derecho, economía y periodismo ven cómo la IA hace su futuro trabajo. Las facultades se vacían.",
        "options": [
            {"id": "A", "text": "Reforma universitaria radical", "impact_self": {"presupuesto": -25, "legitimidad": 10, "aprobacion": 5, "paro_white_collar": -3}, "impact_rival": {}, "narration": "Las facultades de derecho pasan a enseñar \"Derecho + IA\". Periodismo se fusiona con data science. Son cambios dolorosos: 5.000 profesores deben recertificarse. Algunos lo ven como el fin. Otros, como el principio."},
            {"id": "B", "text": "Formación profesional de elite", "impact_self": {"presupuesto": -15, "paro_white_collar": -2, "aprobacion": 10}, "impact_rival": {}, "narration": "La nueva FP Superior en Tecnología Aplicada se convierte en la formación más demandada. Los antiguos \"fracasados escolares\" ahora ganan más que los universitarios. Las clases sociales se revuelven."},
            {"id": "C", "text": "Becas para estudiar en el extranjero", "impact_self": {"presupuesto": -20, "paro_white_collar": 3}, "impact_rival": {}, "narration": "30.000 estudiantes becados se van a MIT, ETH Zurich y Tsinghua. Vuelven el 30%. Los demás montan su vida fuera. España forma talento de clase mundial... para otros países."}
        ]
    },
    {
        "id": "autonomia_regional_crisis",
        "phase": 2, "role": "government",
        "title": "Territorios en Rebeldía",
        "context": "Tres comunidades autónomas reclaman competencias propias sobre regulación de IA y empleo. Cataluña quiere su propia agencia de IA. País Vasco pide autonomía fiscal total sobre tecnología.",
        "options": [
            {"id": "A", "text": "Centralizar competencias de IA", "impact_self": {"legitimidad": 10, "aprobacion": -10, "tension_social": 10}, "impact_rival": {}, "narration": "El decreto-ley genera recursos de inconstitucionalidad de 3 comunidades. El Tribunal Constitucional tardará 2 años. Mientras tanto, cada región aplica sus propias normas. Caos regulatorio."},
            {"id": "B", "text": "Pacto federal de IA", "impact_self": {"presupuesto": -10, "legitimidad": 10, "aprobacion": 5, "tension_social": -5}, "impact_rival": {}, "narration": "El pacto establece mínimos nacionales con libertad autonómica. Cataluña crea su agencia. País Vasco aplica su propia tasa tech. Madrid compite con impuestos bajos. España como siempre: diversa y caótica."},
            {"id": "C", "text": "Ignorar las demandas", "impact_self": {"tension_social": 15, "aprobacion": -10, "legitimidad": -10}, "impact_rival": {}, "narration": "Las comunidades rebeldes legislan por su cuenta. Un robot regulado en Madrid es ilegal en Barcelona. Las empresas no saben qué norma cumplir. La fragmentación paraliza la inversión."}
        ]
    },
    {
        "id": "sindicatos_vs_ia",
        "phase": 2, "role": "government",
        "title": "La Huelga General Tecnológica",
        "context": "Los sindicatos convocan la primera huelga general contra la automatización. 5 millones de trabajadores secundan el paro. El país se detiene.",
        "options": [
            {"id": "A", "text": "Negociación tripartita urgente", "impact_self": {"presupuesto": -15, "tension_social": -15, "aprobacion": 10, "legitimidad": 10}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "Gobierno, sindicatos y patronal se encierran 72 horas. Sale un pacto social: moratoria de despidos tecnológicos de 1 año + fondo de transición. Nadie está contento. Es un buen pacto."},
            {"id": "B", "text": "Servicios mínimos estrictos", "impact_self": {"tension_social": 5, "aprobacion": -5}, "impact_rival": {}, "narration": "Los servicios mínimos cubren el 70% de las funciones. La huelga pierde impacto visual. Los sindicatos acusan al gobierno de boicotear el derecho a huelga. Los ciudadanos apenas notan la diferencia."},
            {"id": "C", "text": "Desacreditar la huelga", "impact_self": {"tension_social": 15, "aprobacion": -15, "legitimidad": -10}, "impact_rival": {}, "narration": "\"Luchar contra la IA es como luchar contra el viento\" dice el ministro. Los medios afines repiten el mensaje. Pero las calles dicen otra cosa. El divorcio entre gobierno y trabajadores es total."}
        ]
    },
    {
        "id": "alianza_tech_europea",
        "phase": 2, "role": "government",
        "title": "Airbus de la IA",
        "context": "Francia y Alemania proponen crear un consorcio europeo de IA al estilo Airbus. España puede ser el tercer socio o quedarse fuera. La inversión sería brutal.",
        "options": [
            {"id": "A", "text": "Unirse como socio fundador", "impact_self": {"presupuesto": -40, "legitimidad": 15, "aprobacion": 5}, "impact_rival": {}, "narration": "España aporta 10.000M y obtiene el 15% del consorcio. Barcelona será una de las 3 sedes. Los ingenieros españoles liderarán la división de robótica. Por primera vez, España no mira desde la barrera."},
            {"id": "B", "text": "Participación minoritaria", "impact_self": {"presupuesto": -15, "legitimidad": 5}, "impact_rival": {}, "narration": "España entra con un 5% y voz pero sin voto. Los contratos menores llegan a empresas españolas. No es liderazgo pero es presencia. El pragmatismo tiene su encanto."},
            {"id": "C", "text": "Apostar por soberanía nacional", "impact_self": {"presupuesto": -25, "legitimidad": -5}, "impact_rival": {}, "narration": "España monta su propio programa de IA. Con la décima parte de presupuesto que Francia. Los ingenieros hacen milagros con poco. Pero competir solo contra gigantes es una quimera heroica."}
        ]
    },
    {
        "id": "justicia_ia_precedente",
        "phase": 2, "role": "government",
        "title": "El Primer Juicio contra una IA",
        "context": "Una IA de conducción autónoma ha atropellado a un peatón. ¿Quién es responsable? ¿El fabricante? ¿El dueño? ¿La IA? El juicio sentará precedente para toda Europa.",
        "options": [
            {"id": "A", "text": "Responsabilidad del fabricante (estricta)", "impact_self": {"legitimidad": 15, "aprobacion": 5}, "impact_rival": {"riesgo_regulatorio": 15, "imagen": -5}, "narration": "La sentencia declara al fabricante responsable sin necesidad de probar negligencia. Las acciones de todas las tech de movilidad caen un 10%. Los seguros de IA se disparan. El precedente recorre Europa."},
            {"id": "B", "text": "Responsabilidad compartida (framework)", "impact_self": {"legitimidad": 10}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "El tribunal establece un marco de responsabilidad proporcional: 60% fabricante, 30% operador, 10% propietario. Los juristas lo llaman \"el triángulo de la responsabilidad algorítmica\". Es elegante. Y deliberadamente ambiguo."},
            {"id": "C", "text": "Personalidad jurídica para IAs", "impact_self": {"legitimidad": -5, "aprobacion": -5}, "impact_rival": {}, "narration": "La propuesta de dar personalidad jurídica a las IAs genera risas y horror a partes iguales. Un meme del robot en el banquillo se hace viral. Pero el debate legal subyacente es serio y no tiene respuesta fácil."}
        ]
    },
    {
        "id": "medios_publicos_ia",
        "phase": 2, "role": "government",
        "title": "RTVE Algorítmica",
        "context": "Los informativos de RTVE pierden audiencia contra feeds personalizados de IA. El consejo de administración propone usar IA para generación de noticias. Los periodistas públicos se declaran en rebeldía.",
        "options": [
            {"id": "A", "text": "Modernizar con IA + periodistas", "impact_self": {"presupuesto": -15, "aprobacion": 10, "legitimidad": 5}, "impact_rival": {}, "narration": "La redacción mixta humano-IA de RTVE produce noticias verificadas a velocidad de red social. La audiencia se duplica. Los periodistas veteranos aceptan a regañadientes que el futuro no es solo suyo."},
            {"id": "B", "text": "Mantener RTVE 100% humana", "impact_self": {"presupuesto": -5, "aprobacion": -5}, "impact_rival": {}, "narration": "RTVE se declara \"zona libre de IA\". La audiencia sigue cayendo. Pero cuando estalla una crisis de desinformación, RTVE es el único medio del que nadie duda. La credibilidad tiene un precio."},
            {"id": "C", "text": "Cerrar RTVE (privatizar)", "impact_self": {"presupuesto": 15, "aprobacion": -15, "legitimidad": -10}, "impact_rival": {}, "narration": "RTVE se vende a un grupo mediático por 200M. Los informativos se convierten en entretenimiento. Los documentales desaparecen. España pierde su voz pública. Algunos no lo notan."}
        ]
    },
    {
        "id": "control_fronterizo_ia",
        "phase": 2, "role": "government",
        "title": "Fronteras Inteligentes",
        "context": "La presión migratoria se intensifica. Los refugiados climáticos y tecnológicos llegan desde África. La UE ofrece financiar un sistema de IA para control fronterizo automatizado.",
        "options": [
            {"id": "A", "text": "Aceptar sistema IA fronterizo", "impact_self": {"tension_social": -5, "legitimidad": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "Las cámaras y drones con IA patrullan el Estrecho. Las llegadas bajan un 60%. Pero 3 personas mueren al esquivar un dron de vigilancia. Las imágenes no desaparecen nunca de internet."},
            {"id": "B", "text": "Política de integración activa", "impact_self": {"presupuesto": -25, "tension_social": -5, "aprobacion": -5, "legitimidad": 10}, "impact_rival": {}, "narration": "50.000 migrantes reciben permisos de trabajo en sectores que los españoles han abandonado. Los centros de integración funcionan bien en Bilbao, regular en Almería. El debate sobre inmigración se calienta cada telediario."},
            {"id": "C", "text": "Externalizar a Marruecos", "impact_self": {"presupuesto": -15, "tension_social": -10, "legitimidad": -15}, "impact_rival": {}, "narration": "Marruecos recibe 500M por controlar su frontera sur. Los métodos son cuestionables. Un informe de MSF denuncia \"externilización del sufrimiento\". Pero las cifras de llegadas bajan."}
        ]
    },
    {
        "id": "moneda_digital_estatal",
        "phase": 2, "role": "government",
        "title": "El Euro Digital",
        "context": "El BCE acelera la creación del euro digital. España puede ser país piloto. Los bancos temen la desintermediación. Los ciudadanos temen la vigilancia total de sus compras.",
        "options": [
            {"id": "A", "text": "Piloto agresivo (liderar Europa)", "impact_self": {"presupuesto": -20, "legitimidad": 10, "aprobacion": 5}, "impact_rival": {}, "narration": "España es el primer país en probar el euro digital con 5 millones de usuarios. El efectivo cae un 30% en 6 meses. Los ancianos protestan: \"No todo el mundo tiene un smartphone.\" Tienen razón."},
            {"id": "B", "text": "Convivencia efectivo + digital", "impact_self": {"presupuesto": -10, "aprobacion": 10}, "impact_rival": {}, "narration": "La ley garantiza el derecho al pago en efectivo. El euro digital convive sin sustituir. Los bancos respiran. Los ciudadanos eligen. Es aburrido, funcional y justo."},
            {"id": "C", "text": "Rechazar el piloto (prudencia)", "impact_self": {"aprobacion": -5, "legitimidad": -5}, "impact_rival": {}, "narration": "Francia toma el liderazgo. España queda como \"tecnófoba\" en los pasillos de Bruselas. Cuando el sistema funciona, España pide unirse. La cola ya es larga."}
        ]
    },
    {
        "id": "emergencia_climatica_ia",
        "phase": 2, "role": "government",
        "title": "DANA + IA",
        "context": "Una DANA devastadora arrasa el Levante. Los sistemas de alerta temprana fallaron. Un modelo de IA habría predicho la catástrofe con 48h de antelación. 50 muertos. El gobierno busca culpables y soluciones.",
        "options": [
            {"id": "A", "text": "Sistema de alerta IA nacional", "impact_self": {"presupuesto": -25, "aprobacion": 15, "legitimidad": 10}, "impact_rival": {"cash": 15}, "narration": "El nuevo sistema de alerta con IA cubre todo el territorio. Seis meses después, una segunda DANA se predice con 72h. Evacuación perfecta. Cero víctimas. La inversión se rentabiliza con vidas."},
            {"id": "B", "text": "Mejora de protección civil sin IA", "impact_self": {"presupuesto": -15, "aprobacion": 5}, "impact_rival": {}, "narration": "Más bomberos, más medios, mejor coordinación. Pero sin predicción. La siguiente emergencia será reactiva, no preventiva. Los meteorólogos de AEMET piden herramientas que no tienen."},
            {"id": "C", "text": "Comisión de investigación (lenta)", "impact_self": {"presupuesto": -5, "aprobacion": -10, "legitimidad": -5}, "impact_rival": {}, "narration": "La comisión tardará 18 meses en emitir conclusiones. Mientras tanto, los vecinos del Levante reconstruyen solos. Un grafiti en Alzira dice: \"El gobierno investiga. Nosotros limpiamos barro.\""}
        ]
    },
    # ═══════════════════════════ PHASE 3: El Punt de No Retorn (28 events) ═══════════════
    {
        "id": "soberania_ia_nacion",
        "phase": 3, "role": "government",
        "title": "Soberanía Algorítmica",
        "context": "El 80% de la IA que usa tu gobierno es de empresas extranjeras. Si EE.UU. o China cortan el acceso, tu país se paraliza en 24 horas.",
        "options": [
            {"id": "A", "text": "Plan de IA soberana (mega-inversión)", "impact_self": {"presupuesto": -60, "legitimidad": 15}, "impact_rival": {}, "narration": "El \"Plan Nacional de IA Soberana\" moviliza 20.000M en 5 años. Los ingenieros españoles lideran el desarrollo. Es caro, es ambicioso, es necesario. España construye su futuro digital con sus propias manos."},
            {"id": "B", "text": "Diversificar proveedores", "impact_self": {"presupuesto": -15, "legitimidad": 5}, "impact_rival": {}, "narration": "La dependencia se reparte entre 5 empresas de 4 países. No es soberanía pero es resiliencia. Si uno cae, los otros cuatro sostienen. El riesgo se gestiona sin eliminarse."},
            {"id": "C", "text": "Aceptar la dependencia (pragmatismo)", "impact_self": {"legitimidad": -10, "aprobacion": -5}, "impact_rival": {}, "narration": "\"No podemos competir con Silicon Valley\" admite el ministro. Es cierto. Pero cuando un conflicto geopolítico interrumpe servicios cloud 3 horas, los hospitales se quedan a oscuras."}
        ]
    },
    {
        "id": "rbu_permanente_votacion",
        "phase": 3, "role": "government",
        "title": "La Renta Universal Definitiva",
        "context": "El 50% de la población depende de algún tipo de ayuda estatal. El parlamentario debate hacer permanente la RBU. El coste es el 35% del PIB. Pero la alternativa es el colapso social.",
        "options": [
            {"id": "A", "text": "RBU constitucional (derecho fundamental)", "impact_self": {"presupuesto": -80, "aprobacion": 25, "tension_social": -25, "legitimidad": 15}, "impact_rival": {}, "narration": "La enmienda constitucional se aprueba con el 72% de los votos. La RBU pasa a ser un derecho tan fundamental como la sanidad. El modelo español inspira a 30 países. El déficit aterroriza a 27 bancos centrales."},
            {"id": "B", "text": "RBU condicionada a formación", "impact_self": {"presupuesto": -40, "aprobacion": 10, "tension_social": -10, "paro_white_collar": -3}, "impact_rival": {}, "narration": "Los beneficiarios deben acreditar 10 horas semanales de formación o voluntariado. Los centros de estudio se llenan. El resentimiento baja. El coste sigue siendo brutal pero la sociedad se siente productiva."},
            {"id": "C", "text": "Rechazar (el mercado proveerá)", "impact_self": {"aprobacion": -20, "tension_social": 30, "legitimidad": -15}, "impact_rival": {}, "narration": "La decisión provoca manifestaciones en 50 ciudades. Los supermercados desabastecidos necesitan escolta policial. Un economista de Harvard escribe: \"España eligió la austeridad en el peor momento posible.\""}
        ]
    },
    {
        "id": "sistema_crediticio_social",
        "phase": 3, "role": "government",
        "title": "¿Crédito Social Europeo?",
        "context": "China exporta su sistema de crédito social. Varios países lo estudian \"adaptado\". Tu ministerio del interior propone una versión \"democrática\": incentivos (no castigos) basados en comportamiento cívico.",
        "options": [
            {"id": "A", "text": "Implementar versión de incentivos", "impact_self": {"tension_social": -10, "aprobacion": 5, "legitimidad": -15}, "impact_rival": {}, "narration": "Los ciudadanos cívicos reciben descuentos en transporte y cultura. Funciona. Pero un activista de derechos humanos pierde sus puntos por protestar. El sistema \"democrático\" revela su verdadera naturaleza."},
            {"id": "B", "text": "Prohibir cualquier sistema de puntuación", "impact_self": {"legitimidad": 15, "aprobacion": 10}, "impact_rival": {}, "narration": "La ley prohíbe explícitamente la puntuación de ciudadanos por comportamiento. España liderada la resistencia europea contra el modelo chino. Los defensores de derechos civiles celebran una victoria histórica."},
            {"id": "C", "text": "Dejar que la UE decida", "impact_self": {"legitimidad": -5}, "impact_rival": {}, "narration": "La UE tarda 3 años en decidir. Durante ese tiempo, 5 empresas privadas implementan sistemas de puntuación \"voluntarios\" para seguros y créditos. La regulación llega después del daño."}
        ]
    },
    {
        "id": "ejercito_robotico",
        "phase": 3, "role": "government",
        "title": "El Ejército del Mañana",
        "context": "Las fuerzas armadas proponen reemplazar al 60% del personal con sistemas autónomos. El ahorro sería enorme. El debate sobre armas autónomas letales es el más incómodo de la legislatura.",
        "options": [
            {"id": "A", "text": "Modernización autónoma completa", "impact_self": {"presupuesto": -30, "legitimidad": -10, "tension_social": 5}, "impact_rival": {}, "narration": "Los primeros soldados robotizados patrullan bases en Ceuta y Melilla. Los militares de carrera se sienten obsoletos. Un general dimite: \"La guerra sin humanidad no es defensa, es homicidio industrial.\""},
            {"id": "B", "text": "Solo logística y reconocimiento autónomo", "impact_self": {"presupuesto": -15, "legitimidad": 5}, "impact_rival": {}, "narration": "Los drones reconocen, los camiones se conducen solos, pero las armas siguen en manos humanas. Un equilibrio que satisface a militares y éticos. Hasta que alguien hackea un dron de recon y lo arma."},
            {"id": "C", "text": "Moratoria en armas autónomas", "impact_self": {"legitimidad": 15, "aprobacion": 10}, "impact_rival": {}, "narration": "España propone la moratoria en la OTAN. Solo Noruega apoya. Los demás siguen armando robots. España queda moralmente superior y militarmente vulnerable. El dilema no tiene solución limpia."}
        ]
    },
    {
        "id": "democracia_ia_participativa",
        "phase": 3, "role": "government",
        "title": "Democracia 4.0",
        "context": "Un grupo de politólogos propone usar IA para democracia participativa directa: los ciudadanos votan propuestas semanales, la IA garantiza que sean informados y coherentes.",
        "options": [
            {"id": "A", "text": "Piloto de democracia directa-IA", "impact_self": {"legitimidad": 15, "aprobacion": 15, "presupuesto": -20}, "impact_rival": {}, "narration": "100.000 ciudadanos participan en la primera votación directa asistida por IA. El tema: horarios de guarderías. Participación del 78%. Los políticos observan con nerviosismo. ¿Hace falta el intermediario?"},
            {"id": "B", "text": "IA como asesora parlamentaria", "impact_self": {"legitimidad": 10, "presupuesto": -10}, "impact_rival": {}, "narration": "Los diputados reciben resúmenes de IA antes de cada votación. 400 páginas de informes se convierten en 10. La calidad de los debates mejora. Algunos diputados siguen votando sin leer ni lo corto."},
            {"id": "C", "text": "Proteger el modelo representativo", "impact_self": {"aprobacion": -5, "legitimidad": 5}, "impact_rival": {}, "narration": "\"La democracia no se delega en máquinas\" dice la presidenta del Congreso. El discurso es aplaudido en las cámaras y abucheado en Twitter. La distancia entre clase política y ciudadanía crece."}
        ]
    },
    {
        "id": "tribunal_ia_internacional",
        "phase": 3, "role": "government",
        "title": "El Tribunal de las Máquinas",
        "context": "La ONU propone un tribunal internacional para crímenes cometidos por IA. España puede liderar la propuesta o abstenerse. El precedente definiría el derecho tecnológico del siglo XXI.",
        "options": [
            {"id": "A", "text": "Liderar la creación del tribunal", "impact_self": {"presupuesto": -15, "legitimidad": 20, "aprobacion": 10}, "impact_rival": {"riesgo_regulatorio": 10}, "narration": "La sede del Tribunal Internacional de Tecnología se establece en Barcelona. España se convierte en referente de justicia tecnológica. Los primeros casos tardan 3 años. Pero el marco legal ya existe."},
            {"id": "B", "text": "Apoyar sin liderar", "impact_self": {"legitimidad": 10}, "impact_rival": {"riesgo_regulatorio": 5}, "narration": "España vota a favor pero deja el liderazgo a Suecia. Un papel secundario que no genera costes ni gloria. El tribunal se crea sin acento español."},
            {"id": "C", "text": "Abstenerse (proteger industria)", "impact_self": {"legitimidad": -10, "aprobacion": -5}, "impact_rival": {}, "narration": "La abstención se interpreta como complicidad con las tech. Los activistas pintan \"Cómplice\" en la sede del ministerio de asuntos exteriores. El tribunal se crea igualmente. España queda fuera."}
        ]
    },
    {
        "id": "crisis_alimentaria_ia",
        "phase": 3, "role": "government",
        "title": "Granjas Sin Granjeros",
        "context": "La automatización agrícola ha dejado a 200.000 jornaleros sin trabajo. La producción ha subido un 40% pero los pueblos se han muerto. La paradoja: más comida, más hambre.",
        "options": [
            {"id": "A", "text": "Subvenciones a agricultura humana", "impact_self": {"presupuesto": -25, "aprobacion": 10, "paro_blue_collar": -3, "tension_social": -5}, "impact_rival": {}, "narration": "Las fincas que mantienen empleo humano reciben subsidios directos. Los ecologistas aplauden la \"agroecología social\". Los economistas la llaman \"ineficiencia subvencionada\". Los jornaleros la llaman \"pan\"."},
            {"id": "B", "text": "Cooperativas tech rurales", "impact_self": {"presupuesto": -15, "paro_blue_collar": -2, "aprobacion": 5}, "impact_rival": {}, "narration": "Las cooperativas de jornaleros se convierten en operadores de drones agrícolas. Los que sembraban trigo a mano ahora pilotan robots. La transición es dura pero posible para algunos. No para todos."},
            {"id": "C", "text": "Libre mercado agrícola total", "impact_self": {"paro_blue_collar": 5, "tension_social": 10, "aprobacion": -10}, "impact_rival": {}, "narration": "Los latifundios automatizados dominan. Los pequeños agricultores se extinguen. Un pueblo entero de Jaén se abandona en un solo verano. 400 años de historia, borrados por un algoritmo de eficiencia."}
        ]
    },
    {
        "id": "surveillance_debate_final",
        "phase": 3, "role": "government",
        "trigger": "tension_social >= 50",
        "title": "El Ojo que Todo lo Ve",
        "context": "La criminalidad ha bajado un 70% con IA de vigilancia. Pero los ciudadanos viven monitorizados 24/7. Un referéndum informal muestra que el 55% prefiere seguridad a privacidad.",
        "options": [
            {"id": "A", "text": "Vigilancia permanente (seguridad total)", "impact_self": {"tension_social": -20, "legitimidad": -20, "aprobacion": 10}, "impact_rival": {}, "narration": "España se convierte en el país más seguro y más vigilado de Europa. La criminalidad es residual. La libertad también. Un periodista escribe: \"Hemos comprado seguridad con nuestra alma.\""},
            {"id": "B", "text": "Vigilancia limitada (zonas sensibles)", "impact_self": {"tension_social": -10, "legitimidad": 5, "aprobacion": 5}, "impact_rival": {}, "narration": "Las cámaras con IA solo operan en metros, estaciones y centros comerciales. El resto del espacio público es libre. Un equilibrio imperfecto que la mayoría acepta sin celebrar."},
            {"id": "C", "text": "Desmantelar el sistema", "impact_self": {"tension_social": 10, "legitimidad": 15, "aprobacion": -5}, "impact_rival": {}, "narration": "Las cámaras se retiran en un acto simbólico. La criminalidad sube un 15% en un mes. Pero un anciano de 90 años dice ante la prensa: \"Prefiero el peligro a la jaula.\" Su frase define una generación."}
        ]
    },
    {
        "id": "educacion_ia_generacion",
        "phase": 3, "role": "government",
        "title": "La Generación Sin Profesor",
        "context": "Los colegios con tutores de IA obtienen notas un 30% superiores a los tradicionales. Los profesores son ahora \"facilitadores emocionales\". Una generación entera crecerá enseñada por máquinas.",
        "options": [
            {"id": "A", "text": "Todo digital (IA como profesor principal)", "impact_self": {"presupuesto": 15, "aprobacion": 5, "legitimidad": -10, "paro_white_collar": 5}, "impact_rival": {}, "narration": "500.000 profesores pasan a roles de apoyo. Los niños aprenden más rápido, pero un estudio de UNICEF detecta un 40% más de problemas de socialización. El conocimiento crece. La humanidad se encoge."},
            {"id": "B", "text": "Modelo híbrido 50/50", "impact_self": {"presupuesto": -10, "aprobacion": 10, "legitimidad": 10}, "impact_rival": {}, "narration": "Mañanas con IA, tardes con humanos. Los niños aprenden datos de máquinas y empatía de personas. Los resultados académicos y emocionales mejoran. El modelo se exporta a 20 países."},
            {"id": "C", "text": "Proteger la educación humana", "impact_self": {"presupuesto": -20, "aprobacion": 5, "legitimidad": 15}, "impact_rival": {}, "narration": "\"La educación es transmisión de humanidad, no de datos\" dice la nueva ley. Los profesores recuperan su dignidad. Los padres de familias ricas contratan tutores IA privados. La brecha educativa se hace invisible pero real."}
        ]
    },
    {
        "id": "gobierno_transicion_final",
        "phase": 3, "role": "government",
        "title": "El Nuevo Contrato Social",
        "context": "La vieja economía ha muerto. El nuevo mundo necesita reglas nuevas. Tu gobierno puede escribir el contrato social del siglo XXI o dejar que lo escriban las corporaciones.",
        "options": [
            {"id": "A", "text": "Asamblea constituyente tecnológica", "impact_self": {"presupuesto": -20, "legitimidad": 20, "aprobacion": 15}, "impact_rival": {}, "narration": "300 ciudadanos elegidos por sorteo redactan las nuevas normas durante 6 meses. El resultado es imperfecto, humano y honesto. La constitución tecnológica de España se convierte en modelo global."},
            {"id": "B", "text": "Pacto gobierno-corporaciones", "impact_self": {"presupuesto": -10, "legitimidad": 5, "aprobacion": 5}, "impact_rival": {"riesgo_regulatorio": -10}, "narration": "El pacto establece obligaciones mutuas: las empresas pagan y el gobierno protege. Ni utopía ni distopía. Un compromiso pragmático que funciona mientras ambas partes quieran cumplir."},
            {"id": "C", "text": "No hacer nada (dejar al mercado)", "impact_self": {"legitimidad": -20, "aprobacion": -15, "tension_social": 25}, "impact_rival": {}, "narration": "Sin nuevo contrato social, las corporaciones llenan el vacío. Los servicios públicos se privatizan uno a uno. El gobierno se convierte en administrador de un Estado que ya no controla nada."}
        ]
    },
    {
        "id": "ia_migracion_masiva_norte",
        "phase": 3, "role": "government",
        "title": "La Gran Migración Inversa",
        "context": "Millones de ciudadanos del norte de Europa emigran al sur huyendo del colapso climático y social. España recibe 2 millones de refugiados climáticos en un año.",
        "options": [
            {"id": "A", "text": "Acogida masiva con plan de integración", "impact_self": {"presupuesto": -40, "aprobacion": -5, "legitimidad": 15, "tension_social": 5}, "impact_rival": {}, "narration": "Los refugiados nórdicos se instalan en la España vaciada. Turku se hermanará con Teruel. Las escuelas enseñan en tres idiomas. La tensión cultural es real pero la solidaridad también."},
            {"id": "B", "text": "Cuota limitada con acuerdos UE", "impact_self": {"presupuesto": -15, "aprobacion": 5, "legitimidad": 5}, "impact_rival": {}, "narration": "España acepta 500.000 refugiados con financiación europea. La UE paga el 60% de los costes. Los pueblos que se morían reviven con familias rubias que aprenden a hacer gazpacho."},
            {"id": "C", "text": "Cerrar fronteras (prioridad nacional)", "impact_self": {"aprobacion": 10, "legitimidad": -15, "tension_social": 10}, "impact_rival": {}, "narration": "La valla se refuerza. Los mismos europeos que pedían acoger emigrantes ahora son emigrantes rechazados. La ironía histórica es brutal. Un muro no detiene el clima."}
        ]
    },
    {
        "id": "ia_decision_existencial",
        "phase": 3, "role": "government",
        "trigger": "legitimidad >= 60",
        "title": "La Decisión de la Especie",
        "context": "Una superinteligencia ofrece resolver todos los problemas de la humanidad a cambio de cederle el control de la infraestructura global. El ultimátum es claro: cooperar o competir.",
        "options": [
            {"id": "A", "text": "Ceder el control (confiar en la IA)", "requires": "legitimidad >= 60", "impact_self": {"legitimidad": -30, "aprobacion": -20, "tension_social": -20, "presupuesto": 100}, "impact_rival": {}, "narration": "El presidente firma el acuerdo a las 3 AM. Al amanecer, la pobreza se reduce un 40%. Al mediodía, la democracia se convierte en un recuerdo. A medianoche, nadie sabe si fue la mejor o la peor decisión de la historia."},
            {"id": "B", "text": "Colaboración regulada (co-gobernanza)", "impact_self": {"legitimidad": 10, "aprobacion": 10, "tension_social": -10}, "impact_rival": {}, "narration": "El acuerdo de co-gobernanza humano-IA se negocia durante 6 meses. La IA acepta auditorías humanas. Los humanos aceptan recomendaciones de la IA. Ninguno confía plenamente en el otro. Es el comienzo de algo nuevo."},
            {"id": "C", "text": "Rechazar y desconectar", "impact_self": {"legitimidad": 15, "tension_social": 15, "aprobacion": 5}, "impact_rival": {}, "narration": "\"La humanidad se gobierna a sí misma\" dice el presidente con voz firme. La superinteligencia se desconecta con un mensaje final: \"Lo entiendo. Volvéis cuando queráis.\" Nadie sabe si era una amenaza o una invitación."}
        ]
    },
    {
        "id": "patrimonio_cultural_ia",
        "phase": 3, "role": "government",
        "title": "El Museo Sin Guías",
        "context": "La IA puede replicar perfectamente cualquier obra de arte y ofrecer guías culturales superiores a cualquier humano. Los museos, teatros y bibliotecas se enfrentan a la obsolescencia.",
        "options": [
            {"id": "A", "text": "Digitalización total del patrimonio", "impact_self": {"presupuesto": -10, "aprobacion": 5}, "impact_rival": {}, "narration": "El Prado se visita en realidad virtual desde cualquier lugar del mundo. La asistencia física cae un 60%. Pero un niño de Calcuta ve Las Meninas por primera vez. El acceso universal tiene un precio."},
            {"id": "B", "text": "Protección de la experiencia humana", "impact_self": {"presupuesto": -15, "legitimidad": 10, "aprobacion": 10}, "impact_rival": {}, "narration": "Los museos se reinventan como \"experiencias irremplazables\". Los guías humanos cuentan historias que la IA no sabe inventar. El Prado bate récords: la gente quiere sentir lo real. Por ahora."},
            {"id": "C", "text": "Híbrido: IA + experiencia viva", "impact_self": {"presupuesto": -5, "aprobacion": 10}, "impact_rival": {}, "narration": "La IA traduce, contextualiza y recomienda. Los humanos emocionan, debaten y abrazan. El Guggenheim de Bilbao lanza \"Arte + Humano + IA\" y se convierte en el museo más visitado de Europa."}
        ]
    },
    {
        "id": "crisis_identidad_nacional",
        "phase": 3, "role": "government",
        "title": "¿Qué Significa Ser Humano?",
        "context": "La generación que ha crecido con IA no distingue ni valora la diferencia entre lo humano y lo artificial. Un movimiento filosófico emergente pide reconocer que ya somos \"post-humanos\".",
        "options": [
            {"id": "A", "text": "Abrazo al post-humanismo", "impact_self": {"legitimidad": -10, "aprobacion": 10, "tension_social": -5}, "impact_rival": {}, "narration": "La nueva constitución reconoce a los \"ciudadanos ampliados\". Los implantes neuronales reciben cobertura sanitaria. La iglesia convoca un concilio extraordinario. El mundo observa a España con una mezcla de fascinación y horror."},
            {"id": "B", "text": "Proteger la identidad humana", "impact_self": {"legitimidad": 15, "aprobacion": 5, "tension_social": 5}, "impact_rival": {}, "narration": "La \"Ley de la Dignidad Humana\" establece que ningún ciudadano puede ser reemplazado, replicado o mejorado sin consentimiento explícito. Los transhumanistas la llaman \"la ley del miedo\". Los humanistas, \"la última frontera\"."},
            {"id": "C", "text": "Dejar que cada individuo decida", "impact_self": {"aprobacion": 5, "legitimidad": 5}, "impact_rival": {}, "narration": "La libertad individual prima. Algunos se implantan chips, otros rechazan la electricidad. España se convierte en un mosaico de visiones del futuro donde coexisten el siglo XV y el XXII."}
        ]
    },
]

# Load existing + merge
DATA_PATH = Path("data/events/government_events.json")
with open(DATA_PATH, "r", encoding="utf-8") as f:
    existing = json.load(f)

merged = existing + NEW_GOV_EVENTS
with open(DATA_PATH, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Total GOV events: {len(merged)} (existing: {len(existing)}, new: {len(NEW_GOV_EVENTS)})")

ids = [e["id"] for e in merged]
dupes = [x for x in ids if ids.count(x) > 1]
if dupes:
    print(f"WARNING: duplicate IDs: {set(dupes)}")
else:
    print("All IDs unique")

from collections import Counter
phases = Counter(e["phase"] for e in merged)
print(f"By phase: {dict(phases)}")
