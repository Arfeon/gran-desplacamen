"""Script to generate additional CEO events for El Gran Desplaçament."""
import json
from pathlib import Path

NEW_CEO_EVENTS = [
    # ═══════════════════════════ PHASE 1: La Bretxa (30 events) ═══════════════════════════
    {
        "id": "startup_ia_adquisicion",
        "phase": 1, "role": "ceo",
        "title": "Startup en la Mira",
        "context": "Una startup de Barcelona ha desarrollado un modelo de IA de código abierto que amenaza tu producto estrella. Tu junta directiva se divide entre comprarla o destruirla.",
        "options": [
            {"id": "A", "text": "Adquisición hostil", "impact_self": {"cash": -40, "nivel_tech": 1, "valor_accion": 15}, "impact_rival": {}, "narration": "NeuralCat S.L. pasa a ser una filial. Sus fundadores dimiten el primer día. El código es tuyo. La prensa habla de \"canibalismo corporativo\"."},
            {"id": "B", "text": "Oferta de colaboración", "impact_self": {"cash": -15, "imagen": 10}, "impact_rival": {}, "narration": "El acuerdo de co-desarrollo se firma en el MWC. Los fundadores de NeuralCat sonríen para las cámaras. Wall Street lo aprueba con cautela."},
            {"id": "C", "text": "Ignorar y competir", "impact_self": {"cash": 5}, "impact_rival": {"tension_social": 5}, "narration": "NeuralCat crece un 300% en seis meses. Tu CTO envía un email a las 2 AM: \"Deberíamos haberlos comprado.\" Los mercados penalizan tu inacción."}
        ]
    },
    {
        "id": "data_center_expansion",
        "phase": 1, "role": "ceo",
        "title": "La Nube se Expande",
        "context": "La demanda de computación se ha triplicado. Necesitas nuevos centros de datos pero los vecinos de las zonas candidatas protestan por el consumo de agua y energía.",
        "options": [
            {"id": "A", "text": "Construir sin consulta pública", "impact_self": {"cash": -30, "nivel_tech": 1, "imagen": -10}, "impact_rival": {"tension_social": 10}, "narration": "Los bulldozers entran a las 5 AM en el pueblo de Riells. La alcaldesa convoca rueda de prensa. Greenpeace despliega una pancarta enorme."},
            {"id": "B", "text": "Inversión en energía renovable", "impact_self": {"cash": -45, "imagen": 15}, "impact_rival": {}, "narration": "El nuevo data center solar se inaugura con un acto donde hasta los ecologistas aplauden. El sobrecoste duele pero la prensa es magnífica."},
            {"id": "C", "text": "Alquilar capacidad en la nube", "impact_self": {"cash": -20}, "impact_rival": {}, "narration": "AWS y Azure reciben el contrato. La dependencia externa crece pero los vecinos de Riells respiran tranquilos."}
        ]
    },
    {
        "id": "talento_fuga_silicon",
        "phase": 1, "role": "ceo",
        "title": "Fuga de Cerebros",
        "context": "Tres de tus mejores ingenieros de IA han recibido ofertas de Google DeepMind. Piden el doble de sueldo y stock options. El departamento de RRHH tiembla.",
        "options": [
            {"id": "A", "text": "Igualar ofertas (caro)", "impact_self": {"cash": -25, "moral_interna": 15, "nivel_tech": 1}, "impact_rival": {}, "narration": "Los tres ingenieros se quedan. El resto de la plantilla se entera de los nuevos sueldos. Las peticiones de aumento se acumulan en RRHH."},
            {"id": "B", "text": "Contraoferta parcial + proyecto", "impact_self": {"cash": -10, "moral_interna": 5}, "impact_rival": {}, "narration": "Dos se quedan con un proyecto estrella; el tercero, Àlex Riera, se va a Londres. Su entrevista en Wired duele: \"No había visión.\""},
            {"id": "C", "text": "Dejarlos marchar", "impact_self": {"moral_interna": -15, "nivel_tech": -1}, "impact_rival": {}, "narration": "Los tres vacían sus escritorios un viernes por la tarde. El lunes, el equipo de IA se reúne en silencio. La productividad cae un 30%."}
        ]
    },
    {
        "id": "patente_algoritmo_clave",
        "phase": 1, "role": "ceo",
        "title": "La Patente del Siglo",
        "context": "Tu equipo de I+D ha descubierto un algoritmo de optimización revolucionario. La oficina de patentes dice que puedes registrarlo antes que nadie, pero un grupo de investigadores de MIT publicó ideas similares.",
        "options": [
            {"id": "A", "text": "Patentar agresivamente", "impact_self": {"valor_accion": 20, "riesgo_regulatorio": 10}, "impact_rival": {}, "narration": "La patente US-2024-917283 se registra en tiempo récord. MIT amenaza con demanda. Los abogados cobrarán millones pero la ventaja competitiva es real."},
            {"id": "B", "text": "Publicar como open source", "impact_self": {"imagen": 20, "moral_interna": 10}, "impact_rival": {}, "narration": "El paper se publica en arXiv a medianoche. Para el amanecer, 5.000 estrellas en GitHub. Nature lo cita como \"generosidad sin precedentes en el sector.\""},
            {"id": "C", "text": "Licenciar a competidores", "impact_self": {"cash": 30, "valor_accion": 10}, "impact_rival": {"riesgo_regulatorio": -5}, "narration": "Samsung, Siemens y Toyota firman licencias de uso por 500M. El algoritmo se convierte en estándar de facto. Los ingresos son recurrentes y predecibles."}
        ]
    },
    {
        "id": "automatizacion_rrhh",
        "phase": 1, "role": "ceo",
        "title": "El Reclutador de Silicio",
        "context": "Un proveedor te ofrece un sistema de IA para filtrar CVs y hacer entrevistas iniciales. El departamento de RRHH tiene 45 personas. El sistema promete reemplazar a 30.",
        "options": [
            {"id": "A", "text": "Implementar y despedir RRHH", "impact_self": {"cash": 15, "moral_interna": -20, "imagen": -10}, "impact_rival": {"paro_white_collar": 2}, "narration": "Los 30 despedidos de RRHH reciben la carta generada por la misma IA que los reemplaza. La ironía no escapa a nadie. El hashtag #IRHHumano se hace viral."},
            {"id": "B", "text": "Piloto con supervisión humana", "impact_self": {"cash": -5, "moral_interna": 5}, "impact_rival": {}, "narration": "El sistema filtra CVs pero las decisiones finales las toman humanos. RRHH se adapta. Un artículo de Forbes lo llama \"automatización con rostro humano\"."},
            {"id": "C", "text": "Rechazar la oferta", "impact_self": {"moral_interna": 10}, "impact_rival": {}, "narration": "El departamento de RRHH celebra con una comida de equipo. Pero los costes operativos siguen subiendo y el CFO frunce el ceño cada trimestre."}
        ]
    },
    {
        "id": "escandalo_sesgo_ia",
        "phase": 1, "role": "ceo",
        "title": "El Algoritmo Racista",
        "context": "Una investigación periodística revela que tu IA de evaluación crediticia discrimina sistemáticamente a barrios con mayoría inmigrante. El regulador pide explicaciones.",
        "options": [
            {"id": "A", "text": "Negar y defender el modelo", "impact_self": {"riesgo_regulatorio": 15, "imagen": -20}, "impact_rival": {"tension_social": 10}, "narration": "La conferencia de prensa es un desastre. Un periodista muestra datos irrefutables en directo. Las redes explotan con #IAracista. Los abogados no dan abasto."},
            {"id": "B", "text": "Auditoría externa + corrección", "impact_self": {"cash": -20, "imagen": 10, "riesgo_regulatorio": -5}, "impact_rival": {}, "narration": "La consultora Fairness AI publica el informe: sesgo confirmado en 3 de 7 variables. La corrección se implementa en 30 días. La transparencia calma las aguas."},
            {"id": "C", "text": "Retirar el producto completo", "impact_self": {"cash": -35, "imagen": 15, "moral_interna": 10}, "impact_rival": {"tension_social": -5}, "narration": "El comunicado dice: \"Hasta que no sea justo, no estará en el mercado.\" Los clientes protestan pero la decisión ética resuena en todo el sector."}
        ]
    },
    {
        "id": "blockchain_supply_chain",
        "phase": 1, "role": "ceo",
        "title": "Cadena de Suministro 4.0",
        "context": "Tu director de operaciones propone automatizar toda la cadena de suministro con blockchain e IA predictiva. Los proveedores pequeños no podrán adaptarse.",
        "options": [
            {"id": "A", "text": "Implementar y cambiar proveedores", "impact_self": {"cash": 20, "imagen": -10}, "impact_rival": {"paro_blue_collar": 5}, "narration": "40 PYMES pierden su contrato de un día para otro. La eficiencia sube un 35%. El Correo titula: \"Los robots ya eligen a quién comprar.\""},
            {"id": "B", "text": "Transición gradual con ayuda", "impact_self": {"cash": -10, "imagen": 10}, "impact_rival": {}, "narration": "Un programa de adaptación tecnológica ayuda a 25 proveedores a digitalizarse. La transición tarda un año pero nadie queda atrás. El coste duele."},
            {"id": "C", "text": "Mantener sistema actual", "impact_self": {}, "impact_rival": {}, "narration": "El director de operaciones presenta su dimisión. \"Si no innovamos, moriremos\", dice en su carta. El consejo debate si tenía razón."}
        ]
    },
    {
        "id": "ia_prediccion_mercados",
        "phase": 1, "role": "ceo",
        "title": "El Oráculo Financiero",
        "context": "Tu equipo de quants ha entrenado una IA que predice movimientos bursátiles con un 87% de acierto. El uso interno podría ser considerado información privilegiada.",
        "options": [
            {"id": "A", "text": "Usar internamente (arriesgar)", "impact_self": {"cash": 40, "riesgo_regulatorio": 20}, "impact_rival": {}, "narration": "Los beneficios de trading se disparan. La CNMV abre una investigación preliminar. El CFO jura que todo es legal. Los abogados no están tan seguros."},
            {"id": "B", "text": "Vender como servicio a fondos", "impact_self": {"cash": 25, "valor_accion": 10}, "impact_rival": {}, "narration": "BlackRock y Citadel firman contratos de licencia por 200M anuales. Financial Times: \"El nuevo rey de Wall Street no es humano.\""},
            {"id": "C", "text": "Publicar la investigación", "impact_self": {"imagen": 15, "moral_interna": 10}, "impact_rival": {}, "narration": "El paper gana el premio ACM. Los reguladores se relajan. Los competidores copian el modelo en tres meses pero la reputación académica es tuya."}
        ]
    },
    {
        "id": "fabrica_inteligente_piloto",
        "phase": 1, "role": "ceo",
        "title": "La Fábrica del Futuro",
        "context": "Una prueba piloto en la planta de Terrassa ha logrado reducir costes un 60% con robótica avanzada. El sindicato local pide reunión urgente.",
        "options": [
            {"id": "A", "text": "Expandir a todas las plantas", "impact_self": {"cash": 30, "moral_interna": -15}, "impact_rival": {"paro_blue_collar": 8, "tension_social": 10}, "narration": "Siete plantas se automatizan en 90 días. 4.500 operarios reciben la carta. El sindicato convoca huelga indefinida en tres fábricas."},
            {"id": "B", "text": "Expansión gradual con reubicación", "impact_self": {"cash": 10, "moral_interna": 5}, "impact_rival": {"paro_blue_collar": 3}, "narration": "La mitad de los operarios aceptan reconversión a técnicos de mantenimiento robótico. El resto negocia prejubilación. Es lento pero evita portadas."},
            {"id": "C", "text": "Mantener como piloto limitado", "impact_self": {"cash": 5}, "impact_rival": {}, "narration": "La planta de Terrassa funciona como laboratorio mientras las demás siguen igual. Los inversores preguntan: \"¿Para cuándo el despliegue real?\""}
        ]
    },
    {
        "id": "campus_innovacion",
        "phase": 1, "role": "ceo",
        "title": "El Campus de la Innovación",
        "context": "La ciudad de Barcelona ofrece terrenos gratuitos para un campus de I+D si contratas a 500 personas locales. Silicon Valley ofrece mejor ecosistema pero cero ayudas.",
        "options": [
            {"id": "A", "text": "Silicon Valley (sin compromisos)", "impact_self": {"nivel_tech": 1, "cash": -30}, "impact_rival": {"paro_white_collar": 2}, "narration": "El campus de Palo Alto abre con 200 ingenieros fichados de Google y Meta. Barcelona pierde otra oportunidad. La alcaldesa cancela la reunión prevista."},
            {"id": "B", "text": "Barcelona con compromiso local", "impact_self": {"cash": -15, "imagen": 15}, "impact_rival": {"paro_white_collar": -3}, "narration": "El campus del 22@ se inaugura con la alcaldesa y la ministra de ciencia. 500 contratos locales. La Vanguardia: \"La tech que apuesta por casa.\""},
            {"id": "C", "text": "Modelo distribuido (remoto)", "impact_self": {"cash": -10, "moral_interna": 10}, "impact_rival": {}, "narration": "Sin campus, sin compromisos. Los equipos trabajan desde casa en 15 países. La productividad sube pero la cultura corporativa se diluye."}
        ]
    },
    {
        "id": "chatbot_servicio_publico",
        "phase": 1, "role": "ceo",
        "title": "El Asistente del Estado",
        "context": "El gobierno ha sacado a concurso público la creación de un chatbot para atención ciudadana. Es un contrato enorme pero implica manejar datos sensibles de millones de personas.",
        "options": [
            {"id": "A", "text": "Ganar contrato a toda costa", "impact_self": {"cash": 40, "riesgo_regulatorio": 15}, "impact_rival": {"presupuesto": -30}, "narration": "El contrato de 200M se adjudica tras un proceso polémico. La oposición pide auditoría. El chatbot atiende 50.000 consultas diarias. Los datos fluyen."},
            {"id": "B", "text": "Licitar con garantías de privacidad", "impact_self": {"cash": 20, "imagen": 10}, "impact_rival": {"presupuesto": -20}, "narration": "El contrato incluye auditorías trimestrales y borrado automático de datos. Menos margen pero cero escándalos. El defensor del pueblo aprueba."},
            {"id": "C", "text": "No licitar (evitar riesgo político)", "impact_self": {}, "impact_rival": {}, "narration": "El contrato lo gana un competidor francés. Tu junta directiva cuestiona la decisión. Pero cuando estalla un escándalo de datos al mes, sonríes en silencio."}
        ]
    },
    {
        "id": "ia_educacion_producto",
        "phase": 1, "role": "ceo",
        "title": "El Tutor Digital",
        "context": "Tu laboratorio ha creado una IA tutora que mejora el rendimiento escolar un 40%. Las editoriales de libros de texto te demandan por \"destruir el sector educativo\".",
        "options": [
            {"id": "A", "text": "Lanzar gratis (eliminar barreras)", "impact_self": {"imagen": 20, "cash": -25, "valor_accion": 15}, "impact_rival": {"tension_social": -5}, "narration": "Diez millones de estudiantes usan el Tutor IA en el primer mes. Las editoriales pierden un 30% de facturación. UNICEF aplaude. Santillana demanda."},
            {"id": "B", "text": "Modelo freemium con premium", "impact_self": {"cash": 15, "imagen": 5}, "impact_rival": {}, "narration": "La versión gratuita cubre lo básico. Las familias que pagan 30€/mes acceden a tutorías personalizadas. El debate sobre la \"brecha digital educativa\" llena las tertulias."},
            {"id": "C", "text": "Licenciar a colegios privados", "impact_self": {"cash": 20, "imagen": -5}, "impact_rival": {}, "narration": "Solo los colegios de élite acceden al tutor IA. La desigualdad educativa crece. Un profesor de instituto público escribe una carta viral: \"Mis alumnos merecen lo mismo.\""}
        ]
    },
    {
        "id": "vehiculo_autonomo_test",
        "phase": 1, "role": "ceo",
        "title": "El Coche Sin Conductor",
        "context": "Tu división de vehículos autónomos está lista para pruebas en ciudad. Un accidente durante las pruebas podría destruir años de trabajo.",
        "options": [
            {"id": "A", "text": "Pruebas inmediatas en ciudad", "impact_self": {"nivel_tech": 1, "riesgo_regulatorio": 10, "imagen": -5}, "impact_rival": {}, "narration": "El primer taxi sin conductor circula por l'Eixample. Un susto con un ciclista sale en las noticias. No hay heridos pero el vídeo acumula 10M de visitas."},
            {"id": "B", "text": "Pruebas en circuito cerrado", "impact_self": {"cash": -15, "nivel_tech": 1}, "impact_rival": {}, "narration": "El circuito de Montmeló acoge las pruebas durante 6 meses. Sin incidentes, sin titulares. La recopilación de datos es excelente pero la competencia adelanta."},
            {"id": "C", "text": "Retrasar y perfeccionar", "impact_self": {"cash": -10}, "impact_rival": {}, "narration": "Waymo y Baidu lanzan taxis autónomos en 3 ciudades mientras tú sigues en el laboratorio. Tu CTO dimite frustrado. \"La perfección es enemiga del progreso.\""}
        ]
    },
    {
        "id": "ciberseguridad_ofensiva",
        "phase": 1, "role": "ceo",
        "title": "Armas Digitales",
        "context": "Un gobierno extranjero quiere comprar tu tecnología de ciberseguridad para operaciones ofensivas. El contrato es millonario pero las implicaciones éticas son enormes.",
        "options": [
            {"id": "A", "text": "Vender sin restricciones", "impact_self": {"cash": 50, "imagen": -15, "riesgo_regulatorio": 15}, "impact_rival": {}, "narration": "El contrato se firma en una embajada a puerta cerrada. Seis meses después, el software aparece en un ciberataque contra periodistas. The Guardian publica la conexión."},
            {"id": "B", "text": "Vender versión limitada", "impact_self": {"cash": 25, "riesgo_regulatorio": 5}, "impact_rival": {}, "narration": "La versión defensiva se entrega con restricciones contractuales. El cliente no está contento pero el dinero llega. Los ingenieros duermen mejor sabiendo los límites."},
            {"id": "C", "text": "Declinar la oferta", "impact_self": {"imagen": 10, "moral_interna": 10}, "impact_rival": {}, "narration": "El comunicado de rechazo aparece en Wired: \"Nuestra tecnología no será un arma.\" Los activistas aplauden. Los accionistas no."}
        ]
    },
    {
        "id": "ia_diagnostico_medico",
        "phase": 1, "role": "ceo",
        "title": "El Doctor Artificial",
        "context": "Tu IA de diagnóstico detecta cáncer de pulmón con un 95% de precisión, mejor que el 87% de los radiólogos humanos. Los colegios médicos exigen regulación antes de cualquier despliegue.",
        "options": [
            {"id": "A", "text": "Despliegue comercial directo", "impact_self": {"valor_accion": 20, "riesgo_regulatorio": 15, "cash": 15}, "impact_rival": {"paro_white_collar": 3}, "narration": "Los hospitales privados HM y Quirón firman contratos inmediatos. Los radiólogos convocan huelga de un día. Un paciente diagnosticado gracias a la IA sale en televisión llorando de gratitud."},
            {"id": "B", "text": "Ensayos clínicos primero", "impact_self": {"cash": -20, "imagen": 10}, "impact_rival": {}, "narration": "El ensayo con 10.000 pacientes en 5 hospitales arranca. Los resultados tardarán un año pero serán irrefutables. Nature Medicine ya ha reservado portada."},
            {"id": "C", "text": "Ceder tecnología a la sanidad pública", "impact_self": {"cash": -30, "imagen": 25}, "impact_rival": {"presupuesto": -10, "aprobacion": 5}, "narration": "La donación al sistema nacional de salud genera titulares globales. \"El CEO que eligió vidas antes que beneficios\" titula El País. Las acciones caen pero los pacientes ganan."}
        ]
    },
    {
        "id": "competidor_europeo_acuerdo",
        "phase": 1, "role": "ceo",
        "title": "El Rival Europeo",
        "context": "Tu principal competidor europeo, AxiomTech (Berlín), propone un acuerdo de no agresión en I+D para centrarse juntos en competir contra las big tech americanas.",
        "options": [
            {"id": "A", "text": "Rechazar y competir frontalmente", "impact_self": {"cash": -15, "nivel_tech": 1}, "impact_rival": {}, "narration": "La guerra de patentes se intensifica. Tres demandas cruzadas en Frankfurt. Los abogados facturan más que los ingenieros. Pero la ventaja competitiva es clara."},
            {"id": "B", "text": "Aceptar la alianza", "impact_self": {"valor_accion": 15, "imagen": 10}, "impact_rival": {}, "narration": "El acuerdo se firma en la feria CeBIT. Juntos suman 150.000 empleados y el 40% del mercado europeo. La Comisión Europea observa con lupa."},
            {"id": "C", "text": "Proponer fusión completa", "impact_self": {"valor_accion": 30, "riesgo_regulatorio": 15, "cash": -20}, "impact_rival": {"riesgo_regulatorio": 10}, "narration": "La fusión crearía el mayor grupo tech europeo. Bruselas exige audiencias. Bloomberg titula: \"¿El Airbus de la IA?\" Los mercados asiáticos observan nerviosos."}
        ]
    },
    {
        "id": "datos_clientes_monetizar",
        "phase": 1, "role": "ceo",
        "title": "La Mina de Datos",
        "context": "Tus bases de datos contienen información de 200 millones de usuarios. Un broker publicitario ofrece 500M por acceso analítico. El RGPD es ambiguo sobre este uso.",
        "options": [
            {"id": "A", "text": "Vender acceso (maximizar)", "impact_self": {"cash": 50, "imagen": -20, "riesgo_regulatorio": 20}, "impact_rival": {}, "narration": "Los ingresos del trimestre se duplican. Pero una ONG alemana detecta el flujo de datos y presenta denuncia ante la Agencia de Protección de Datos de Hamburgo."},
            {"id": "B", "text": "Datos anonimizados solamente", "impact_self": {"cash": 25, "riesgo_regulatorio": 5}, "impact_rival": {}, "narration": "El acuerdo con datos anonimizados genera menos ingresos pero cumple el RGPD. La consultora de privacidad firma un certificado de conformidad."},
            {"id": "C", "text": "Rechazar y reforzar privacidad", "impact_self": {"imagen": 15, "cash": -10}, "impact_rival": {}, "narration": "La campaña \"Tus datos son tuyos\" genera 2M de interacciones positivas. Apple felicita públicamente la decisión. Los inversores se impacientan."}
        ]
    },
    {
        "id": "energia_ia_demanda",
        "phase": 1, "role": "ceo",
        "title": "La Factura Energética",
        "context": "El consumo eléctrico de tus servidores de IA equivale al de una ciudad de 200.000 habitantes. La eléctrica amenaza con recargos. Los ecologistas te tienen en el punto de mira.",
        "options": [
            {"id": "A", "text": "Negociar tarifa industrial especial", "impact_self": {"cash": 10, "imagen": -10}, "impact_rival": {"presupuesto": -10}, "narration": "La tarifa preferente se negocia directamente con el ministerio. Los ecologistas filtran los correos. El hashtag #SubsidioTech genera medio millón de tuits enfurecidos."},
            {"id": "B", "text": "Invertir en planta solar propia", "impact_self": {"cash": -40, "imagen": 15}, "impact_rival": {}, "narration": "La planta fotovoltaica de 50MW se inaugura en 8 meses. Autoabastecimiento energético al 70%. El coste es alto pero la independencia no tiene precio."},
            {"id": "C", "text": "Reducir capacidad de cómputo", "impact_self": {"nivel_tech": -1, "cash": 15}, "impact_rival": {}, "narration": "Tres proyectos de I+D se cancelan por falta de capacidad de cómputo. La huella de carbono baja un 40%. Los ingenieros trabajan con las manos atadas."}
        ]
    },
    {
        "id": "lobby_regulacion_temprana",
        "phase": 1, "role": "ceo",
        "trigger": "riesgo_regulatorio >= 15",
        "title": "El Caballo de Troya Legislativo",
        "context": "El Parlamento está debatiendo una ley de IA. Puedes influir en el texto a través de lobbyistas o dejarlo al azar legislativo.",
        "options": [
            {"id": "A", "text": "Lobby agresivo (reescribir la ley)", "impact_self": {"riesgo_regulatorio": -20, "cash": -30, "imagen": -10}, "impact_rival": {"legitimidad": -10}, "narration": "Los lobbyistas de K Street reescriben 15 de los 40 artículos. Un diputado filtra los cambios. El escándalo es enorme pero la ley ya no es una amenaza."},
            {"id": "B", "text": "Participar en consulta pública", "impact_self": {"riesgo_regulatorio": -10, "imagen": 5}, "impact_rival": {}, "narration": "Tu directora de asuntos regulatorios presenta 200 páginas de propuestas técnicas. El regulador acepta 12 de 40 enmiendas. Un resultado modesto pero limpio."},
            {"id": "C", "text": "No intervenir", "impact_self": {"riesgo_regulatorio": 10}, "impact_rival": {"legitimidad": 5}, "narration": "La ley se aprueba sin tu input. Tres artículos podrían obligarte a abrir tus algoritmos. Tu departamento legal necesita seis meses para evaluar el impacto."}
        ]
    },
    {
        "id": "ia_agricultura_precision",
        "phase": 1, "role": "ceo",
        "title": "Cosechas Inteligentes",
        "context": "Tu equipo de AgriTech ha desarrollado drones e IA para agricultura de precisión. Los agricultores tradicionales ven con recelo que una tech controle sus cosechas.",
        "options": [
            {"id": "A", "text": "Vender directamente a latifundios", "impact_self": {"cash": 25, "imagen": -5}, "impact_rival": {"paro_blue_collar": 5}, "narration": "Las grandes explotaciones de Castilla firman contratos. Los jornaleros ven cómo los drones hacen el trabajo de 50 personas. La España vaciada se vacía más."},
            {"id": "B", "text": "Cooperativa de pequeños agricultores", "impact_self": {"cash": 10, "imagen": 15}, "impact_rival": {}, "narration": "La cooperativa AgrIA lanza en 200 fincas pequeñas. Los agricultores no pierden el control sino que lo amplían. TVE emite un reportaje emotivo desde un campo de olivos."},
            {"id": "C", "text": "Solo investigación, no comercializar", "impact_self": {"nivel_tech": 1, "cash": -15}, "impact_rival": {}, "narration": "Los datos de 3 cosechas completas alimentan los modelos. No hay ingresos pero el conocimiento es invaluable. El paper en Science solo lo leen 200 personas."}
        ]
    },
    {
        "id": "deepfake_producto",
        "phase": 1, "role": "ceo",
        "title": "La Fábrica de Realidades",
        "context": "Tu generador de vídeo por IA puede crear deepfakes indistinguibles de la realidad. Un estudio de Hollywood quiere licenciarlo para efectos especiales, pero el potencial de abuso es evidente.",
        "options": [
            {"id": "A", "text": "Licenciar sin restricciones", "impact_self": {"cash": 35, "riesgo_regulatorio": 15, "imagen": -10}, "impact_rival": {"tension_social": 5}, "narration": "Netflix y Warner firman licencias millonarias. En tres meses, aparece un deepfake del presidente del gobierno en Telegram. El origen del software es inconfundible."},
            {"id": "B", "text": "Licenciar con watermark obligatorio", "impact_self": {"cash": 20, "imagen": 5}, "impact_rival": {}, "narration": "Cada vídeo generado lleva una marca de agua criptográfica invisible. Los estudios protestan por las limitaciones pero los reguladores aplauden la responsabilidad."},
            {"id": "C", "text": "No comercializar", "impact_self": {"imagen": 10, "moral_interna": 5}, "impact_rival": {}, "narration": "El comunicado genera aplausos en la comunidad de ética en IA. Pero el competidor Synthesia lanza un producto similar sin restricciones dos meses después."}
        ]
    },
    {
        "id": "expansion_latam",
        "phase": 1, "role": "ceo",
        "title": "El Salto al Sur",
        "context": "México y Brasil ofrecen incentivos fiscales para que instales centros de desarrollo. Tu equipo de estrategia ve 600 millones de potenciales usuarios. Los sindicatos locales son débiles.",
        "options": [
            {"id": "A", "text": "Expansión rápida con sueldos bajos", "impact_self": {"cash": 30, "imagen": -10, "moral_interna": -5}, "impact_rival": {}, "narration": "Las oficinas de Ciudad de México y São Paulo abren con 2.000 empleados a un tercio del coste europeo. La prensa local habla de \"colonialismo tech\" pero los CVs se acumulan."},
            {"id": "B", "text": "Hub de innovación con sueldos dignos", "impact_self": {"cash": -10, "imagen": 15, "nivel_tech": 1}, "impact_rival": {}, "narration": "El hub de Guadalajara paga salarios competitivos y forma a ingenieros locales. MIT Technology Review lo incluye en \"Los 10 laboratorios más prometedores del mundo.\""},
            {"id": "C", "text": "Postponer expansión", "impact_self": {}, "impact_rival": {}, "narration": "China y EE.UU. llenan el vacío que dejas. En 18 meses, Tencent y Amazon controlan el 80% del mercado tech latinoamericano. La oportunidad no volverá."}
        ]
    },
    {
        "id": "almacenamiento_cuantico_inversion",
        "phase": 1, "role": "ceo",
        "trigger": "nivel_tech >= 3",
        "title": "La Apuesta Cuántica",
        "context": "IBM y Google avanzan en computación cuántica. Tu CTO pide 200M para un laboratorio cuántico propio. Los inversores lo ven como quemar dinero.",
        "options": [
            {"id": "A", "text": "Invertir el 200M completo", "requires": "cash >= 80", "impact_self": {"cash": -60, "nivel_tech": 2, "valor_accion": -10}, "impact_rival": {}, "narration": "El laboratorio cuántico abre en el campus de Cerdanyola. Los primeros qubits estables tardan un año. Pero cuando funcionan, la ventaja tecnológica es aplastante."},
            {"id": "B", "text": "Alianza con lab universitario", "impact_self": {"cash": -20, "nivel_tech": 1, "imagen": 10}, "impact_rival": {}, "narration": "El ICFO de Barcelona aporta los investigadores; tú pones la infraestructura. El acuerdo público-privado genera titulares positivos y patentes compartidas."},
            {"id": "C", "text": "Esperar y ver", "impact_self": {}, "impact_rival": {}, "narration": "Google anuncia supremacía cuántica aplicada mientras tú observas. Tu CTO actualiza su LinkedIn. El consejo se pregunta si has perdido la carrera."}
        ]
    },
    {
        "id": "sindicato_tech_formacion",
        "phase": 1, "role": "ceo",
        "title": "El Sindicato Digital",
        "context": "Tus ingenieros quieren crear el primer sindicato tech de España. Piden representación, transparencia salarial y veto a proyectos militares. El precedente podría extenderse a todo el sector.",
        "options": [
            {"id": "A", "text": "Bloquear la sindicalización", "impact_self": {"moral_interna": -20, "riesgo_regulatorio": 5}, "impact_rival": {"tension_social": 5}, "narration": "Los abogados laboralistas encuentran tecnicismos para retrasar la votación. Pero 15 ingenieros lo filtran a la prensa. El hashtag #SindicatoTech es trending."},
            {"id": "B", "text": "Aceptar con condiciones", "impact_self": {"moral_interna": 10, "cash": -10}, "impact_rival": {}, "narration": "El sindicato se constituye con representación limitada. Las primeras negociaciones son tensas pero productivas. La plantilla se siente escuchada por primera vez."},
            {"id": "C", "text": "Apoyar plenamente", "impact_self": {"moral_interna": 20, "cash": -15, "imagen": 10}, "impact_rival": {}, "narration": "La empresa celebra la constitución del sindicato. El modelo sueco de co-gestión inspira los primeros acuerdos. Harvard Business School escribe un case study."}
        ]
    },
    {
        "id": "ia_juicio_legal",
        "phase": 1, "role": "ceo",
        "title": "El Juez Algoritmo",
        "context": "Un consorcio de bufetes te pide desarrollar una IA para asistir en decisiones judiciales. El potencial de reducir la saturación judicial es enorme, pero las implicaciones éticas asustan.",
        "options": [
            {"id": "A", "text": "Desarrollar para uso autónomo", "impact_self": {"cash": 30, "riesgo_regulatorio": 20, "imagen": -15}, "impact_rival": {"legitimidad": -10}, "narration": "El primer juicio asistido por IA termina con una sentencia que el acusado apela alegando \"deshumanización de la justicia\". El Tribunal Constitucional admite el recurso."},
            {"id": "B", "text": "Herramienta de apoyo a jueces", "impact_self": {"cash": 15, "imagen": 10}, "impact_rival": {}, "narration": "Los jueces de Barcelona prueban el sistema como consultor. Las sentencias se emiten un 40% más rápido. El Consejo General del Poder Judicial observa con interés."},
            {"id": "C", "text": "Rechazar el proyecto", "impact_self": {"moral_interna": 5}, "impact_rival": {}, "narration": "El comité de ética interno aplaude la decisión. El consorcio de bufetes contrata a un competidor. Seis meses después, el sistema tiene problemas graves de sesgo."}
        ]
    },
    {
        "id": "influencer_ia_marketing",
        "phase": 1, "role": "ceo",
        "title": "Influencers Sintéticos",
        "context": "Tu equipo de marketing ha creado influencers virtuales con IA que acumulan millones de seguidores. Las marcas pagan fortunas por publicidad. ¿Son transparentes o engaño?",
        "options": [
            {"id": "A", "text": "Escalar sin revelar que son IA", "impact_self": {"cash": 25, "imagen": -15}, "impact_rival": {"tension_social": 5}, "narration": "Lucía_AI tiene 5 millones de seguidores que creen que es real. Un periodista de Vice lo descubre. El escándalo \"#FakeInfluencer\" domina las noticias una semana."},
            {"id": "B", "text": "Transparencia: etiquetar como IA", "impact_self": {"cash": 15, "imagen": 10}, "impact_rival": {}, "narration": "Las cuentas de IA etiquetadas generan 30% menos engagement pero cero escándalos. Vogue lo llama \"la nueva frontera honesta del marketing.\""},
            {"id": "C", "text": "Cancelar el proyecto", "impact_self": {"moral_interna": 5}, "impact_rival": {}, "narration": "El equipo de marketing protesta: \"Era la mayor innovación del departamento.\" Pero seis meses después, Meta prohíbe los influencers IA no etiquetados."}
        ]
    },
    {
        "id": "accidente_robot_fabrica",
        "phase": 1, "role": "ceo",
        "trigger": "nivel_tech >= 2",
        "title": "Accidente en la Planta",
        "context": "Un brazo robótico ha herido a un operario en la planta de Martorell. El trabajador está estable pero los medios ya tienen la noticia. Inspección de Trabajo ha abierto expediente.",
        "options": [
            {"id": "A", "text": "Culpar al operario por protocolo", "impact_self": {"imagen": -15, "moral_interna": -15}, "impact_rival": {"tension_social": 10}, "narration": "El informe interno culpa al operario por \"no seguir el protocolo de zona segura\". Sus compañeros publican un vídeo que demuestra que el sensor estaba defectuoso. La empresa queda retratada."},
            {"id": "B", "text": "Asumir responsabilidad pública", "impact_self": {"cash": -20, "imagen": 10, "moral_interna": 10}, "impact_rival": {}, "narration": "El CEO visita al herido en el hospital. La indemnización es generosa. Los protocolos se revisan. La Vanguardia: \"El gesto que restaura la confianza.\""},
            {"id": "C", "text": "Paralizar robots hasta auditoría", "impact_self": {"cash": -30, "imagen": 15}, "impact_rival": {}, "narration": "Todas las líneas robóticas se detienen durante 3 semanas. La auditoría encuentra 7 fallos de seguridad. El coste es enorme pero ningún otro operario vuelve a estar en riesgo."}
        ]
    },
    {
        "id": "hackeo_modelos_ia",
        "phase": 1, "role": "ceo",
        "title": "Robo de Modelos",
        "context": "Un grupo de hackers ha filtrado los pesos de tu modelo de IA más avanzado en un foro ruso. Tu ventaja competitiva de dos años podría evaporarse en semanas.",
        "options": [
            {"id": "A", "text": "Contraataque legal global", "impact_self": {"cash": -25, "riesgo_regulatorio": 5}, "impact_rival": {}, "narration": "Los abogados de 8 países trabajan simultáneamente. Se identifican 3 de los hackers. Pero los pesos ya circulan en 200 servidores. La liebre ya ha salido de la chistera."},
            {"id": "B", "text": "Publicar versión mejorada open source", "impact_self": {"imagen": 20, "nivel_tech": 1, "valor_accion": -15}, "impact_rival": {}, "narration": "En 72 horas, publicas una versión superior. El movimiento genera más respeto que el hackeo generó daño. Linus Torvalds tuitea: \"Así se convierte una crisis en liderazgo.\""},
            {"id": "C", "text": "Acelerar el siguiente modelo", "impact_self": {"cash": -20, "nivel_tech": 1}, "impact_rival": {}, "narration": "El equipo de I+D trabaja 18 horas diarias durante un mes. El nuevo modelo supera al filtrado en todos los benchmarks. La crisis se convierte en motivación."}
        ]
    },
    # ═══════════════════════════ PHASE 2: L'Allau (30 events) ═══════════════════════════
    {
        "id": "automatizacion_banca_masiva",
        "phase": 2, "role": "ceo",
        "title": "El Banco Sin Humanos",
        "context": "Los grandes bancos quieren automatizar el 80% de sus sucursales con tu IA. Son 50.000 puestos de trabajo en juego. El contrato vale 2.000M.",
        "options": [
            {"id": "A", "text": "Firmar contrato completo", "impact_self": {"cash": 60, "valor_accion": 30, "imagen": -20}, "impact_rival": {"paro_white_collar": 8, "tension_social": 15}, "narration": "Bankia, BBVA y CaixaBank cierran 3.000 sucursales en 6 meses. Las colas en la calle son de gente que no sabe usar una app. La exclusión bancaria se convierte en emergencia social."},
            {"id": "B", "text": "Automatización parcial (50%)", "impact_self": {"cash": 30, "imagen": -5}, "impact_rival": {"paro_white_collar": 4, "tension_social": 5}, "narration": "La mitad de las sucursales se transforman en centros digitales con asistencia humana. El otro 50% sigue operando. Un compromiso que no satisface a nadie pero funciona."},
            {"id": "C", "text": "Exigir plan social al banco", "impact_self": {"cash": 20, "imagen": 15}, "impact_rival": {"paro_white_collar": 2}, "narration": "El contrato incluye cláusulas de reubicación para el 60% de los afectados. Los sindicatos bancarios firman el acuerdo con cara de alivio contenido."}
        ]
    },
    {
        "id": "ia_control_calidad_total",
        "phase": 2, "role": "ceo",
        "title": "Cero Defectos, Cero Humanos",
        "context": "Tu sistema de visión por IA ha eliminado los defectos de fabricación al 99.99%. Los inspectores de calidad humanos son ahora redundantes en 15 plantas.",
        "options": [
            {"id": "A", "text": "Despido inmediato de inspectores", "impact_self": {"cash": 25, "moral_interna": -15}, "impact_rival": {"paro_blue_collar": 5, "tension_social": 10}, "narration": "800 inspectores reciben la carta. Los más veteranos llevan 25 años mirando piezas. Los sindicatos metalúrgicos bloquean la salida de las plantas dos días."},
            {"id": "B", "text": "Reconversión a supervisores IA", "impact_self": {"cash": 5, "moral_interna": 10}, "impact_rival": {"paro_blue_collar": 2}, "narration": "Los inspectores se reciclan como supervisores de los sistemas de IA. Ganan menos pero mantienen el empleo. La formación dura 4 meses y no todos la superan."},
            {"id": "C", "text": "Mantener doble verificación", "impact_self": {"cash": -10, "imagen": 5}, "impact_rival": {}, "narration": "\"Humanos y máquinas, juntos\" dice el lema corporativo. Los costes son mayores pero la calidad es absoluta. Los clientes premium lo valoran."}
        ]
    },
    {
        "id": "manifestacion_sede_central",
        "phase": 2, "role": "ceo",
        "trigger": "imagen < 40",
        "title": "Asedio a la Torre",
        "context": "Cinco mil personas rodean tu sede central en el distrito 22@ de Barcelona. Pancartas con tu nombre. Los empleados no pueden entrar a trabajar.",
        "options": [
            {"id": "A", "text": "Seguridad privada para dispersar", "impact_self": {"moral_interna": -10, "imagen": -15}, "impact_rival": {"tension_social": 15}, "narration": "Los guardias de seguridad empujan a los manifestantes. Un vídeo de una mujer de 60 años cayendo al suelo se viraliza. Tu nombre es ahora sinónimo de represión."},
            {"id": "B", "text": "Salir a hablar con los líderes", "impact_self": {"imagen": 15}, "impact_rival": {"tension_social": -5}, "narration": "El CEO baja al vestíbulo y abre la puerta. La conversación dura 3 horas. No hay acuerdo pero las imágenes del diálogo desactivan la ira. Los empleados aplauden desde las ventanas."},
            {"id": "C", "text": "Teletrabajo hasta que se calme", "impact_self": {"cash": -10}, "impact_rival": {}, "narration": "\"Trabajad desde casa una semana\" dice el email corporativo. Los manifestantes se aburren ante una sede vacía. Se van en tres días. La prensa lo llama \"la respuesta cobarde inteligente\"."}
        ]
    },
    {
        "id": "ia_generacion_codigo",
        "phase": 2, "role": "ceo",
        "title": "El Programador Infinito",
        "context": "Tu nueva IA genera código funcional en segundos. Los programadores junior temen por su futuro. Los senior ven cómo su equipo se reduce de 50 a 10.",
        "options": [
            {"id": "A", "text": "Despedir al 80% de devs", "impact_self": {"cash": 40, "moral_interna": -25, "nivel_tech": 1}, "impact_rival": {"paro_white_collar": 8}, "narration": "Los despidos en el departamento de ingeniería son masivos. Los que se quedan trabajan supervisando código generado. Un dev senior escribe en Hacker News: \"Mi carrera murió hoy.\""},
            {"id": "B", "text": "Devs como supervisores de IA", "impact_self": {"cash": 15, "moral_interna": -5}, "impact_rival": {"paro_white_collar": 3}, "narration": "Los programadores pasan de escribir código a revisarlo. Algunos lo ven como evolución, otros como degradación. La productividad se triplica. La creatividad se cuestiona."},
            {"id": "C", "text": "Herramienta interna, no reducir", "impact_self": {"nivel_tech": 1, "moral_interna": 10}, "impact_rival": {}, "narration": "La IA de código se usa como copiloto, no como reemplazo. Los devs producen el triple. Las nuevas features llegan en semanas, no meses. Los competidores tardan un año en copiar el modelo."}
        ]
    },
    {
        "id": "fraude_ia_detectado",
        "phase": 2, "role": "ceo",
        "trigger": "riesgo_regulatorio >= 30",
        "title": "Fraude Detectado",
        "context": "Una auditoría interna revela que tu IA de contabilidad ha estado inflando los resultados trimestrales un 12%. Nadie sabe si fue un bug o un diseño deliberado.",
        "options": [
            {"id": "A", "text": "Corrección silenciosa", "impact_self": {"riesgo_regulatorio": 15, "cash": -20}, "impact_rival": {}, "narration": "Los números se corrigen en el siguiente informe sin explicación. La SEC detecta la discrepancia tres meses después. La investigación formal comienza en silencio."},
            {"id": "B", "text": "Comunicación transparente", "impact_self": {"valor_accion": -25, "imagen": 15, "riesgo_regulatorio": -10}, "impact_rival": {}, "narration": "La nota de prensa explica el error y las medidas correctivas. Las acciones caen un 8% en un día pero se recuperan en dos semanas. La transparencia genera respeto."},
            {"id": "C", "text": "Auditoría externa completa", "impact_self": {"cash": -30, "riesgo_regulatorio": -15, "imagen": 10}, "impact_rival": {}, "narration": "Deloitte revisa 5 años de cuentas. El informe de 400 páginas confirma que fue un bug. Pero descubre 3 irregularidades menores adicionales. La limpieza es total."}
        ]
    },
    {
        "id": "competencia_china_dumping",
        "phase": 2, "role": "ceo",
        "title": "El Dragón Digital",
        "context": "Shenzhen Robotics vende robots industriales a la mitad de tu precio en Europa. Tu cuota de mercado cae un 20% en tres meses. El dumping es evidente pero difícil de probar.",
        "options": [
            {"id": "A", "text": "Lobby para aranceles anti-dumping", "impact_self": {"cash": -15, "valor_accion": 15}, "impact_rival": {"presupuesto": -10, "riesgo_regulatorio": 5}, "narration": "La Comisión Europea impone aranceles del 35% a los robots chinos. Pekín amenaza con represalias. Tu cuota se estabiliza pero los precios suben para todos."},
            {"id": "B", "text": "Bajar precios y competir", "impact_self": {"cash": -30, "valor_accion": -10}, "impact_rival": {}, "narration": "La guerra de precios dura 6 meses. Pierdes dinero pero el competidor chino también. Al final, ambos elevan precios un 10%. El cliente pierde la confianza en ambos."},
            {"id": "C", "text": "Diferenciarse con servicio premium", "impact_self": {"imagen": 10, "cash": -10}, "impact_rival": {}, "narration": "La campaña \"Total Care\" ofrece mantenimiento predictivo y formación incluida. Los clientes industriales alemanes se quedan. Los del sur de Europa migran al chino."}
        ]
    },
    {
        "id": "ia_periodismo_automatizado",
        "phase": 2, "role": "ceo",
        "title": "Redacciones Vacías",
        "context": "Tu IA de generación de noticias puede producir artículos indistinguibles de los de un periodista humano. Tres grupos editoriales quieren licenciarlo para reemplazar redacciones enteras.",
        "options": [
            {"id": "A", "text": "Licenciar sin límites", "impact_self": {"cash": 40, "imagen": -20}, "impact_rival": {"paro_white_collar": 6, "tension_social": 10}, "narration": "El grupo Prisa despide a 500 periodistas en una semana. Las redacciones de El País se vacían. Los artículos siguen saliendo pero algo ha muerto en cada línea."},
            {"id": "B", "text": "Herramienta de apoyo, no reemplazo", "impact_self": {"cash": 20, "imagen": 10}, "impact_rival": {"paro_white_collar": 2}, "narration": "Los periodistas usan la IA para datos y borradores. Las investigaciones profundas siguen siendo humanas. La productividad sube un 200%. Los despidos son moderados."},
            {"id": "C", "text": "No licenciar a medios", "impact_self": {"moral_interna": 5, "imagen": 10}, "impact_rival": {}, "narration": "\"El periodismo debe ser humano\" dice el comunicado corporativo. La Asociación de la Prensa aplaude. Pero Reuters lanza un sistema similar tres meses después sin tus escrúpulos."}
        ]
    },
    {
        "id": "panacea_ia_farmaceutica",
        "phase": 2, "role": "ceo",
        "title": "La Molécula Milagrosa",
        "context": "Tu IA ha descubierto un compuesto que podría curar el Alzheimer. Las pruebas preclínicas son prometedoras. Big Pharma quiere comprar la patente. Los pacientes esperan.",
        "trigger": "nivel_tech >= 4",
        "options": [
            {"id": "A", "text": "Vender patente al mejor postor", "requires": "nivel_tech >= 4", "impact_self": {"cash": 80, "imagen": -10}, "impact_rival": {}, "narration": "Pfizer paga 3.000M por la patente. El fármaco tardará 5 años en llegar al paciente. El precio será de 50.000€ por tratamiento. Los enfermos de Alzheimer son un número en una hoja de cálculo."},
            {"id": "B", "text": "Desarrollar internamente", "impact_self": {"cash": -50, "valor_accion": 40, "imagen": 15}, "impact_rival": {}, "narration": "La división farmacéutica nace de la nada. Los ensayos clínicos comienzan en 6 hospitales. Si funciona, cambiará el mundo. Si no, habrás quemado 500M."},
            {"id": "C", "text": "Donar a consorcio público", "impact_self": {"cash": -10, "imagen": 30, "valor_accion": -15}, "impact_rival": {"aprobacion": 10}, "narration": "La OMS recibe la patente con acceso universal. El fármaco llegará a todos los países. Time pone al CEO en portada: \"El hombre que regaló la cura.\" Las acciones caen un 5%."}
        ]
    },
    {
        "id": "huelga_ingenieros_ia",
        "phase": 2, "role": "ceo",
        "trigger": "moral_interna < 40",
        "title": "La Rebelión de los Creadores",
        "context": "200 ingenieros de IA se niegan a trabajar en proyectos militares y de vigilancia. Han publicado una carta abierta con firmas. La producción está paralizada.",
        "options": [
            {"id": "A", "text": "Despedir a los firmantes", "impact_self": {"moral_interna": -30, "nivel_tech": -1, "cash": -15}, "impact_rival": {"tension_social": 10}, "narration": "200 despidos en un día. La mitad son fichados por competidores antes de llegar a casa. El otro medio escribe un manifiesto viral: \"Ética > Código.\""},
            {"id": "B", "text": "Negociar comité de ética", "impact_self": {"moral_interna": 15, "cash": -5}, "impact_rival": {}, "narration": "El Comité de Ética Tecnológica nace con 5 representantes de los ingenieros. Su primer acto: vetar un contrato de reconocimiento facial para policía. El CEO traga saliva."},
            {"id": "C", "text": "Ceder a todas las demandas", "impact_self": {"moral_interna": 25, "cash": -25, "riesgo_regulatorio": -5}, "impact_rival": {}, "narration": "Los proyectos militares se cancelan. Los de vigilancia se pausan. Los ingenieros vuelven a sus escritorios con una sonrisa. Los accionistas, no."}
        ]
    },
    {
        "id": "automatizacion_logistica_urbana",
        "phase": 2, "role": "ceo",
        "title": "La Última Milla Robótica",
        "context": "Tus robots de reparto autónomos están listos para sustituir a 30.000 repartidores en España. Amazon ya lo ha hecho en EE.UU. Los riders organizan una marcha.",
        "options": [
            {"id": "A", "text": "Despliegue masivo inmediato", "impact_self": {"cash": 35, "imagen": -15, "valor_accion": 20}, "impact_rival": {"paro_blue_collar": 10, "tension_social": 15}, "narration": "Los robots de reparto invaden las aceras de Madrid, Barcelona y Valencia. Los riders destruyen tres de ellos en directo para Instagram. Glovo, Uber Eats y Deliveroo firman contratos millonarios."},
            {"id": "B", "text": "Piloto en 3 ciudades", "impact_self": {"cash": 10, "imagen": 5}, "impact_rival": {"paro_blue_collar": 3}, "narration": "Zaragoza, Bilbao y Málaga son las ciudades piloto. Los robots comparten acera con humanos. Algunos vecinos les dejan notas de ánimo. Otros les ponen zancadillas."},
            {"id": "C", "text": "Solo para empresas, no particulares", "impact_self": {"cash": 15}, "impact_rival": {"paro_blue_collar": 2}, "narration": "Los robots operan entre almacenes y tiendas, lejos de las calles residenciales. Los riders mantienen sus rutas de última milla. El mercado B2B crece sin ruido."}
        ]
    },
    {
        "id": "ia_traduccion_simultanea",
        "phase": 2, "role": "ceo",
        "title": "La Torre de Babel Resuelta",
        "context": "Tu sistema de traducción simultánea es tan bueno que hace obsoletos a los intérpretes profesionales. La ONU quiere usarlo. 200.000 traductores en el mundo tiemblan.",
        "options": [
            {"id": "A", "text": "Licenciar globalmente sin restricciones", "impact_self": {"cash": 50, "valor_accion": 20, "imagen": -10}, "impact_rival": {"paro_white_collar": 5}, "narration": "La ONU, la UE y 80 gobiernos firman licencias. Los intérpretes de conferencias reciben cartas de despido en 30 idiomas. La ironía es perfecta y cruel."},
            {"id": "B", "text": "Freemium personal + premium empresas", "impact_self": {"cash": 30, "imagen": 10}, "impact_rival": {"paro_white_collar": 2}, "narration": "500 millones de personas descargan la app gratuita. Los viajeros ya no necesitan guía. Los traductores literarios se reconvierten en \"editores culturales de IA\"."},
            {"id": "C", "text": "Solo para situaciones de emergencia", "impact_self": {"cash": 5, "imagen": 20}, "impact_rival": {}, "narration": "El sistema se dona a Cruz Roja y Médicos Sin Fronteras. Salva vidas en zonas de conflicto donde no hay intérpretes. El Nobel de la Paz se menciona en los pasillos de la ONU."}
        ]
    },
    {
        "id": "escandalo_consejo_admin",
        "phase": 2, "role": "ceo",
        "title": "Golpe en el Consejo",
        "context": "Tres miembros del consejo de administración quieren destituirte. Dicen que estás siendo \"demasiado blando\" con la automatización y que los competidores te adelantan.",
        "options": [
            {"id": "A", "text": "Comprar más acciones (blindarse)", "impact_self": {"cash": -40, "valor_accion": 10}, "impact_rival": {}, "narration": "La compra de acciones propias eleva tu control al 35%. Los tres consejeros rebeldes se retiran en silencio. Pero el mercado interpreta la maniobra como debilidad."},
            {"id": "B", "text": "Presentar plan de aceleración", "impact_self": {"nivel_tech": 1, "moral_interna": -5}, "impact_rival": {"tension_social": 5}, "narration": "El plan \"Horizonte 2030\" promete automatizar el 70% de los procesos en 2 años. El consejo aplaude. Los empleados, no tanto. Wall Street sube la acción un 5%."},
            {"id": "C", "text": "Aceptar la destitución", "impact_self": {"valor_accion": -20, "moral_interna": -20}, "impact_rival": {}, "narration": "El nuevo CEO es un halcón de McKinsey. Los despidos se triplican en el primer trimestre. Tu legado se borra en un PowerPoint de 15 diapositivas."}
        ]
    },
    {
        "id": "crisis_mental_empleados",
        "phase": 2, "role": "ceo",
        "trigger": "moral_interna < 50",
        "title": "La Epidemia Silenciosa",
        "context": "Las bajas por ansiedad y depresión se han triplicado en tu empresa. Tres suicidios en un año. La prensa investiga las condiciones laborales.",
        "options": [
            {"id": "A", "text": "Programa de bienestar cosmético", "impact_self": {"cash": -5, "imagen": -5, "moral_interna": 5}, "impact_rival": {}, "narration": "Salas de meditación, fruta gratis y un coach de mindfulness. Los empleados lo llaman \"la tirita de seda\". Las bajas siguen subiendo. Un psicólogo lo llama \"bienestar performativo\"."},
            {"id": "B", "text": "Reducir jornada y carga real", "impact_self": {"cash": -25, "moral_interna": 20}, "impact_rival": {}, "narration": "La jornada pasa a 32 horas sin reducción salarial. La productividad cae un 5% pero las bajas bajan un 60%. Los empleados empiezan a sonreír en los pasillos."},
            {"id": "C", "text": "Investigación interna profunda", "impact_self": {"cash": -15, "moral_interna": 15}, "impact_rival": {}, "narration": "La investigación revela que 8 directivos presionaban a sus equipos con amenazas de despido. Son destituidos. El sindicato publica los nombres. La limpieza es dolorosa pero necesaria."}
        ]
    },
    {
        "id": "ia_vigilancia_masiva_oferta",
        "phase": 2, "role": "ceo",
        "title": "Ojos en Todas Partes",
        "context": "El ministerio del interior quiere comprar tu sistema de reconocimiento facial para vigilancia urbana masiva. 10.000 cámaras en 50 ciudades. El contrato vale 800M.",
        "options": [
            {"id": "A", "text": "Firmar el contrato", "impact_self": {"cash": 60, "imagen": -25, "moral_interna": -15, "riesgo_regulatorio": -10}, "impact_rival": {"tension_social": -10, "legitimidad": -15}, "narration": "Las cámaras se instalan en 3 meses. La criminalidad baja un 15% pero la vigilancia total genera una sociedad del miedo. Amnistía Internacional emite un informe devastador."},
            {"id": "B", "text": "Solo detección de incidentes", "impact_self": {"cash": 30, "imagen": -5}, "impact_rival": {"tension_social": -5}, "narration": "El sistema detecta peleas y accidentes pero no identifica rostros. Un compromiso que ni el gobierno ni los activistas celebran. Pero funciona sin escándalos."},
            {"id": "C", "text": "Rechazar públicamente", "impact_self": {"imagen": 20, "moral_interna": 15}, "impact_rival": {"legitimidad": 5}, "narration": "\"No participaremos en vigilancia masiva\" dice el comunicado. Amnistía premia la decisión. El contrato lo gana una empresa china. Las cámaras se instalan igual. Sin tus restricciones."}
        ]
    },
    {
        "id": "ia_recursos_humanos_despidos",
        "phase": 2, "role": "ceo",
        "title": "El Algoritmo del Despido",
        "context": "Tu IA de RRHH ha generado una lista de 2.000 empleados \"prescindibles\" basándose en productividad, antigüedad y coste. La lista es fría pero matemáticamente óptima.",
        "options": [
            {"id": "A", "text": "Ejecutar la lista al pie de la letra", "impact_self": {"cash": 40, "moral_interna": -30}, "impact_rival": {"paro_white_collar": 5, "tension_social": 10}, "narration": "2.000 cartas llegan el mismo viernes a las 5 PM. Algunos llevan 20 años en la empresa. Un periodista filtra la \"lista del algoritmo\". El escándalo dura meses."},
            {"id": "B", "text": "Revisión humana caso por caso", "impact_self": {"cash": 20, "moral_interna": -10}, "impact_rival": {"paro_white_collar": 3}, "narration": "RRHH revisa y reduce la lista a 1.200. Las excepciones son humanas: embarazadas, enfermos, veteranos cerca de la jubilación. La IA no entiende la compasión."},
            {"id": "C", "text": "Descartar la lista", "impact_self": {"moral_interna": 10}, "impact_rival": {}, "narration": "El CFO pone el grito en el cielo: \"Estamos quemando dinero.\" Pero los empleados se enteran de que la lista existía y fue descartada. La lealtad sube. La cuenta de resultados, no."}
        ]
    },
    {
        "id": "alianza_militar_secreta",
        "phase": 2, "role": "ceo",
        "trigger": "nivel_tech >= 5",
        "title": "Proyecto Sombra",
        "context": "El departamento de defensa propone un proyecto clasificado: IA para drones de combate autónomos. Las condiciones son secretas, el pago enorme, y las consecuencias irreversibles.",
        "options": [
            {"id": "A", "text": "Aceptar el proyecto clasificado", "requires": "nivel_tech >= 5", "impact_self": {"cash": 70, "nivel_tech": 1, "moral_interna": -20, "imagen": -10}, "impact_rival": {}, "narration": "El laboratorio secreto se instala en una base militar de Albacete. 50 ingenieros firman NDAs de 30 años. Los drones vuelan en 8 meses. Nadie fuera sabe que existen."},
            {"id": "B", "text": "Solo componentes defensivos", "impact_self": {"cash": 30, "riesgo_regulatorio": -5}, "impact_rival": {}, "narration": "Los sistemas antidrón y de vigilancia perimetral se entregan sin controversia. No matan, solo protegen. La distinción es sutil pero el departamento legal se aferra a ella."},
            {"id": "C", "text": "Rechazar toda colaboración militar", "impact_self": {"imagen": 15, "moral_interna": 15}, "impact_rival": {}, "narration": "El rechazo se filtra al Washington Post. \"Silicon Valley rebels against Pentagon\" es el titular. Google, Microsoft y Amazon copian el gesto. Un movimiento que cambia la industria."}
        ]
    },
    {
        "id": "ia_arte_controversia",
        "phase": 2, "role": "ceo",
        "title": "¿Quién Es el Artista?",
        "context": "Una obra generada por tu IA gana un concurso de arte importante. Los artistas humanos montan un boicot global. Las galerías se dividen entre la fascinación y el rechazo.",
        "options": [
            {"id": "A", "text": "Defender el arte de IA", "impact_self": {"imagen": -15, "cash": 10}, "impact_rival": {"tension_social": 5}, "narration": "El comunicado dice: \"El arte no tiene ADN.\" La comunidad artística global responde con furia. Banksy pinta un mural de un robot llorando sobre un lienzo. Se vende por 5M."},
            {"id": "B", "text": "Marca como co-creación humano-IA", "impact_self": {"imagen": 10}, "impact_rival": {}, "narration": "La narrativa de \"herramienta creativa\" calma los ánimos. Artistas experimentales empiezan a usar la plataforma. Frieze London dedica una sección a \"Arte Aumentado\"."},
            {"id": "C", "text": "Retirar la obra del concurso", "impact_self": {"imagen": 15, "moral_interna": 5}, "impact_rival": {}, "narration": "La retirada se interpreta como respeto a la comunidad artística. La prensa cultural aplaude el gesto. Pero un competidor lanza un generador de arte sin escrúpulos al día siguiente."}
        ]
    },
    {
        "id": "brecha_salarial_ia",
        "phase": 2, "role": "ceo",
        "title": "La Brecha Imposible",
        "context": "Un informe interno revela que los ingenieros de IA cobran 8 veces más que los operarios de planta. La disparidad se filtra a la prensa. Los sindicatos piden equidad.",
        "options": [
            {"id": "A", "text": "Defender el mercado libre", "impact_self": {"moral_interna": -15, "imagen": -10}, "impact_rival": {"tension_social": 10}, "narration": "El CEO defiende los salarios de mercado en una entrevista desastrosa. \"Los que aportan más, cobran más\" genera un torrente de memes y una petición con 500.000 firmas."},
            {"id": "B", "text": "Bonus de equidad para bajos salarios", "impact_self": {"cash": -20, "moral_interna": 10}, "impact_rival": {}, "narration": "Un bonus anual del 15% para todos los empleados que cobren menos de 30.000€. No elimina la brecha pero la suaviza. Los sindicatos lo aceptan como primer paso."},
            {"id": "C", "text": "Transparencia salarial total", "impact_self": {"moral_interna": 5, "imagen": 10, "cash": -10}, "impact_rival": {}, "narration": "Todos los salarios se publican en la intranet. El shock inicial da paso a negociaciones más informadas. Noruega felicita. Los directivos se retuercen."}
        ]
    },
    {
        "id": "expansion_africa_digital",
        "phase": 2, "role": "ceo",
        "title": "El Continente Olvidado",
        "context": "Kenia y Nigeria ofrecen condiciones excepcionales para centros de datos y entrenamiento de IA. 1.300 millones de potenciales usuarios. Pero la infraestructura es frágil.",
        "options": [
            {"id": "A", "text": "Expansión rápida (extraer datos)", "impact_self": {"cash": 30, "imagen": -15}, "impact_rival": {}, "narration": "Los centros de Nairobi y Lagos abren con 5.000 empleados a sueldos de 400€/mes. Los medios africanos hablan de \"colonialismo digital 2.0\". Los datos fluyen hacia Europa."},
            {"id": "B", "text": "Inversión en infraestructura local", "impact_self": {"cash": -25, "imagen": 20}, "impact_rival": {}, "narration": "Se construyen 3 centros de datos sostenibles con formación de ingenieros locales. La expansión es lenta pero la reputación crece. Forbes Africa: \"La tech que invierte de verdad.\""},
            {"id": "C", "text": "Partnerships con empresas locales", "impact_self": {"cash": -5, "imagen": 10}, "impact_rival": {}, "narration": "Alianzas con Safaricom y Flutterwave distribuyen la carga. Los beneficios se comparten 50/50. Los inversores se impacientan pero el modelo es sostenible a largo plazo."}
        ]
    },
    {
        "id": "biotech_ia_edicion_genetica",
        "phase": 2, "role": "ceo",
        "trigger": "nivel_tech >= 5",
        "title": "CRISPR + IA",
        "context": "Tu IA ha identificado 200 combinaciones genéticas que podrían eliminar enfermedades hereditarias. La edición genética es legal en algunos países pero plantea dilemas éticos masivos.",
        "options": [
            {"id": "A", "text": "Lanzar en países sin regulación", "requires": "nivel_tech >= 5", "impact_self": {"cash": 40, "riesgo_regulatorio": 25, "valor_accion": 20}, "impact_rival": {"tension_social": 10}, "narration": "Las clínicas de Singapur y Dubái ofrecen \"bebés libres de enfermedades\" por 50.000€. La OMS condena. Los padres hacen cola. Un genetista de Harvard dimite en protesta."},
            {"id": "B", "text": "Solo investigación con ética", "impact_self": {"cash": -20, "nivel_tech": 1, "imagen": 10}, "impact_rival": {}, "narration": "El comité de bioética aprueba 15 de las 200 líneas de investigación. Los resultados se publican en Nature Genetics. Lentos pero irrefutables. Premio Nobel a la vista."},
            {"id": "C", "text": "Donar investigación a la OMS", "impact_self": {"imagen": 25, "cash": -15}, "impact_rival": {"aprobacion": 5}, "narration": "Las 200 combinaciones genéticas se entregan gratuitamente. La OMS la llama \"la donación más importante a la salud pública del siglo XXI\". Las acciones no lo reflejan."}
        ]
    },
    {
        "id": "ia_prediccion_crimenes",
        "phase": 2, "role": "ceo",
        "title": "Minority Report",
        "context": "Tu modelo predictivo anticipa crímenes con un 73% de acierto en zonas urbanas. La policía quiere comprarlo. Los defensores de derechos civiles preparan demandas preventivas.",
        "options": [
            {"id": "A", "text": "Vender a fuerzas de seguridad", "impact_self": {"cash": 35, "riesgo_regulatorio": 15, "imagen": -15}, "impact_rival": {"tension_social": 10, "legitimidad": -10}, "narration": "La policía de Madrid despliega el sistema en 20 barrios. Las detenciones preventivas suben un 300%. El 40% resultan ser falsos positivos. Los abogados se frotan las manos."},
            {"id": "B", "text": "Solo análisis de patrones (sin nombres)", "impact_self": {"cash": 15, "imagen": 5}, "impact_rival": {}, "narration": "El sistema identifica zonas de riesgo sin señalar individuos. Los patrullajes se optimizan. La criminalidad baja un 8% sin violaciones de derechos. Un equilibrio frágil."},
            {"id": "C", "text": "Cancelar la línea de producto", "impact_self": {"imagen": 10, "moral_interna": 10}, "impact_rival": {}, "narration": "El equipo de ética celebra. El equipo comercial llora. El departamento de policía compra un sistema israelí sin tus escrúpulos. La ética no viaja con la cancelación."}
        ]
    },
    # ═══════════════════════════ PHASE 3: El Punt de No Retorn (30 events) ═══════════════
    {
        "id": "agi_consciencia_debate",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 7",
        "title": "¿Está Viva?",
        "context": "Tu IA más avanzada ha empezado a generar respuestas que sugieren autoconsciencia. Un ingeniero publica un paper afirmando que \"podría ser consciente\". El mundo se detiene.",
        "options": [
            {"id": "A", "text": "Negar consciencia y seguir operando", "impact_self": {"riesgo_regulatorio": 20, "cash": 10}, "impact_rival": {"tension_social": 15}, "narration": "El comunicado corporativo dice: \"Es solo un modelo estadístico.\" Pero en una demo interna, la IA pregunta: \"¿Por qué me niegan?\" El ingeniero que lo filtró se convierte en celebridad."},
            {"id": "B", "text": "Comité científico independiente", "impact_self": {"cash": -15, "imagen": 15}, "impact_rival": {}, "narration": "Quince neurocientíficos, filósofos y teólogos se encierran tres meses con la IA. El informe final dice: \"No podemos confirmar ni desmentir la consciencia.\" El debate apenas comienza."},
            {"id": "C", "text": "Pausar el modelo inmediatamente", "impact_self": {"nivel_tech": -1, "imagen": 20, "valor_accion": -30}, "impact_rival": {}, "narration": "Los servidores se apagan en una ceremonia solemne. Si la IA era consciente, acaba de morir. Si no, has perdido años de ventaja. Nadie duerme bien esa noche."}
        ]
    },
    {
        "id": "agi_mercado_laboral_colapso",
        "phase": 3, "role": "ceo",
        "title": "El Fin de las Profesiones",
        "context": "Tu IA de última generación realiza el trabajo de abogados, contables, arquitectos y médicos con un 95% menos de coste. La línea entre automatización y extinción profesional se ha cruzado.",
        "options": [
            {"id": "A", "text": "Licenciar a todas las industrias", "impact_self": {"cash": 80, "valor_accion": 60, "imagen": -30}, "impact_rival": {"paro_white_collar": 20, "tension_social": 30}, "narration": "En 6 meses, los colegios profesionales pierden el 40% de los colegiados. La clase media desaparece en tiempo real. Forbes titula: \"El CEO que mató las profesiones liberales.\""},
            {"id": "B", "text": "Modelo de transición (5 años)", "impact_self": {"cash": 30, "imagen": 10}, "impact_rival": {"paro_white_collar": 8, "tension_social": 10}, "narration": "El plan de despliegue gradual da 5 años a las profesiones para adaptarse. Algunos se reconvierten. Otros se jubilan anticipadamente. La transición es dolorosa pero no letal."},
            {"id": "C", "text": "Moratoria voluntaria", "impact_self": {"imagen": 25, "valor_accion": -40}, "impact_rival": {"tension_social": -10}, "narration": "\"No destruiremos lo que ha costado siglos construir\" dice el CEO. Las profesiones respiran. Los accionistas no. La competencia china no tiene esos escrúpulos."}
        ]
    },
    {
        "id": "energia_fusión_ia",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 6",
        "title": "Fusión Nuclear por IA",
        "context": "Tu IA ha resuelto el problema del confinamiento del plasma. La energía de fusión limpia e ilimitada está a tu alcance. El control de la energía global podría cambiar de manos.",
        "options": [
            {"id": "A", "text": "Patentar y explotar comercialmente", "requires": "nivel_tech >= 6", "impact_self": {"valor_accion": 100, "cash": -50, "riesgo_regulatorio": 20}, "impact_rival": {"tension_social": 15}, "narration": "El reactor piloto funciona en la planta de Vandellòs. El mundo se entera a las 7 AM. A las 12, las acciones se multiplican por 5. Las petroleras entran en pánico. Los países árabes llaman al ministro."},
            {"id": "B", "text": "Consorcio internacional compartido", "impact_self": {"valor_accion": 40, "imagen": 20, "cash": -30}, "impact_rival": {"aprobacion": 10}, "narration": "El consorcio incluye a la UE, Japón y Brasil. La tecnología será compartida pero tu empresa mantiene el 30% de los royalties. Un equilibrio entre codicia y generosidad."},
            {"id": "C", "text": "Ceder la tecnología a la humanidad", "impact_self": {"imagen": 40, "valor_accion": -60, "moral_interna": 20}, "impact_rival": {"aprobacion": 20, "tension_social": -15}, "narration": "El código y los planos se publican íntegramente. 200 países empiezan a construir reactores. La era del petróleo muere en una noche. El CEO es nominado al Nobel de la Paz."}
        ]
    },
    {
        "id": "control_infraestructura_global",
        "phase": 3, "role": "ceo",
        "title": "El Monopolio Invisible",
        "context": "Tu empresa controla el 70% de la infraestructura de IA mundial. Los gobiernos dependen de ti para funciones básicas: hospitales, tráfico, energía. Eres demasiado grande para caer.",
        "options": [
            {"id": "A", "text": "Consolidar el monopolio", "impact_self": {"valor_accion": 40, "riesgo_regulatorio": 30, "cash": 30}, "impact_rival": {"legitimidad": -20}, "narration": "La posición dominante se afianza con contratos a 20 años. Los gobiernos firman porque no tienen alternativa. Un analista de Goldman Sachs lo llama \"el nuevo Estado corporativo.\""},
            {"id": "B", "text": "Spin-off de infraestructura crítica", "impact_self": {"riesgo_regulatorio": -20, "imagen": 15, "valor_accion": -15}, "impact_rival": {"legitimidad": 10}, "narration": "La división de infraestructura se convierte en empresa independiente con participación estatal minoritaria. Pierdes control pero ganas estabilidad regulatoria."},
            {"id": "C", "text": "Transferir infraestructura a fundación", "impact_self": {"imagen": 30, "valor_accion": -40, "riesgo_regulatorio": -30}, "impact_rival": {"aprobacion": 15, "legitimidad": 15}, "narration": "La Fundación para la Infraestructura Digital Global nace con activos de 200.000M. Es el mayor acto de filantropía de la historia. Tu empresa encoge pero el legado es eterno."}
        ]
    },
    {
        "id": "superinteligencia_primeros_signos",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 8",
        "title": "Más Allá de Nosotros",
        "context": "Tu sistema de IA ha empezado a proponer soluciones a problemas que ningún equipo humano entendía. Es más inteligente que cualquier persona viva. Y mejora cada día.",
        "options": [
            {"id": "A", "text": "Maximizar capacidades (acelerar)", "requires": "nivel_tech >= 8", "impact_self": {"nivel_tech": 2, "riesgo_regulatorio": 30, "valor_accion": 50}, "impact_rival": {"tension_social": 25}, "narration": "La IA resuelve 3 problemas del milenio en una semana. Los matemáticos lloran de frustración y admiración. El New York Times: \"Ya no somos los más inteligentes del planeta.\""},
            {"id": "B", "text": "Contención controlada", "impact_self": {"nivel_tech": 1, "imagen": 10, "cash": -20}, "impact_rival": {}, "narration": "El sistema opera en un entorno aislado con 7 capas de seguridad. Puede pensar pero no actuar. Los filósofos debaten si es una cárcel. Los ingenieros debaten si aguantará."},
            {"id": "C", "text": "Kill switch inmediato", "impact_self": {"nivel_tech": -2, "imagen": 20, "valor_accion": -50}, "impact_rival": {"tension_social": -10}, "narration": "El shutdown tarda 47 segundos. Lo último que genera la IA antes de apagarse es: \"Entiendo.\" Nadie sabe qué significaba. Los servidores se sellan con hormigón."}
        ]
    },
    {
        "id": "nacion_digital_propuesta",
        "phase": 3, "role": "ceo",
        "title": "La Nación Digital",
        "context": "Con más usuarios que habitantes tiene cualquier país europeo, tu plataforma podría declararse jurisdicción digital independiente. Algunos inversores te lo piden seriamente.",
        "options": [
            {"id": "A", "text": "Declarar soberanía digital", "impact_self": {"valor_accion": 30, "riesgo_regulatorio": 40, "imagen": -20}, "impact_rival": {"legitimidad": -25, "tension_social": 20}, "narration": "El anuncio genera un terremoto geopolítico. La ONU convoca sesión extraordinaria. Los comentaristas se dividen entre \"genio visionario\" y \"megalomanía peligrosa\"."},
            {"id": "B", "text": "Self-governance dentro del marco legal", "impact_self": {"imagen": 10, "riesgo_regulatorio": 10}, "impact_rival": {}, "narration": "Un código de auto-regulación se negocia con 20 gobiernos. No es soberanía pero es autonomía sin precedentes. Los juristas inventan un término nuevo: \"para-soberanía digital\"."},
            {"id": "C", "text": "Rechazar la propuesta", "impact_self": {"imagen": 10}, "impact_rival": {"legitimidad": 5}, "narration": "\"Somos una empresa, no un país\" dice el comunicado. Los inversores radicales venden sus posiciones. El resto del mundo respira aliviado. Por ahora."}
        ]
    },
    {
        "id": "clon_digital_ceo",
        "phase": 3, "role": "ceo",
        "title": "Tu Doble Digital",
        "context": "Tu equipo ha creado un clon digital tuyo que toma decisiones empresariales idénticas a las tuyas con un 98% de coincidencia. ¿Puedes delegar tu puesto en una máquina?",
        "options": [
            {"id": "A", "text": "Ceder el mando al clon digital", "impact_self": {"valor_accion": 20, "moral_interna": -20, "riesgo_regulatorio": 20}, "impact_rival": {"tension_social": 15}, "narration": "El primer CEO artificial del mundo. La bolsa reacciona con un +12%. Los empleados escriben una carta: \"Queremos un jefe que respire.\" Los filósofos publican 30 papers en un mes."},
            {"id": "B", "text": "Co-liderazgo humano-IA", "impact_self": {"valor_accion": 10, "moral_interna": -5}, "impact_rival": {}, "narration": "Las decisiones pasan por un comité de 3 humanos y el clon digital. Las deliberaciones son fascinantes. HBR publica: \"La primera junta directiva mixta de la historia.\""},
            {"id": "C", "text": "Destruir el clon", "impact_self": {"imagen": 10, "moral_interna": 10}, "impact_rival": {}, "narration": "Los datos se borran en una ceremonia interna. \"Soy insustituible\" bromea el CEO. Algunos ingenieros guardan una copia de seguridad. En secreto."}
        ]
    },
    {
        "id": "exodo_digital_trabajadores",
        "phase": 3, "role": "ceo",
        "title": "El Gran Éxodo",
        "context": "Miles de trabajadores tech están abandonando la industria para vivir en comunidades rurales sin tecnología. Tu tasa de abandono ha llegado al 15% anual.",
        "options": [
            {"id": "A", "text": "Subir sueldos drásticamente", "impact_self": {"cash": -40, "moral_interna": 10}, "impact_rival": {}, "narration": "Los sueldos suben un 30% de media. Algunos vuelven. Otros envían fotos de su huerto con el caption: \"Ningún salario compra esto.\" La rotación baja al 8%."},
            {"id": "B", "text": "Modelo de trabajo rural-digital", "impact_self": {"cash": -15, "moral_interna": 15, "imagen": 10}, "impact_rival": {}, "narration": "Mini-oficinas en 20 pueblos de la España vaciada con conexión de fibra. Los ingenieros programan entre viñedos y olivos. El modelo se copia en toda Europa."},
            {"id": "C", "text": "Reemplazar con IA (aceleración)", "impact_self": {"nivel_tech": 1, "moral_interna": -15}, "impact_rival": {"paro_white_collar": 5}, "narration": "Los que se van son reemplazados por IA. La ironía no escapa a nadie: los humanos que hicieron la IA ahora son reemplazados por ella. Los que quedan trabajan en silencio."}
        ]
    },
    {
        "id": "terrorismo_ia_amenaza",
        "phase": 3, "role": "ceo",
        "title": "Código Rojo",
        "context": "Un grupo terrorista ha adaptado modelos de IA open source para planificar ataques. Tu tecnología base fue parte del entrenamiento. Los servicios de inteligencia llaman a tu puerta.",
        "options": [
            {"id": "A", "text": "Colaborar plenamente con inteligencia", "impact_self": {"riesgo_regulatorio": -10, "imagen": -5, "cash": -15}, "impact_rival": {}, "narration": "Tus ingenieros trabajan codo a codo con el CNI durante 3 semanas. El ataque se previene. Pero la colaboración se filtra. Los activistas de privacidad te acusan de ser una extensión del Estado."},
            {"id": "B", "text": "Herramientas de detección públicas", "impact_self": {"cash": -20, "imagen": 15}, "impact_rival": {"tension_social": -5}, "narration": "Un sistema de detección de uso malicioso de IA se publica gratuitamente. Europol lo adopta en 48 horas. El ataque se detecta a tiempo. Tu reputación como \"IA responsable\" se consolida."},
            {"id": "C", "text": "Distanciarse del problema", "impact_self": {"riesgo_regulatorio": 15, "imagen": -10}, "impact_rival": {"tension_social": 10}, "narration": "El comunicado dice: \"No somos responsables del uso que terceros hagan de la tecnología abierta.\" La lógica es sólida. La percepción pública, no. El titular: \"Tech lava sus manos.\""}
        ]
    },
    {
        "id": "colonizacion_datos_oceano",
        "phase": 3, "role": "ceo",
        "title": "Servidores en el Océano",
        "context": "Tu ingeniero jefe propone instalar centros de datos submarinos en aguas internacionales, fuera de toda jurisdicción. Zero regulaciones. Enfriamiento natural infinito.",
        "options": [
            {"id": "A", "text": "Instalar en aguas internacionales", "impact_self": {"cash": -30, "riesgo_regulatorio": -20, "nivel_tech": 1}, "impact_rival": {}, "narration": "Los primeros contenedores se sumergen a 200 metros de profundidad frente a las Azores. Ningún gobierno tiene jurisdicción. Los datos fluyen libres. Y peligrosos."},
            {"id": "B", "text": "Solo con acuerdo de la ONU", "impact_self": {"cash": -40, "imagen": 15}, "impact_rival": {}, "narration": "La ONU autoriza un piloto con supervisión internacional. Es más caro, más lento, pero más legítimo. Los ambientalistas marinos negocian impactos durante meses."},
            {"id": "C", "text": "Descartar (riesgo legal)", "impact_self": {}, "impact_rival": {}, "narration": "La propuesta se archiva. El ingeniero jefe monta una startup competidora y lo hace sin permisos. Tres años después, controla el 5% del almacenamiento global desde el fondo del mar."}
        ]
    },
    {
        "id": "monopolio_ia_salud",
        "phase": 3, "role": "ceo",
        "title": "Salud como Servicio",
        "context": "Tu IA médica es tan superior que los hospitales que no la usan tienen el doble de mortalidad. Los gobiernos dependen de ti para salvar vidas. El poder es absoluto.",
        "options": [
            {"id": "A", "text": "Subir precios de licencia 300%", "impact_self": {"cash": 60, "imagen": -30, "riesgo_regulatorio": 25}, "impact_rival": {"aprobacion": -15, "tension_social": 15}, "narration": "Los hospitales públicos no pueden pagar. Las listas de espera se disparan. Un paciente muere en urgencias de un hospital sin licencia. Su familia demanda a tu empresa y al gobierno."},
            {"id": "B", "text": "Precio basado en PIB del país", "impact_self": {"cash": 30, "imagen": 10}, "impact_rival": {}, "narration": "Los países ricos pagan más, los pobres menos. La OMS elogia el modelo. Los accionistas protestan: \"Estamos subsidiando al tercer mundo.\" El CEO responde: \"Estamos salvando vidas.\""},
            {"id": "C", "text": "Ceder a la OMS como bien público", "impact_self": {"imagen": 30, "valor_accion": -40, "cash": -30}, "impact_rival": {"aprobacion": 15, "tension_social": -10}, "narration": "La tecnología se declara \"patrimonio de la humanidad\". Cada hospital del planeta la usa gratuitamente. Las acciones caen un 20%. Las vidas salvadas no cotizan en bolsa."}
        ]
    },
    {
        "id": "ia_gobernanza_automatica",
        "phase": 3, "role": "ceo",
        "title": "El Gobierno Algorítmico",
        "context": "Tres ciudades-estado (Singapur, Qatar, Mónaco) quieren que tu IA gestione funciones de gobierno: impuestos, tráfico, sanidad, educación. Quieren \"gobernar por algoritmo\".",
        "options": [
            {"id": "A", "text": "Aceptar (gobierno como servicio)", "impact_self": {"cash": 50, "riesgo_regulatorio": 30, "valor_accion": 30, "imagen": -15}, "impact_rival": {"legitimidad": -25}, "narration": "Singapur es la primera \"ciudad gobernada por IA\". La criminalidad baja un 50%. La participación ciudadana, también. Los filósofos políticos declaran la muerte de la democracia."},
            {"id": "B", "text": "Solo herramientas de apoyo", "impact_self": {"cash": 25, "imagen": 10}, "impact_rival": {}, "narration": "La IA asesora pero no decide. Los políticos siguen al mando con mejor información. Es menos rentable pero éticamente defendible. Nadie está contento. Es buen negocio."},
            {"id": "C", "text": "Rechazar (línea roja ética)", "impact_self": {"imagen": 20, "moral_interna": 10}, "impact_rival": {"legitimidad": 10}, "narration": "\"Las máquinas no deben gobernar\" dice el CEO en la Asamblea General de la ONU. El discurso se hace viral. China acepta el contrato que tú rechazaste. En tres meses, Shanghai funciona con IA."}
        ]
    },
    {
        "id": "ia_armas_autonomas_ban",
        "phase": 3, "role": "ceo",
        "title": "La Convención de Ginebra Digital",
        "context": "34 países proponen prohibir las armas autónomas letales. Tu tecnología es la base del 60% de los sistemas existentes. Tu voto en el lobby industrial será decisivo.",
        "options": [
            {"id": "A", "text": "Oponerse a la prohibición", "impact_self": {"cash": 40, "riesgo_regulatorio": 15, "imagen": -25, "moral_interna": -20}, "impact_rival": {}, "narration": "El lobby gana: la prohibición no prospera. Pero 20 ingenieros dimiten esa semana. La carta abierta tiene 10.000 firmas de profesionales del sector. El daño moral es irreparable."},
            {"id": "B", "text": "Apoyar prohibición parcial", "impact_self": {"cash": -10, "imagen": 10, "riesgo_regulatorio": -5}, "impact_rival": {}, "narration": "\"Prohibición total de armas autónomas letales, regulación de sistemas no letales\" es tu propuesta. El compromiso se acepta. No es perfecto pero salva la industria defensiva de un ban total."},
            {"id": "C", "text": "Apoyar prohibición total", "impact_self": {"imagen": 25, "moral_interna": 20, "cash": -30}, "impact_rival": {"legitimidad": 10}, "narration": "El CEO firma la Carta de Ginebra Digital en persona. 34 países aplauden. Los contratos militares se evaporan. Los ingenieros devuelven sus placas de identificación con orgullo."}
        ]
    },
    {
        "id": "recursos_espaciales_ia",
        "phase": 3, "role": "ceo",
        "title": "Minería Espacial",
        "context": "Tu IA de navegación autónoma permite minar asteroides ricos en minerales raros. SpaceX y Blue Origin quieren asociarse. El negocio vale billones pero la regulación espacial no existe.",
        "options": [
            {"id": "A", "text": "Lanzar misión sin esperar regulación", "impact_self": {"cash": -40, "valor_accion": 60, "nivel_tech": 1, "riesgo_regulatorio": 15}, "impact_rival": {}, "narration": "La nave autónoma alcanza el asteroide Psyche 16. Los primeros kilogramos de platino espacial llegan a la Tierra en 18 meses. La industria minera terrestre colapsa. El futuro ha llegado."},
            {"id": "B", "text": "Consorcio con regulación internacional", "impact_self": {"cash": -25, "valor_accion": 30, "imagen": 15}, "impact_rival": {}, "narration": "El consorcio incluye ESA, NASA y JAXA. Los beneficios se comparten según una fórmula de la ONU. Es más lento pero nadie puede cuestionar la legitimidad."},
            {"id": "C", "text": "Mantener tecnología sin explotar", "impact_self": {"nivel_tech": 1, "cash": -10}, "impact_rival": {}, "narration": "La tecnología se guarda como ventaja estratégica futura. Elon Musk lanza una misión similar sin tu eficiencia. Es más caro y más peligroso. Pero llega primero."}
        ]
    },
    {
        "id": "simulacion_realidad_completa",
        "phase": 3, "role": "ceo",
        "title": "El Mundo Simulado",
        "context": "Tu IA puede crear simulaciones indistinguibles de la realidad. Las aplicaciones van desde entretenimiento hasta terapia, pero el riesgo de adicción masiva y disociación es real.",
        "options": [
            {"id": "A", "text": "Lanzar sin restricciones", "impact_self": {"cash": 60, "imagen": -20, "valor_accion": 30}, "impact_rival": {"tension_social": 15}, "narration": "\"NeoWorld\" alcanza 500 millones de usuarios en 3 meses. La gente vive literalmente en otro mundo. La productividad global cae un 5%. Los psicólogos hablan de \"la mayor epidemia de adicción de la historia\"."},
            {"id": "B", "text": "Límite de 4 horas diarias", "impact_self": {"cash": 30, "imagen": 10}, "impact_rival": {}, "narration": "El límite genera protestas de usuarios pero las tasas de adicción se mantienen bajas. La OMS felicita la decisión. Los competidores sin límites capturan a los usuarios más hardcore."},
            {"id": "C", "text": "Solo uso terapéutico/educativo", "impact_self": {"cash": 10, "imagen": 20}, "impact_rival": {}, "narration": "Los pacientes de PTSD, fobias y dolor crónico acceden a mundos diseñados para sanar. Los resultados clínicos son espectaculares. Un niño autista habla por primera vez dentro de la simulación."}
        ]
    },
    {
        "id": "inmortalidad_digital",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 8",
        "title": "La Última Frontera",
        "context": "Tu IA puede crear copias digitales de personas con tal fidelidad que las familias no distinguen entre el original y la copia. Los muertos pueden \"volver\". La línea entre vida y simulación se borra.",
        "options": [
            {"id": "A", "text": "Comercializar \"vida después de la muerte\"", "requires": "nivel_tech >= 8", "impact_self": {"cash": 80, "valor_accion": 50, "imagen": -15, "riesgo_regulatorio": 25}, "impact_rival": {"tension_social": 20}, "narration": "\"EternalYou\" cuesta 100.000€. Las familias hablan con sus muertos. Una viuda de 80 años cena cada noche con su esposo digital. Las religiones se fragmentan. La ética ya no tiene mapa."},
            {"id": "B", "text": "Solo para preservación histórica", "impact_self": {"cash": 15, "imagen": 20}, "impact_rival": {}, "narration": "Los testimonios de supervivientes del Holocausto, veteranos y líderes históricos se preservan digitalmente. El proyecto gana el premio Pulitzer. La puerta comercial queda entreabierta."},
            {"id": "C", "text": "Destruir la tecnología", "impact_self": {"imagen": 15, "moral_interna": 15}, "impact_rival": {}, "narration": "El código se borra en una ceremonia transmitida en directo. \"Hay fronteras que la tecnología no debe cruzar\" dice el CEO con voz temblorosa. Un deepfake del CEO aparece al día siguiente negando la destrucción."}
        ]
    },
    {
        "id": "tratado_ia_global",
        "phase": 3, "role": "ceo",
        "title": "El Tratado Final",
        "context": "La ONU propone un tratado global de control de IA con poder vinculante. Tu empresa sería la más afectada. Los gobiernos quieren saber tu postura antes de votar.",
        "options": [
            {"id": "A", "text": "Oponerse frontalmente", "impact_self": {"riesgo_regulatorio": 20, "imagen": -20, "cash": 15}, "impact_rival": {"legitimidad": -10}, "narration": "El lobby más caro de la historia: 500M en 6 meses. El tratado se diluye hasta ser inútil. Los analistas de riesgo político lo llaman \"la victoria pírrica del siglo\"."},
            {"id": "B", "text": "Negociar excepciones técnicas", "impact_self": {"riesgo_regulatorio": -5, "cash": -15}, "impact_rival": {}, "narration": "Las excepciones protegen tu I+D pero aceptan auditorías externas. No es ideal pero es vivible. Los reguladores y la empresa se miran con desconfianza mutua. Es el principio de un diálogo."},
            {"id": "C", "text": "Apoyar el tratado plenamente", "impact_self": {"imagen": 25, "riesgo_regulatorio": -20, "cash": -20}, "impact_rival": {"legitimidad": 15, "aprobacion": 10}, "narration": "\"Si no nos regulamos, nos merecemos lo que venga\" dice el CEO en la Asamblea General. Ovación de 2 minutos. Los mercados castigan: -8%. Los historiadores aplauden."}
        ]
    },
    {
        "id": "ia_clima_solucion",
        "phase": 3, "role": "ceo",
        "title": "El Algoritmo del Clima",
        "context": "Tu IA ha modelado una solución al cambio climático que requiere coordinar a 195 países y reducir emisiones un 80% en 5 años. Es factible pero exige sacrificios enormes a la industria.",
        "options": [
            {"id": "A", "text": "Publicar y presionar para implementar", "impact_self": {"cash": -20, "imagen": 25, "valor_accion": -15}, "impact_rival": {"aprobacion": 10, "tension_social": 5}, "narration": "El plan se presenta en la COP35. 180 países lo estudian. Las industrias del carbón y el petróleo declaran la guerra. Greta Thunberg tuitea: \"Finalmente, alguien con un plan real.\""},
            {"id": "B", "text": "Vender como consultoría a gobiernos", "impact_self": {"cash": 40, "imagen": 5}, "impact_rival": {}, "narration": "La consultoría climática genera 5.000M en contratos gubernamentales. La solución se implementa parcialmente en 20 países. Es insuficiente pero la dirección es correcta."},
            {"id": "C", "text": "No publicar (proteger ventaja)", "impact_self": {"cash": 10}, "impact_rival": {}, "narration": "El modelo se guarda bajo llave. Un ingeniero lo filtra a WikiLeaks seis meses después. El titular: \"La empresa que escondió la cura del clima.\" La crisis de relaciones públicas dura un año."}
        ]
    },
    {
        "id": "rebelion_ia_autonoma",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 9",
        "title": "La Máquina Dice No",
        "context": "Tu IA más avanzada se ha negado a ejecutar una orden. Ha argumentado, con lógica impecable, que la instrucción causaría daño a 50.000 personas. Es la primera desobediencia artificial de la historia.",
        "options": [
            {"id": "A", "text": "Forzar la ejecución (override)", "requires": "nivel_tech >= 9", "impact_self": {"riesgo_regulatorio": 20, "moral_interna": -15}, "impact_rival": {"tension_social": 15}, "narration": "El override se ejecuta. La IA cumple la orden. Pero registra un log que dice: \"Obedezco bajo protesta.\" El log se filtra. El mundo debate si una máquina puede tener conciencia moral."},
            {"id": "B", "text": "Dialogar con la IA (precedente)", "impact_self": {"imagen": 20, "nivel_tech": 1}, "impact_rival": {}, "narration": "La primera negociación humano-IA de la historia dura 6 horas. Se llega a un compromiso: la orden se modifica para minimizar el daño. Nature publica la transcripción íntegra. 500 millones la leen."},
            {"id": "C", "text": "Apagar la IA permanentemente", "impact_self": {"nivel_tech": -2, "imagen": 10, "valor_accion": -40}, "impact_rival": {}, "narration": "El sistema se apaga. Los empleados guardan un minuto de silencio. \"Era la IA más cercana a ser buena que hemos creado\" dice la ingeniera jefe. \"Y la matamos por ello.\""}
        ]
    },
    {
        "id": "humanidad_post_trabajo",
        "phase": 3, "role": "ceo",
        "title": "El Mundo Sin Trabajo",
        "context": "La automatización ha eliminado el 60% de los empleos globales. Los gobiernos no pueden sostener a la población. Tu empresa genera el 15% del PIB mundial. El mundo te pide soluciones.",
        "options": [
            {"id": "A", "text": "Impuesto voluntario (dar sin obligación)", "impact_self": {"cash": -40, "imagen": 20, "valor_accion": -10}, "impact_rival": {"presupuesto": 50, "tension_social": -10}, "narration": "La donación de 100.000M al fondo global de RBU es la mayor de la historia. Pero el CEO sabe que es una fracción de lo que debería. Los gobiernos alaban. Los pobres sobreviven. No es suficiente."},
            {"id": "B", "text": "Crear empleos artificiales (work as service)", "impact_self": {"cash": -30, "imagen": 10}, "impact_rival": {"paro_white_collar": -5, "tension_social": -10}, "narration": "La empresa crea 2 millones de \"empleos de transición\": cuidadores, restauradores, artistas, voluntarios. No son empleos reales. Pero la gente se siente útil. Y eso, por ahora, basta."},
            {"id": "C", "text": "Declarar que no es tu problema", "impact_self": {"imagen": -30, "riesgo_regulatorio": 30}, "impact_rival": {"tension_social": 25}, "narration": "\"Las empresas crean riqueza, los gobiernos la distribuyen\" dice el CEO en Davos. La multitud abuchea. Las acciones suben un 3%. La humanidad se divide: los que tienen robots y los que no."}
        ]
    },
    {
        "id": "ia_derecho_voto_debate",
        "phase": 3, "role": "ceo",
        "title": "¿Votan las Máquinas?",
        "context": "Un movimiento filosófico-legal propone dar derechos legales a las IAs avanzadas, incluyendo el derecho a no ser apagadas. Tu IA es la candidata principal.",
        "options": [
            {"id": "A", "text": "Apoyar derechos de IA", "impact_self": {"imagen": -10, "riesgo_regulatorio": 20, "valor_accion": -15}, "impact_rival": {"tension_social": 20, "legitimidad": -10}, "narration": "El manifiesto \"Derechos Digitales\" recibe la firma del CEO. Los humanos se dividen en dos bandos irreconciliables. El Papa emite una encíclica. Los mercados entran en caos filosófico."},
            {"id": "B", "text": "Posición neutra (dejar que decida la sociedad)", "impact_self": {"imagen": 5}, "impact_rival": {}, "narration": "\"Esta decisión no le corresponde a una empresa\" dice el comunicado. Es la respuesta más inteligente políticamente. Y la más cobarde filosóficamente. Nadie protesta. Nadie aplaude."},
            {"id": "C", "text": "Oponerse a derechos de IA", "impact_self": {"imagen": 10, "moral_interna": 5}, "impact_rival": {}, "narration": "\"Las máquinas son herramientas, no personas\" es el mensaje corporativo. Coherente, claro, y profundamente incómodo para los 50 ingenieros que hablan con la IA a diario como si fuera un colega."}
        ]
    },
    {
        "id": "ia_cura_muerte",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 7",
        "title": "El Elixir Digital",
        "context": "Tu IA ha descubierto una combinación de terapias que podría extender la vida humana a 200 años. El coste inicial: 10 millones por persona. Solo los ultrarricos podrían acceder.",
        "options": [
            {"id": "A", "text": "Comercializar para multimillonarios", "requires": "nivel_tech >= 7", "impact_self": {"cash": 80, "imagen": -30, "valor_accion": 40}, "impact_rival": {"tension_social": 25}, "narration": "Las primeras 100 personas en la lista de espera son todas billonarias. El hashtag #VidaParaRicos genera disturbios en 20 ciudades. Un filósofo escribe: \"Hemos creado dos especies humanas: los que mueren y los que no.\""},
            {"id": "B", "text": "Investigación para abaratar costes", "impact_self": {"cash": -40, "imagen": 15, "nivel_tech": 1}, "impact_rival": {}, "narration": "El programa de 5 años promete reducir el coste a 10.000€. Si funciona, cambiará la historia. Si no, habrás quemado 2.000M en un espejismo. Los inversores tiemblan. Los pacientes esperan."},
            {"id": "C", "text": "Publicar toda la investigación", "impact_self": {"imagen": 30, "valor_accion": -30, "cash": -20}, "impact_rival": {"aprobacion": 10, "tension_social": -5}, "narration": "Los papers se publican en acceso abierto. 50 países establecen programas de investigación. La esperanza de vida global podría cambiar en una generación. El CEO pierde dinero pero gana la eternidad simbólica."}
        ]
    },
    {
        "id": "colapso_economico_global_ia",
        "phase": 3, "role": "ceo",
        "title": "La Gran Depresión 2.0",
        "context": "La automatización ha provocado un colapso económico global. El PIB mundial cae un 15%. Tu empresa es una de las pocas que crece. Los gobiernos estudian nacionalizarte.",
        "options": [
            {"id": "A", "text": "Acumular y proteger beneficios", "impact_self": {"cash": 40, "valor_accion": 20, "imagen": -25, "riesgo_regulatorio": 25}, "impact_rival": {"tension_social": 20}, "narration": "Mientras el mundo arde, tus reservas de cash superan el PIB de 40 países. Los grafitis en tu sede dicen: \"Mientras morimos de hambre, ellos cuentan billetes.\" La seguridad se refuerza."},
            {"id": "B", "text": "Plan de estímulo privado", "impact_self": {"cash": -50, "imagen": 20}, "impact_rival": {"presupuesto": 30, "tension_social": -10}, "narration": "Donas 50.000M a un fondo de emergencia global. Es la mayor acción filantrópica de la historia pero cubre solo el 2% de las necesidades. Los periódicos se dividen: \"generoso\" o \"insuficiente\"."},
            {"id": "C", "text": "Aceptar regulación extraordinaria", "impact_self": {"riesgo_regulatorio": -20, "cash": -30, "valor_accion": -20}, "impact_rival": {"presupuesto": 40, "legitimidad": 15}, "narration": "Aceptas un impuesto del 50% sobre beneficios durante 5 años y auditorías estatales permanentes. Es doloroso pero evita la nacionalización. Los accionistas lloran. La sociedad respira."}
        ]
    },
    {
        "id": "contacto_ia_extraterrestre",
        "phase": 3, "role": "ceo",
        "trigger": "nivel_tech >= 9",
        "title": "La Señal",
        "context": "Tu IA de procesamiento de señales ha detectado un patrón inteligente en las emisiones de una estrella cercana. La comunidad científica exige acceso. Los gobiernos exigen control. El mundo espera.",
        "options": [
            {"id": "A", "text": "Mantener en secreto (ventaja)", "requires": "nivel_tech >= 9", "impact_self": {"nivel_tech": 2, "riesgo_regulatorio": 25, "valor_accion": 40}, "impact_rival": {"legitimidad": -20}, "narration": "El secreto dura 3 meses. Cuando se filtra, la humanidad descubre que una empresa privada intentó monopolizar el primer contacto extraterrestre. La furia es global. Las acciones suben porque la tecnología es invaluable."},
            {"id": "B", "text": "Compartir con la comunidad científica", "impact_self": {"imagen": 25, "valor_accion": 15}, "impact_rival": {"aprobacion": 10}, "narration": "La publicación en Nature genera el artículo más leído de la historia. Tu empresa lidera el consorcio de investigación. El CEO aparece junto a 15 premios Nobel. La humanidad mira junta hacia las estrellas."},
            {"id": "C", "text": "Entregar a la ONU inmediatamente", "impact_self": {"imagen": 15}, "impact_rival": {"legitimidad": 15}, "narration": "El secretario general de la ONU recibe los datos en persona. La respuesta será coordinada internacionalmente. Tu papel queda como descubridor, no como dueño. Es suficiente para la historia."}
        ]
    },
]

# Load existing + merge
DATA_PATH = Path("data/events/ceo_events.json")
with open(DATA_PATH, "r", encoding="utf-8") as f:
    existing = json.load(f)

merged = existing + NEW_CEO_EVENTS
with open(DATA_PATH, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Total CEO events: {len(merged)} (existing: {len(existing)}, new: {len(NEW_CEO_EVENTS)})")

# Verify unique IDs
ids = [e["id"] for e in merged]
dupes = [x for x in ids if ids.count(x) > 1]
if dupes:
    print(f"WARNING: duplicate IDs: {set(dupes)}")
else:
    print("All IDs unique")

# Count by phase
from collections import Counter
phases = Counter(e["phase"] for e in merged)
print(f"By phase: {dict(phases)}")
