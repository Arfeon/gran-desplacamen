const campaignMonths = 36

// One evening in each month, with a specific opportunity that expires.
const evenings = [
  ['El fitxer de fa un any', 'En Pau m’ha enviat el nostre joc. A la primera pantalla encara hi ha les dues bicicletes amb què anàvem al Vapor.', 'Refer el trajecte fins al Vapor', 'Hi he dibuixat el revolt on sempre m’esperava.', 'create'],
  ['La tercera clau', 'Al carrer dels tallers obren la persiana. Reconec la noia que repartia fullets de l’escola. Em demana ajuda amb el web.', 'Fer-li el web per 140 €', 'Ja té el primer client. Jo també: ella.', 'work'],
  ['El grup del bloc', 'Algú busca qui li arregli una porta. En quatre minuts hi ha nou respostes. La desena és un adhesiu d’algú rient.', 'Ajudar a muntar un torn de trucades', 'Per una nit, el telèfon del barri el porta algú altre.', 'organise'],
  ['Una oferta que caduca', '«Últim dia per aprendre a pressupostar amb IA.» El comptador torna a començar quan actualitzo la pàgina.', 'Comparar els cursos fins tard', 'He guardat sis pestanyes. No recordo què volia buscar.', 'feed'],
  ['La factura del segon', 'Una veïna ha ajornat la cuina. Des que van fer fora el seu fill de les oficines, li paga el lloguer.', 'Passar factures a net per 140 €', 'He hagut d’esborrar tres encàrrecs de la llista.', 'work'],
  ['Un dissabte lliure', 'En Pau proposa fer una partida com abans. Li dic que tinc coses pendents. Fa deu minuts que miro el cursor.', 'Obrir el joc amb en Pau', 'Hem trobat un error que fa volar les bicicletes. L’hem deixat.', 'create'],
  ['El mateix replà', 'La noia del web necessita algú que li porti els avisos. Un antic company també s’hi ha ofert. Demana 180 €.', 'Oferir-m’hi per 140 €', 'M’ha triat. Al replà, el meu company m’ha preguntat si en sabia res.', 'bid'],
  ['La llibreta dels preus', 'Al bar corren dos pressupostos per la mateixa feina. Algú ha hagut de treure’n les hores de desplaçament per guanyar-la.', 'Dur les tarifes al ple', 'La Núria les llegeix en veu alta. Algú pregunta pel viatge de tornada.', 'organise'],
  ['En directe', 'El noi del curs entrevista tres alumnes que han obert negoci. Pregunto quants van començar. El comentari desapareix.', 'Esperar fins al final del directe', 'Ara em surten els seus anuncis fins i tot quan busco música.', 'feed'],
  ['Una altra manera de fer-ho', 'No sé animar la pluja. Provo l’assistent amb un esbós meu. En mitja hora tinc una cosa que fa anys que volia fer.', 'Fer que plogui al joc', 'En Pau ha reconegut el carrer només pel reflex dels fanals.', 'create'],
  ['Les claus', 'Una botiga vol tornar a obrir els dissabtes. Em paguen per passar el catàleg a l’ordinador.', 'Acceptar l’extra de 140 €', 'Surto quan ja han recollit les taules de la festa del barri.', 'work'],
  ['Dos anys', 'Al sopar algú pregunta on ens veiem d’aquí a cinc anys. En Pau talla el pa molt a poc a poc.', 'Convèncer el bloc de presentar una proposta', 'Ningú s’ha compromès a cinc anys. Dimecres sí que hi serem.', 'organise'],
  ['Una mà nova', 'A la fira del Vapor un braç pren mides i talla una porta a mida. Al vídeo promocional han deixat fora els dos intents fallits.', 'Mirar totes les demostracions', 'Reconec la sala. Jo també hi vaig fer una demostració.', 'feed'],
  ['El pis pilot', 'Al bloc busquen algú que revisi les mides del sistema nou. Diuen que només caldrà fer-ho aquesta vegada.', 'Revisar els plànols per 140 €', 'He corregit un angle. Al segon pis el programa ja ho ha fet sol.', 'work'],
  ['Els marges', 'La noia del web ha afegit una casella: «Ho necessito avui». Té por que, si no contesta de seguida, truquin al següent.', 'Fer-li el torn de nit per 140 €', 'A les tres arriba un avís. Només volien saber el preu.', 'work'],
  ['La cantonada', 'En Pau vol que al joc es pugui entrar a les botigues. Li pregunto de quin any vol que siguin.', 'Dibuixar els aparadors de memòria', 'Dins del joc, els llums es poden encendre un per un.', 'create'],
  ['Sense cita', 'A l’oficina de tràmits ara ens atén una pantalla. La dona que ajudava a omplir els papers espera darrere meu.', 'Acompanyar-la a l’assemblea', 'Ens explica quins expedients no sap resoldre el sistema.', 'organise'],
  ['Un altre anunci', '«Aprèn a reparar els robots que instal·len cuines.» Aquesta vegada reconec el professor. Repartia els diplomes de l’escola.', 'Quedar-me a la sessió informativa', 'He tornat a preguntar si hi ha feina. M’han dit quantes places queden.', 'feed'],
  ['La lletra petita', 'Una plataforma ofereix passar-me avisos del barri. Paga 140 € per guàrdia i demana resposta en noranta segons.', 'Fer la guàrdia', 'He dut el mòbil fins a la dutxa.', 'work'],
  ['Una tarda de prova', 'Una nena del bloc vol provar el joc. Em pregunta si s’hi pot jugar sense guanyar.', 'Deixar-la jugar i arreglar els controls', 'Ha aparcat la bicicleta i ha estat escoltant la pluja.', 'create'],
  ['La reunió de pares', 'A l’institut demanen voluntaris per explicar quins estudis tenen futur. M’han ofert el torn de paraula després del director del Vapor.', 'Explicar també què va passar després', 'Un noi pregunta si m’agrada programar. Feia molt que ningú m’ho preguntava.', 'organise'],
  ['L’última factura', 'La noia del web demana un cop de mà amb els comptes. Hi ha una columna per a les hores que ningú li ha pagat.', 'Fer els comptes per 140 €', 'Al final de la columna hi havia tots els diumenges.', 'work'],
  ['La còpia', 'En Pau ha trobat una foto de quan vam començar el joc. A la pissarra hi deia: «Ho acabarem per Nadal».', 'Preparar una versió per al barri', 'He posat els dos noms als crèdits. Per una vegada no són els d’un informe.', 'create'],
  ['Diumenge, un altre cop', 'El mòbil vibra. «Què fas dissabte?», diu en Pau. Miro el calendari buit. Abans m’hauria semblat una bona notícia.', 'Reservar dissabte per al nostre joc', 'He escrit «sí» sense afegir «si no em surt res».', 'create']
]

// The same orders reach the board and parliament through different people.
function contractVoice(s, role) {
  const m = s.lives
  const board = [
    ['La cadira buida', s.rehired ? 'Un dels deu de suport assenyala una errada al pressupost de les portes. Fa un any hauria acceptat el total sense mirar-lo.' : 'Una clienta espera des de dijous que algú li canviï el sentit d’obertura d’una porta. L’assistent li envia cada dia la mateixa disculpa.'],
    ['La signatura', 'El taller vol saber si l’obra pública és segura. Li explico que una previsió no és una comanda. Em recorda que nosaltres també li demanem que reservi dates.'],
    ['El segon proveïdor', 'Finances vol dos pressupostos. Són gairebé idèntics. Al peu de tots dos hi ha el mateix número de mòbil.'],
    ['La reserva', 'Al ple encara discuteixen les finestres. A la nau ja han tallat els marcs. Si no surt, em preguntaran si me’ls quedo.'],
    ['La bestreta', 'El fuster em demana cobrar abans de començar. El banc li ha retirat el crèdit. El banc que ens acaba de premiar per pagar més tard.'],
    ['Quatre mesos', 'Una aprenenta vol saber si després de les obres podrà quedar-se. Compres diu que no és de la nostra plantilla. Ella m’ho havia preguntat a mi.'],
    ['Una rebaixa', 'Un antic treballador m’ofereix portar els avisos per sota de la tarifa habitual. He començat a escriure «això no és un sou». He esborrat la frase.'],
    ['El cost del trajecte', 'Arriben al ple les tarifes dels tallers. Em demanen si nosaltres paguem també el viatge de tornada. Busco el contracte.'],
    ['El vídeo de l’escola', 'Surto al vídeo dient que sempre ens caldran mans. El taller que hi surt després m’acaba de demanar si tindrà feina el mes vinent.'],
    ['Una previsió', 'Al consell em demanen que pressuposti les obres pendents com si ja estiguessin aprovades. Encara recordo les finestres.'],
    ['La visita', 'Un fabricant vol provar un braç a la nau. Diu que el podem tornar si no ens convenç. Li pregunto qui es queda les mides que aprendrà.'],
    ['La segona llista', 'M’han deixat dues carpetes. Una diu «proveïdors». L’altra, «tasques automatitzables». A dins hi ha els mateixos noms.'],
    ['El tercer intent', 'Al tercer intent el braç talla la porta sense esquerdar-la. M’han passat el vídeo per donar-hi el vistiplau. Comença al tercer intent.'],
    ['Qui rectifica', 'El tècnic diu que ara el sistema reconeix les parets tortes. A la factura hi veig una tarda de feina d’una persona que no surt al vídeo.'],
    ['Fora de termini', 'El braç no fa guàrdies. El taller sí. Al full de costos només comparem el que val fabricar la peça.'],
    ['El carrer de baix', s.privateGate ? 'Des del cotxe veig la reixa del pati. Fa mesos que no sé qui s’hi hauria aturat a llegir el tauler.' : 'Al taller del pati em pregunten si queda res per repartir. Em trec l’abric per guanyar temps.'],
    ['Servei tècnic', s.rehired ? 'Els de suport detecten una sèrie de mides equivocades. La màquina n’ha repetit cent abans que poguessin aturar-la.' : 'Necessito parlar amb algú de suport. A l’organigrama hi ha la casella que vam decidir no cobrir.'],
    ['El nou curs', 'L’escola em demana quantes places de manteniment puc oferir. El fabricant inclou el servei en el preu.'],
    ['Una sola oferta', 'Compres celebra que hem simplificat la cadena. Jo miro el telèfon del fabricant. Si demà apuja el preu, a qui més puc trucar?'],
    ['La pregunta del consell', 'Em demanen quantes de les meves decisions es podrien prendre només amb el full de càlcul. Els dic que em deixin fins dilluns.'],
    ['Orientació professional', 'A l’institut em pregunten què estudiaria avui. Al programa, després del meu nom, hi diu «Torn obert». Reconec les diapositives que vaig portar fa tres anys.'],
    ['La columna buida', 'He refet el full de càlcul. A la columna de cost hi he posat les hores que passem arreglant errors. El consell em demana la versió d’abans.'],
    ['La meva signatura', 'Aquesta és l’última compra abans que em revisin el contracte. La proposta ja ve marcada. Al peu, però, encara hi falta la meva signatura.'],
    ['La targeta', 'Abans de marxar, provo la targeta al lector de la porta. S’encén el llum verd. Demà es reuneix el consell.']
  ]
  const cabinet = [
    ['Les dues cues', 'A l’escola hi ha cua per recollir els diplomes i a l’oficina de treball per renovar la prestació. Una funcionària em diu que reconeix les mateixes cares.'],
    ['La taca', s.repairs ? 'Al bloc em porten factures de les obres anteriors. Aquest cop volen saber quan cobraran abans de començar.' : 'Al portal em fan tocar una altra vegada la paret. Aquesta vegada la taca arriba a l’interruptor.'],
    ['Abans del ple', 'Truco al Vapor per demanar que comprin aquí. En Bernat em pregunta si nosaltres podem garantir la comanda següent.'],
    ['Els marcs', 'El taller ja ha tallat els marcs. Un diputat em demana que reservi la primera entrega per al seu districte. No li he sabut dir que no de seguida.'],
    ['Dues factures', 'Una mare em porta la factura de l’escola del fill i el rebut del seu lloguer. A l’informe del mes compta com un jove emancipat.'],
    ['La pròrroga', 'Una aprenenta em pregunta si pot signar un lloguer d’un any amb quatre mesos de feina. Jo també tinc la renovació pendent.'],
    ['Preus de sortida', 'Dues ofertes per la mateixa feina. Em recomanen la més barata. La persona que ha perdut el concurs acaba de demanar un ajut.'],
    ['El viatge de tornada', 'Una treballadora em deixa dos bitllets de bus damunt la taula. «Quan calculeu què guanyo per hora, també hi compteu la tornada?»'],
    ['La fotografia', 'Gabinet ha trobat tres graduats que viuen de l’ofici. Volen fer-ne un vídeo. Demano la llista sencera. La roda de premsa és d’aquí a deu minuts.'],
    ['La lletra petita', 'Els socis em deixen anunciar l’obra avui si no dic que la partida caduca. Tinc el micròfon obert.'],
    ['Una invitació', 'El Vapor ens convida a veure la nova línia. Al mateix sobre hi ha una petició d’ajuts per formar la gent que n’haurà de sortir.'],
    ['Segon balanç', 'He preguntat quants contractes duren més que les obres. Em responen que hem finançat moltes jornades. Era jo qui deia això l’any passat.'],
    ['La fira', 'He de presentar el braç que talla portes. A primera fila hi ha els alumnes a qui vaig recomanar fusteria.'],
    ['El pis pilot', 'El sistema rebutja el pressupost perquè la paret no fa angle recte. Una veïna ha portat una fotografia i un escaire al ple.'],
    ['La clàusula', s.protection ? 'El conveni del Vapor no cobreix els autònoms. M’ho fa notar una dona que el va defensar des de la plaça.' : 'Els tallers volen saber si els protegirem. M’han portat una còpia del conveni que no va tirar endavant.'],
    ['La llista d’espera', 'He prioritzat els edificis amb més incidències registrades. Ara sé que al bloc fa setmanes que no funciona el terminal per registrar-les.'],
    ['La finestreta', 'La funcionària que em preparava els expedients fa cua davant la pantalla nova. M’havien dit que la traslladaven.'],
    ['Un altre diploma', 'Un professor de l’escola ara ofereix manteniment de robots. Abans d’autoritzar cap foto li demano quants tècnics ha contractat el fabricant.'],
    ['Noranta segons', 'La plataforma diu que ningú no està obligat a acceptar una guàrdia. Una treballadora em deixa mirar com desapareix l’oferta mentre m’ho explica.'],
    ['El formulari', 'He intentat demanar l’ajut amb la funcionària de la finestreta. Cap de les dues ha trobat on posar que els ingressos canvien cada setmana.'],
    ['Després de la xerrada', 'L’institut vol que recomani una formació per al curs vinent. Demano les dades d’inserció. Les més recents són de fa dos cursos.'],
    ['Els diumenges', 'Una autònoma ha sumat les hores que no factura. Un soci em diu que, si les comptem, haurem de refer el balanç.'],
    ['El traspàs', 'La funcionària m’ha enviat una llista de casos que la pantalla deixa fora. He imprès dues còpies. Una per a qui ocupi aquest despatx dilluns.'],
    ['L’última sessió', 'Al primer ple em van demanar quan començarien les obres. Avui, abans de parlar, busco entre el públic la dona que em va fer tocar la paret.']
  ]
  const [title, scene] = (role === 'Direcció' ? board : cabinet)[s.turn - 13]
  const stakes = role === 'Direcció' ? 'Benefici: ' + s.margin + ' M€. El consell n’exigeix 20.' :
    'Queden ' + s.funds + ' M€. ' + m.votes.filter(v => !v.approved).length + ' propostes rebutjades fins ara.'
  return { title, text: scene + '\n\n' + stakes }
}

// The company and the block never commission the same thing. Each list alternates carpentry and plumbing.
const vaporOrders = ['taules de reunions', 'lavabos', 'prestatgeries', 'fonts d’aigua', 'taquilles', 'escalfadors',
  'taulells modulars', 'circuits de refrigeració', 'mobles del menjador', 'bombes d’aigua', 'bancs dels vestidors', 'desguassos']
const blockOrders = ['portes', 'baixants', 'finestres', 'calderes', 'armaris', 'aixetes',
  'mobles modulars', 'canonades prefabricades', 'cuines', 'radiadors', 'persianes', 'dutxes']

function futureChoices(s, role = 'Laia') {
  let [title, text, label, , kind] = evenings[s.turn - 13]
  if (s.turn >= 19 && !s.madeSite) text = text.replace('La noia del web', 'La noia del taller que em va demanar el web')
  if (s.turn === 13 && s.relationships.minutes?.by === 'Laia' && !s.relationships.minutes.yes) {
    text = 'Des de la reunió del comitè parlem de factures i de poca cosa més. Avui en Pau m’ha enviat el fitxer del nostre joc. No hi ha cap missatge. A la pantalla, les dues bicicletes.'
  }
  if (s.turn === 18 && s.lives.pauBack) text = 'En Pau surt de suport amb el portàtil. Em diu que avui ja ha arreglat prou coses per als altres. «Fem volar les bicicletes?»'
  if (s.turn === 20 && s.undercut) text = 'Al bar corren dos pressupostos sense signatura. Un és el meu. Si porto les tarifes al ple, el company que en demanava 180 sabrà qui es va oferir per 140.'
  if (s.turn === 24 && s.lives.pauSecure) text = 'Al sopar en Pau diu que de moment se’n surt. Algú li pregunta si signaria una hipoteca. Talla el pa molt a poc a poc.'
  if (s.turn === 32 && !s.rain) text = 'Una nena del bloc vol provar el joc. En Pau li deixa la seva còpia. Em pregunta si s’hi pot jugar sense guanyar.'
  if (s.turn === 35 && !s.nights) label = 'Obrir per fi el projecte amb en Pau'
  const personal = [[label, kind], ['Sopar sense el mòbil · descansar', 'rest']]
  if (s.turn === 36) {
    const forecast = expireContract(s)
    const pay = monthlyPay(forecast, economy(forecast))
    text += '\n\nSense cap comanda nova, aquest mes em toquen ' + pay + ' €. ' +
      (pay < 1200 ? 'Em falten ' + (1200 - pay) + ' € per cobrir les despeses.' : 'Tinc les despeses cobertes.') +
      ' M’ofereixen 140 € per cobrir un torn. Just dissabte.'
    personal[1] = ['Cobrir el torn de dissabte · 140 €', 'work']
  }
  if (kind !== 'create') personal.push(['Dedicar el vespre al joc', 'create'])
  const wood = s.turn % 4 === 1 || s.turn % 4 === 2
  const field = wood ? 'furniture' : 'repairs'
  const trade = wood ? 'fusteria' : 'llauneria'
  const publicWorks = institution(s.turn) === 'Govern'
  const order = (publicWorks ? blockOrders : vaporOrders)[Math.floor((s.turn - 13) / 2)]
  const robot = s.turn >= 25
  const contract = publicWorks ? 'El bloc vol renovar ' + order + '. ' + (s.funds < 5 ? 'No hi ha prou pressupost per dur-ho a votació.' : 'Calen 51 vots. Les obres duren quatre mesos.') :
    'El Vapor renova ' + order + '. ' + (robot ? 'La línia robotitzada pot substituir vuit jornades de ' + trade + ' cada mes.' +
      (s.protection ? ' El conveni protegeix la plantilla del Vapor, no els tallers.' : '') : 'Comprar fora surt més barat. El contracte local duraria quatre mesos.')
  const policies = publicWorks
    ? [['Finançar el bloc · +5 jornades · −5 M€', 5], ['Reservar els diners', 0]]
    : [['Comprar al barri · +4 jornades · −2 M€', 4], [robot ? 'Automatitzar · −8 jornades · +6 M€' : 'Comprar fora · +3 M€', robot ? -8 : 0]]
  if (publicWorks && s.funds < 5) policies.splice(0, 2, ['Obres ajornades · sense pressupost', 0])
  const scene = role === 'Laia' ? { title, text } : contractVoice(s, role)
  if (role === 'Govern' && publicWorks && s.funds < 5) {
    scene.text += '\nNo puc portar aquesta obra al ple. Les peticions sense partida no compten com a vots perduts.'
  }
  return { ...scene, personal, field, trade, contract, policies, publicWorks, robot, order }
}

// A deferred job is not a lost vote.
const deferredWork = {
  portes: 'Han calçat la porta amb un diari. A la primera plana hi surto jo anunciant el pla d’obres.',
  baixants: 'La veïna ha tornat a apartar l’armari de la paret. Em pregunta si encara cal que guardi les factures.',
  finestres: 'El fuster truca pels marcs que ja té tallats. No tinc cap data per donar-li.',
  calderes: 'Al bloc fan torns per dutxar-se a casa dels veïns. Al formulari hi posa «servei disponible».',
  armaris: 'L’aprenenta em truca pel contracte. Li dic que no signi el lloguer comptant amb nosaltres.',
  aixetes: 'La comunitat paga la fuita al rebut de l’aigua. Al meu balanç, ajornar-la no costa res.',
  'mobles modulars': 'Em demanen si poden reaprofitar les taules de l’escola. Faig la trucada jo mateixa.',
  'canonades prefabricades': 'La dona del segon em pregunta on pot reclamar. El terminal no admet cap obra sense número de partida.',
  cuines: 'La funcionària em deixa una nota: «La família del tercer cuina al menjador amb un fogonet». Al sistema només hi cap «pendent».',
  radiadors: 'Un veí em porta dos rebuts de llum. Li surt més car escalfar una habitació que abans tot el pis.',
  persianes: 'L’autònoma em pregunta si pot facturar els tres cops que ha vingut a prendre mides. Avui torno a comptar els seus diumenges.',
  dutxes: 'La dona del portal em pregunta quan es podrà dutxar a casa. La data del pròxim ple sí que me la sé.'
}

function contractAftermath(role, c, delta, ballot, next, sector) {
  const short = sector.people - sector.living
  const order = c.order
  if (role === 'Govern') {
    if (ballot && !ballot.approved) return 'Núria · Em falten ' + (51 - ballot.votes) + ' vots. ' + deferredWork[order]
    if (c.publicWorks && !delta) return 'Núria · ' + (next.funds < 5 ? 'Sense partida, no hi ha votació. ' : 'He reservat els diners. ') + deferredWork[order]
    if (delta < 0) return 'Núria · ' + ({
      'taulells modulars': 'El vídeo de la fira acaba amb aplaudiments. El primer avís de cancel·lació ha arribat abans que s’acabessin.',
      'circuits de refrigeració': 'Els autònoms em porten els contractes. El Vapor hi figura com a client. No els ha de donar cap carta d’acomiadament.',
      'mobles del menjador': 'A l’oficina em demanen un acomiadament per obrir expedient. Quina carta pot portar algú que ha deixat de rebre trucades?',
      'bombes d’aigua': 'Al registre no hi ha cap baixa nova. A la plataforma hi ha vuit jornades menys per repartir.',
      'bancs dels vestidors': 'L’institut encara espera la meva recomanació. He ratllat la frase «un ofici per sempre».',
      desguassos: 'Afegeixo els instal·ladors a la llista de la funcionària. No caben al full del traspàs.'
    })[order]
    if (!delta) return 'Núria · La compra de ' + order + ' se’n va fora. Al registre no hi consta cap acomiadament. Eren encàrrecs, no nòmines.'
    return 'Núria · ' + (c.publicWorks ? 'He signat la partida de ' : 'En Bernat ha encarregat al barri la feina de ') + order +
      (short ? '. Encara hi ha ' + short + ' professionals de ' + c.trade + ' per sota del mínim.' :
        '. Avui tothom de l’ofici arriba al mínim. Marco quan s’acaba la comanda: d’aquí a quatre mesos.')
  }
  if (c.publicWorks) {
    if (delta) return 'Bernat · El bloc ja pot encarregar les obres de ' + order + '. El taller m’envia el calendari. La primera setmana buida és d’aquí a quatre mesos.'
    const cause = ballot ? 'No hi ha hagut prou vots.' : next.funds < 5 ? 'No hi ha partida.' : 'La conselleria ha reservat els diners.'
    return 'Bernat · ' + cause + ' El taller havia reservat dies per a les obres de ' + order + '. ' +
      (next.margin < 20 ? 'Ara m’ofereixen una rebaixa. Em sorprenc calculant si em salvaria el càrrec.' : 'Ara poden servir-nos abans. Per un moment me n’he alegrat.')
  }
  if (delta > 0) return 'Bernat · He signat la compra de ' + order + ' al barri. ' +
    (next.margin < 20 ? 'Em falten ' + (20 - next.margin) + ' M€ per arribar al mínim del consell.' : 'Conservo el marge que em demanen. El taller em pregunta per la renovació.')
  if (!delta) return 'Bernat · Comprem fora. A la carpeta de ' + order + ' hi escric «3 M€ d’estalvi». No hi adjunto el pressupost del barri.'
  return 'Bernat · ' + ({
    'taulells modulars': 'He aprovat la compra del braç. El vídeo de la prova ja corre per l’escola. Encara no he trucat al taller.',
    'circuits de refrigeració': 'El pressupost del taller incloïa les guàrdies. El del fabricant, no. M’he apuntat el telèfon d’urgències.',
    'mobles del menjador': 'La màquina ja té totes les mides del menjador. M’ha trucat qui les va prendre per saber quan torna. He deixat sonar el telèfon.',
    'bombes d’aigua': 'Ara depenem del fabricant fins i tot per canviar una vàlvula. Els sis milions, en canvi, els puc apuntar avui.',
    'bancs dels vestidors': 'A l’institut he dit que cal aprendre a adaptar-se. De tornada he signat la baixa de vuit jornades del taller que acull els alumnes.',
    desguassos: 'Última compra. Al resum del consell hi consten sis milions més i cap acomiadament. Els instal·ladors facturaven a part.'
  })[order]
}

function expireContract(s) {
  const active = s.contracts || []
  const next = { ...s, contracts: active.filter(job => job.until > s.turn) }
  for (const job of active) if (job.until === s.turn) next[job.field] -= job.days
  return next
}

// Unmet demand draws people out of the unemployment queue and into new workshops.
// The works that attracted them may end before their premises are paid for.
function welcomeNewcomers(s, next) {
  const arrivals = []
  next.shortage = {}
  for (const id of ['pipes', 'wood']) {
    const trade = economy(next)[id]
    const months = trade.orders >= trade.people + 10 ? (s.shortage?.[id] || 0) + 1 : 0
    const vacancy = streetPlan(s, id).shops.length < blocks[id].length
    const opens = months >= 3 && next.waiting >= 10 && vacancy
    if (opens) {
      next.waiting -= 10
      next[id] += 10
      arrivals.push(id)
    }
    next.shortage[id] = opens ? 0 : months
  }
  return arrivals
}

// The cooperative's 25 % supplement is renewed yearly, only while the company stays above its required profit.
const supplementCost = 12
const requiredProfit = 20

function renewSupplement(s, next) {
  if (!s.sharing || s.supplementEnded || ![18, 30].includes(s.turn)) return ''
  if (next.margin - supplementCost < requiredProfit) {
    next.supplementEnded = true
    return ' El Vapor deixa de pagar el complement del 25 %: el consell no accepta baixar dels 20 M€ de benefici. La cooperativa continua repartint les hores, però cada jornada val menys.'
  }
  next.margin -= supplementCost
  return ' El Vapor renova un any el complement del 25 % per 12 M€.'
}

function futureTurn(s, role, index, voting) {
  const c = futureChoices(s, role)
  const actor = institution(s.turn)
  const [label, kind] = c.personal[role === 'Laia' ? index : s.stress >= 80 ? 1 : 0]
  const pressure = kind === 'organise' && (!c.robot || s.turn === 33)
  const auto = c.publicWorks || pressure || (!c.robot && (s.sharing || s.protection)) ? 0 : 1
  const [policy, change] = c.policies[role === actor ? index : auto]
  const ballot = c.publicWorks && change ? vote(s, { campaign: kind === 'organise' }, { funds: s.funds - 5 }) : null
  if (ballot && !voting) return {
    next: s, pending: true, index, actor, headline: policy, line: c.contract,
    bill: role === 'Laia' ? 'Laia · ' + label + '. Encara no puc comptar amb les jornades del bloc.' :
      'Núria · He presentat la partida. Fins que no tinguem 51 vots, ningú no pot començar les obres.'
  }
  const delta = ballot && !ballot.approved ? 0 : change
  const next = expireContract(s)
  const endings = (s.contracts || []).filter(job => job.until === s.turn)
  next.turn++
  next[c.field] += delta
  if (delta > 0) next.contracts.push({ field: c.field, days: delta, until: s.turn + 4, order: c.order })
  if (s.turn === 14) next.madeSite = kind === 'work'
  if (s.turn === 22) next.rain = kind === 'create'
  if (s.turn === 19) next.undercut = kind === 'bid'
  if (s.turn === 36) next.keptSaturday = kind === 'create'
  if (c.publicWorks) next.funds -= delta
  else next.margin += delta > 0 ? -2 : c.robot ? 6 : 3
  const supplement = renewSupplement(s, next)
  const arrivals = welcomeNewcomers(s, next)
  const e = economy(next)
  const extra = ['work', 'bid'].includes(kind) ? 140 : 0
  next.pay = monthlyPay(next, e) + extra
  next.balance += next.pay - 1200
  const strain = { rest: -12, create: -6, work: 6, bid: 9, feed: 12, organise: 2 }
  next.stress = Math.min(100, Math.max(0, s.stress + strain[kind] + (next.pay < 1200 ? 8 : -2)))
  next.nights = (s.nights ?? Number(!!s.game)) + Number(kind === 'create')
  next.game = next.nights > 0
  next.lostTime = (s.lostTime || 0) + Number(kind === 'feed' || !!extra)
  rememberMonth(s, next, e, ballot)
  const [, , , outcome, planned] = evenings[s.turn - 13]
  const voice = s.turn === 36 && kind === 'work' ? 'Escric «dissabte no puc». En Pau respon amb una foto de les dues bicicletes. He cobrat 140 €.' :
    s.turn === 32 && kind === 'create' && !s.rain ? 'Ha deixat la bicicleta al revolt. Diu que espera l’amic.' :
    s.turn === 35 && kind === 'create' && !s.nights ? 'No l’hem acabat. Però l’hem obert. En Pau s’ha quedat fins a les dues.' :
    kind === planned ? outcome : kind === 'rest' ? (s.stress >= 75 ? 'El mòbil és al calaix. Encara el sento vibrar. Quan l’obro, no hi ha res.' : 'Aquest vespre el sopar encara era calent.') :
    'He obert el joc en comptes del correu. Avui he tingut una estona meva.'
  const t = c.field === 'repairs' ? e.pipes : e.wood
  const impact = c.trade + ' · ' + t.people + ' professionals per a ' + t.orders + ' jornades. ' +
    (t.people > t.living ? (t.people - t.living) + ' no arriben a 1.200 €.' : 'Tothom arriba a 1.200 €.')
  const headline = actor + ' · ' + (ballot && !ballot.approved ? 'Proposta rebutjada' : policy)
  const line = 'Encàrrec: ' + c.order + '. ' + (ballot ? ballot.votes + '/100 vots. ' : '') +
    (pressure && c.robot && delta > 0 ? 'Després de sentir la Laia a l’institut, en Bernat ha reservat aquesta comanda per als tallers. ' : '') +
    endings.map(job => 'S’acaba la feina (' + job.order + '): −' + job.days + ' jornades. ').join('') +
    (delta > 0 ? 'Entren ' + delta + ' jornades mensuals de ' + c.trade + ' durant quatre mesos.' :
      delta < 0 ? 'El robot assumeix vuit jornades mensuals de ' + c.trade + '. Ja no sortiran al tauler.' : 'No entra cap encàrrec nou.') +
    arrivals.map(id => ' Fa tres mesos que falten mans. Deu persones deixen la cua de l’atur i obren un taller de ' + (id === 'pipes' ? 'llauneria' : 'fusteria') + '.').join('') + supplement +
    '\n\n' + (role === 'Laia' ? 'Laia · ' + voice : contractAftermath(role, c, delta, ballot, next, t))
  const bill = 'Laia · Ingressos ' + next.pay + ' € − 1.200 € · Estrès ' + next.stress + '% · ' + next.nights + ' vespres de joc'
  const base = monthlyPay(s, economy(s))
  const pay = next.pay - extra
  const orderEffect = delta ? effectOnLaia({ ...s, pay: base, repairs: 0, furniture: 0 },
    { ...next, pay, repairs: 0, furniture: 0, [c.field]: delta }) : ''
  const personalEcho = pay !== base ? 'Sense comptar els extres, passo de ' + base + ' a ' + pay + ' €.' +
    (pay < 1200 ? ' Em falten ' + (1200 - pay) + ' € per cobrir el mes només amb l’ofici.' : ' Encara cobreixo el mes.') :
    s.turn === 20 && s.undercut ? (kind === 'organise' ? 'L’antic company ha reconegut el meu pressupost. Avui ha deixat passar l’ascensor.' : 'Guardo el pressupost a la butxaca. Quan el veig al replà, agafo les escales.') :
    s.turn === 25 && delta < 0 && kind === 'feed' ? 'Fa dos anys vaig ser jo qui va fer la demostració. Avui m’ha tocat seure a la primera fila.' :
    next.balance < 0 ? 'Dec ' + -next.balance + ' €. ' + (next.pay < 1200 ? 'Aquest mes el deute encara creix.' : 'Avui no he hagut de demanar més diners.') :
    next.pay < 1200 ? 'Aquest mes he tret ' + (1200 - next.pay) + ' € dels estalvis.' :
    extra ? 'Sense el vespre extra hauria cobrat ' + pay + ' €.' : orderEffect
  const echo = [role !== 'Laia' && extra ? 'Laia · ' + label + '. ' + voice : '',
    personalEcho ? 'Laia · ' + personalEcho : ''].filter(Boolean).join('\n')
  next.history = [...s.history, [c.title, headline, 'Laia · ' + label, line, bill, impact, ballot?.reason].filter(Boolean).join('\n')]
  return { next, actor, headline, line, echo, bill, impact, voting }
}
