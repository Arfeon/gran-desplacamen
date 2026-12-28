const roles = ['Laia', 'Direcció', 'Govern']
const institution = turn => roles[turn % 2 ? 1 : 2]

function personalChoice(s) {
  const working = s.job === 'factory'
  const turns = [
    [tr('23.47 · Una última notícia'), tr('Soc la Laia. Programo les màquines del Vapor. En Pau, el meu veí, hi tramita comandes. Fa sis mesos que ensenya a un assistent d’IA com resol les incidències. Avui, per primer cop, ha acabat abans de dinar. Demà li diran si encara el necessiten.\n\nAl mòbil, un noi ven un curs per 180 €: «Aprèn a crear el teu propi assistent abans que et substitueixin».'),
      [tr('Mirar la primera lliçó gratuïta'), { feed: true, strain: 9 }], [tr('Deixar el mòbil i sopar amb en Pau'), { strain: -4 }]],
    [tr('«A nosaltres no ens tocarà»'), (s.feed ? tr('He dormit quatre hores. El noi del vídeo només ensenya alumnes que facturen milers d’euros.') : tr('L’anunci d’ahir torna a sortir al grup de la fàbrica.')) + tr(' A la feina em diuen que estigui tranquil·la. En Pau deia el mateix.\n\nEl trobo al portal recollint signatures. Fa mesos que tenim humitats. Si el Govern paga els baixants, l’escola d’oficis podrà enviar-hi els primers vint llauners que es graduen.'),
      [tr('Comprar el curs d’IA · 180 €'), { training: true, cost: 180, strain: 8 }], [tr('Ajudar en Pau a recollir signatures'), { petition: true, strain: -5 }]],
    [tr('La demostració'), tr('A les oficines han estalviat sous. Ara el consell vol fer el mateix a la fàbrica. El programa que he escrit ens estalvia tres hores de feina al dia, però de vegades atura la línia per error.\n\nVull que en Bernat vegi com n’estic, d’orgullosa. També sé quina prova falla. A la primera fila hi ha els dinou companys del meu equip.'),
      [tr('Ensenyar només la prova que surt bé'), { demo: true, strain: 6 }], [tr('Documentar les fallades amb la plantilla'), { report: true, strain: 3 }]],
    [tr('El telèfon de secretaria'), tr('Pau · «Recordes els nois dels baixants? He trucat a la seva escola. Hi ha deu places de cada ofici. Diuen que el ple pot canviar el repartiment. Cal fer la preinscripció abans de saber-ho. Demà hi vaig. Vens?»\n\n') +
      (working ? tr('Jo encara tinc feina. L’acompanyo a fer la preinscripció. Em pregunta què triaria jo.') :
        tr('Des que em van fer fora he enviat vint currículums. Cap resposta. A la cua de matrícula reconec mitja línia de muntatge. Jo també porto el DNI.')),
      [working ? tr('Recomanar-li llauneria') : tr('Preinscriure’m a llauneria'), { wish: 'pipes', strain: 4 }],
      [working ? tr('Recomanar-li fusteria') : tr('Preinscriure’m a fusteria'), { wish: 'wood', strain: 4 }]],
    [tr('El primer encàrrec'), (working ? tr('En Pau ha trobat un lot d’eines i una cooperativa on les lloguen. Em proposa avançar-li els diners. Faig números abans de contestar.') : tr('Per acabar el curs necessito eines. He de pagar-les abans de cobrar la primera factura.')) + tr(' Els tallers esperen una comanda de taules per a les oficines del Vapor. Si compren aquí, hi haurà vint jornades de fusteria.\n\nA la nau vella, al pati de la fàbrica, la cooperativa deixa compartir eines i penja les ofertes en un tauler.'),
      [tr('Compartir eines amb la cooperativa · 90 €'), { member: true, cost: 90, strain: -4 }], [tr('Comprar el lot · 240 €'), { cost: 240, strain: 7 }]],
    [tr('La primera oferta'), (working ? tr('En Pau m’envia una foto del tauler de la nau.') : tr('Torno a la nau amb el diploma a la motxilla.')) + tr(' Una jornada a meitat de preu. Nou noms apuntats.\n\nLa cooperativa vol repartir les hores i que les empreses hi afegeixin un 25 %. Per defensar-ho al ple ens demanen que fem públiques les tarifes.'),
      [tr('Portar les tarifes al ple'), { campaign: true, strain: 3 }], [tr('Sortir del grup per avui'), { strain: -6 }]],
    [tr('Les claus de la nau'), (s.sharing ? tr('Ara la cooperativa reparteix els encàrrecs al tauler de la nau.') : tr('Sense acord per repartir les hores, el tauler de la nau és on anem a buscar les feines que sobren.')) + tr(' La direcció vol tancar el pati per vigilar la maquinària. Els veïns hi proposen un taller que donaria dotze jornades de llauneria.\n\nEspero la notícia amb el joc que programava per gust obert en una finestra i els vídeos d’IA a l’altra.'),
      [tr('Tancar els vídeos i acabar un nivell'), { game: true, strain: -12 }], [tr('Mirar què aprenen els altres'), { feed: true, strain: 9 }]],
    [tr('La convocatòria'), (s.privateGate ? tr('L’assemblea s’ha traslladat a la vorera. Des de fora veiem el tauler rere la reixa.') : tr('Al taller nou, els de la fàbrica ens ensenyen els plànols de la segona línia automàtica.')) + tr(' Hi ha trenta llocs en joc. El sindicat em demana que expliqui què va passar el dia de la demostració per aconseguir un conveni abans que el consell voti.'),
      [tr('Anar al piquet · 50 €'), { strike: true, cost: 50, strain: 5 }], [tr('Quedar-me a casa'), { strain: -3 }]],
    [tr('El missatge de veu'), (s.protection ? tr('El conveni protegeix la plantilla. La Marta, del torn de tarda, vol aprendre un ofici per si el pròxim cop no hi ha acord.') : tr('Sense conveni, la Marta, del torn de tarda, no sap si demà podrà tornar a entrar.')) + tr(' «Laia, això de l’escola funciona?» Em demana permís per posar la resposta a la reunió del consell.'),
      [tr('Explicar-li les tarifes reals'), { honest: true, strain: -3 }], [tr('Dir-li que segur que anirà bé'), { strain: 6 }]],
    [tr('La llibreta'), (s.lateCuts ? tr('Des dels acomiadaments, els veïns ajornen les reformes.') : tr('La Marta conserva el sou, però al bloc encara hi ha famílies que no poden pagar les obres.')) + tr(' El bloc ha enviat al ple els pressupostos que han quedat al calaix. Hi ha diners per a 25 jornades: canonades o finestres.'),
      [tr('Reclamar els baixants'), { demand: 'pipes', strain: 2 }], [tr('Reclamar les finestres'), { demand: 'wood', strain: 2 }]],
    [tr('Tornar a començar'), tr('Recursos humans ha obert una borsa de treball. No la passo al grup. Primer vull saber quants ens hi presentem. L’assistent no resol totes les incidències. Busquen candidats per a deu places de suport a les oficines que el consell encara no ha aprovat. Em demanen cinc anys d’experiència amb una eina que no existia fa un any.'),
      [tr('Passar la nit refent el currículum'), { applied: true, strain: 10 }], [tr('Tancar el formulari i sortir a caminar'), { strain: -8 }]],
    [tr('Diumenge al vespre'), tr('El Govern estudia finançar deu jornades d’obres al bloc. Mentre esperem la llista, torna a aparèixer el noi del primer vídeo. Ara ven un curs per automatitzar els pressupostos dels tallers.'),
      [tr('Silenciar el canal i trucar a en Pau'), { disconnect: true, strain: -9 }], [tr('Obrir el vídeo per si de cas'), { strain: 8 }]]
  ]
  return turns[s.turn - 1]
}

// The other actors respond to evidence and pressure, not to the selected viewpoint.
function automaticPolicy(s, person) {
  const e = economy(s)
  const choices = [
    0, person.petition ? 0 : 1, person.report && s.repairs ? 1 : 0,
    s.repairs && person.wish === 'pipes' ? 0 : 1, s.report ? 1 : 0,
    s.member && person.campaign ? 1 : 0, s.sharing ? 1 : 0,
    person.strike && (s.member || s.report) ? 1 : 0,
    s.protection || !person.honest ? 0 : 1, person.demand === 'wood' ? 1 : 0,
    s.relationships.jointCase || (person.applied && s.report) ? 1 : 0, e.pipes.hours <= e.wood.hours ? 0 : 1
  ]
  return choices[s.turn - 1]
}

function automaticWorker(s) {
  return [0, 1, s.repairs ? 1 : 0, 0, s.factory < 100 ? 0 : 1, 0,
    s.stress > 55 ? 0 : 1, s.privateGate ? 0 : 1, 0, s.job === 'wood' ? 1 : 0, 0, 0][s.turn - 1]
}

function vote(s, person, proposal) {
  const cost = s.funds - (proposal.funds ?? s.funds)
  const opposition = (s.margin >= 50 ? 3 : 1) + (proposal.sharing || proposal.protection ? 3 : 0)
  const support = (person.petition || s.petition ? 2 : 0) + (person.strike || s.strike ? 4 : 0) +
    (s.member ? 2 : 0) + (person.campaign || s.campaign ? 2 : 0) + (economy(s).tension >= 60 ? 2 : 0)
  const trainingBloc = proposal.course && cost === 30 ? 2 : 0
  const neighbours = s.turn === 8 && s.lives.organised ? 2 : 0
  const ledger = s.turn === 6 && s.relationships.ledger?.yes ? 2 : 0
  const votes = Math.min(61, 51 + support + trainingBloc + neighbours + ledger - opposition - (cost >= 20 ? 2 : 0))
  const reason = tr('Govern: 46 escons. Dels 15 indecisos, ') + (votes - 46) + tr(' hi voten a favor. ') +
    tr('Pressió patronal −') + opposition + tr(' · mobilització +') + support +
    (trainingBloc ? tr(' · pacte per la formació +2') : '') + (neighbours ? tr(' · grup d’en Pau +2') : '') +
    (ledger ? tr(' · llibreta de la Marta +2') : '') + (cost >= 20 ? tr(' · reticències pel cost −2') : '') + '.'
  return { approved: votes >= 51, reason, votes }
}

function places(course) {
  return course.pipes + tr(' de llauneria i ') + course.wood + tr(' de fusteria')
}

function resolveTurn(s, role, index, voting = false) {
  const [chapter, , ...responses] = personalChoice(s)
  const [reply, person] = responses[role === 'Laia' ? index : automaticWorker(s)]
  const actor = institution(s.turn)
  const [, , ...options] = decisions({ ...s, ...person })
  let policy = options[role === actor ? index : automaticPolicy(s, person)]
  const proposal = policy[1]
  let verdict = ''
  let tally = ''
  let ballot = null
  if (actor === 'Govern' && Object.keys(policy[1]).length) {
    const result = vote(s, person, policy[1])
    if (!voting) return {
      next: s, pending: true, index, actor, headline: tr('Proposta · ') + policy[0],
      line: proposal.course
        ? tr('L’escola té 10 places de llauneria i 10 de fusteria. El Govern demana ') + (s.funds - proposal.funds) + tr(' M€ per oferir-ne ') + places(proposal.course) + tr('. Són places de formació, no contractes. Fins que no votin, no sabrem si hi ha lloc a ') + (person.wish === 'wood' ? tr('fusteria.') : tr('llauneria.'))
        : tr('La comissió ajorna el vot fins al mes següent. Calen 51 de 100 escons. El Govern en té 46. La patronal negocia amb els partits frontissa.'),
      bill: tr('Encara no s’ha aplicat res. ') + s.waiting + tr(' persones continuen a l’atur.')
    }
    tally = result.reason
    ballot = result
    verdict = (result.approved ? tr('Aprovada') : tr('Rebutjada')) + tr(' amb ') + result.votes + tr(' vots de 100. ')
    if (proposal.course) {
      verdict += tr('El Govern proposava destinar ') + (s.funds - proposal.funds) + tr(' M€ a places de formació: ') + places(proposal.course) + '. ' +
        (result.approved ? tr('L’escola confirma aquestes places.') : tr('Calia arribar a 51 vots. Sense el finançament, l’escola manté les 20 places de sempre: 10 de cada ofici.'))
    } else if (!result.approved) {
      verdict += tr('No tira endavant la proposta: ') + policy[0] + '.'
    }
    if (!result.approved) {
      // The school retains its existing twenty places even without an expansion.
      policy = s.turn === 4 ? [tr('Pla ordinari · 20 places'), { course: { pipes: 10, wood: 10, due: 6 }, waiting: s.waiting - 20 }] :
        [tr('Sense acord'), {}]
    }
  }
  const next = advance(s, chapter, policy)
  next.relationships = { ...s.relationships }
  Object.assign(next, person)
  startWorks(s, next)
  if (s.turn === 9) next.lateCuts = next.factory < s.factory
  if (s.turn === 11) next.rehired = next.office > s.office
  if (s.turn === 3 && next.factory < s.factory) next.job = 'waiting'
  if (s.turn === 4) {
    next.placements = Math.min(next.course.pipes, next.course.wood ? 10 : 20)
    next.trade = next.course[person.wish] ? person.wish : next.course.pipes ? 'pipes' : 'wood'
    if (s.job === 'waiting') next.job = 'course'
  }
  if (s.job === 'course' && !next.course) next.job = s.trade
  if (s.turn === 9 && next.factory < s.factory && s.job === 'factory') next.job = 'waiting'
  if (s.turn === 11 && next.office > s.office && person.applied && s.job === 'waiting') next.job = 'office'
  const e = economy(next)
  next.pay = monthlyPay(next, e)
  next.balance = s.balance + next.pay - 1200 - (person.cost || 0)
  next.stress = Math.max(0, Math.min(100, s.stress + person.strain + (next.pay < 1200 ? 8 : -2)))
  const news = reaction(s, next, e)
  const echo = [rememberMonth(s, next, e, ballot), initiative(s.turn, next, role)].filter(Boolean).join('\n\n')
  const headline = tr(actor) + ' · ' + policy[0]
  const opening = role === 'Laia' ? '' : firstYearReaction(s, next, role, ballot) + '\n\nLaia · '
  const line = (verdict ? verdict + '\n\n' : '') + opening + news
  const bill = tr('Laia · Ingressos ') + next.pay + tr(' € − 1.200 € de despeses') + (person.cost ? tr(' − ') + person.cost + tr(' € extra') : '') +
    tr(' · Estrès ') + (next.stress >= s.stress ? '+' : '') + (next.stress - s.stress)
  const gain = next.margin - s.margin
  const impact = (gain ? tr('Resultat empresarial ') + (gain > 0 ? '+' : '') + gain + tr(' M€. ') : '') + worksNotice(s, next) + displacement(next, e)
  next.history[s.turn - 1] = chapter + '\n' + headline + '\nLaia · ' + reply + '\n' + line + '\n' + echo + (tally ? '\n' + tally : '') + '\n' + bill + '\n' + impact
  return { next, headline, line, echo, bill, actor, impact, voting }
}

// Part of each first-year commission is building work that ends after a year; the rest is maintenance.
const temporaryShare = .4
const firstYearWorks = {
  2: { repairs: 'baixants del bloc' }, 5: { furniture: 'taules del Vapor' }, 9: { furniture: 'reforma del taller de la fàbrica' },
  10: { repairs: 'canonades dels pisos públics', furniture: 'finestres dels pisos públics' },
  12: { repairs: 'brigada de llauneria', furniture: 'brigada de fusteria' }
}

function startWorks(s, next) {
  for (const [field, order] of Object.entries(firstYearWorks[s.turn] || {})) {
    const days = Math.round((next[field] - s[field]) * temporaryShare)
    if (days > 0) next.contracts = [...(next.contracts || []), { field, days, until: s.turn + 12, order }]
  }
}

function monthlyPay(s, e) {
  const trade = e[s.job]
  if (!trade) return ['factory', 'office'].includes(s.job) ? 1500 : 675
  // Odd jobs still bring in a little when a new workshop has no regular orders.
  const ratio = s.sharing ? trade.income : Math.max(.3, 1 - (trade.people - trade.living) / 20)
  return Math.round(1500 * ratio)
}

// Says how a new order reaches Laia's own work, including when it does not.
function effectOnLaia(s, n) {
  const trades = { pipes: ['llaunera', 'llauners', n.repairs > s.repairs], wood: ['fustera', 'fusters', n.furniture > s.furniture] }
  const pay = n.pay > s.pay ? tr('passo de cobrar ') + s.pay + tr(' € a ') + n.pay + tr(' €.') :
    n.pay < s.pay ? tr('aquest mes cobro ') + n.pay + tr(' €.') : tr('continuo cobrant ') + n.pay + tr(' €.')
  if (!trades[n.job]) return ({
    factory: tr('Jo segueixo de programadora a la fàbrica: '), office: tr('Jo treballo a suport tècnic: '),
    waiting: tr('Jo segueixo a l’atur: '), course: tr('Jo segueixo estudiant: ')
  })[n.job] + pay
  const [name, , ownOrder] = trades[n.job]
  const [, others, otherOrder] = trades[n.job === 'pipes' ? 'wood' : 'pipes']
  if (ownOrder) return tr('Soc ') + tr(name) + tr(' i l’encàrrec és del meu ofici') +
    (n.pay > s.pay ? ': ' : n.pay >= 1500 ? tr(', però ja tenia el mes ple: ') : tr(', però encara som massa gent per a tan poca feina: ')) + pay
  return tr('Jo soc ') + tr(name) + (otherOrder ? tr(' i aquest encàrrec és per als ') + tr(others) : '') + ': ' + pay
}

function worksNotice(s, next) {
  const started = (next.contracts || []).filter(job => job.until === s.turn + 12)
  return started.map(job => job.days + tr(' de les jornades noves són d’obra i s’acaben el mes ') + job.until + tr('. La resta queda com a manteniment. ')).join('')
}

function displacement(s, e) {
  const returned = s.turn > 11 && s.rehired ? 10 : 0
  const dismissed = 200 - s.office - s.factory + returned
  if (!dismissed) return tr('Encara no hi ha acomiadaments.')
  const students = s.turn === 5 ? 20 : 0
  const graduates = dismissed - returned - students - s.waiting
  const stable = Math.min(graduateJobs(e, s), graduates)
  const longTerm = s.turn >= 8 ? Math.max(0, s.waiting - (s.turn > 9 && s.lateCuts ? 30 : 0)) : 0
  const distress = Math.round((s.waiting + graduates - stable) / 5 + longTerm / 5 + students / 10)
  return dismissed + tr(' acomiadaments acumulats: ') + (returned + stable) + tr(' amb nova feina suficient, ') +
    students + tr(' estudiant, ') + (graduates - stable) + tr(' amb ofici però sense prou ingressos i ') + s.waiting +
    tr(' a l’atur (') + longTerm + tr(' de llarga durada).\n') + distress + tr(' manifesten malestar intens. Estimació fictícia, no un diagnòstic.')
}

function graduateJobs(e, s) {
  if (s.placements === undefined) return 0
  return Math.min(s.placements, Math.max(0, e.pipes.living - 100)) +
    Math.min(20 - s.placements, Math.max(0, e.wood.living - 50))
}

function firstYearReaction(s, n, role, ballot) {
  if (role === 'Govern' && ballot && !ballot.approved) {
    return tr('Núria · Em falten ') + (51 - ballot.votes) + tr(' vots. ') + ({
      2: tr('Torno al portal. Ja han apartat els mobles de la paret.'),
      4: tr('Truco a secretaria abans que obrin la matrícula. La cua ja dona la volta al carrer.'),
      6: tr('La cooperativa s’assabenta del resultat mentre reparteix les feines de demà.'),
      8: tr('Demano una altra reunió. Em responen que el consell del Vapor ja té hora.'),
      10: tr('Hauré de tornar els dos pressupostos sense signar.'),
      12: tr('A la plaça encara esperen que els digui quin ofici ha guanyat.')
    })[s.turn]
  }
  const board = [
    n.waiting === 40 ? tr('He deixat el bolígraf a la taula. Personal me’l torna: falta signar el segon full.') : tr('He salvat vint nòmines. He encarregat a personal que triï quines vint.'),
    n.repairs ? tr('Els veïns tenen obra. A la reunió ja en diuen recol·locacions. Són deu jornades.') : tr('Les obres no han sortit. Trec la fotografia del bloc de la presentació als inversors.'),
    n.job === 'waiting' ? tr('La Laia m’ha demanat una còpia del programa per ensenyar-la a les entrevistes. El contracte diu que és nostre.') : tr('Hem comprat temps per a l’equip. Em toca explicar al consell per què val cinc milions.'),
    tr('Em demanen si contractaré els alumnes quan surtin. Jo només havia ofert una visita.'),
    n.furniture ? tr('El fuster pregunta si pot comptar amb nosaltres l’any vinent. Només he signat les taules.') : tr('Al taller li he escrit que hem triat una altra oferta. He tret la frase «gràcies pel temps dedicat».'),
    n.sharing ? tr('A la pròxima factura també haurem de pagar les hores que no vèiem.') : tr('El proveïdor habitual manté els clients. L’aprenenta continuarà esperant una baixa.'),
    n.privateGate ? tr('El primer matí he hagut de sortir a obrir al repartidor.') : tr('El primer matí he trobat el meu nom al torn de claus.'),
    n.protection ? tr('He de tornar el pla industrial al consell. La llista d’acomiadaments ja no serveix.') : tr('Tinc les mans lliures. Era el que havia demanat. Ara no sé què dir a la Marta.'),
    n.lateCuts ? tr('La Marta em deixa la targeta a recepció. No em pregunta per les finestres.') : tr('La Marta conserva el torn. Al consell volen saber què farem amb el temps que sobra.'),
    tr('Els contractes públics es decideixen al ple. Les trucades dels proveïdors continuen arribant aquí.'),
    n.rehired ? tr('He autoritzat deu tornades. Em pregunten si els comptarem l’antiguitat.') : tr('Hem pagat la prima. Demà em toca atendre una reclamació que abans no arribava al meu despatx.'),
    tr('Tanco el primer exercici amb ') + n.margin + tr(' M€. El consell em demana una altra previsió.')
  ]
  const cabinet = [
    tr('Truco a la ràdio per rectificar la xifra. Ja han acabat el programa.'),
    n.repairs ? tr('He signat deu jornades. A la porta em pregunten quines deu persones començaran.') : tr('Reservo els diners per al pròxim ple. La taca no esperarà.'),
    n.job === 'waiting' ? tr('La sol·licitud de prestació de la programadora m’arriba abans que l’informe del Vapor.') : tr('La reducció de jornada ha arribat abans que la nostra proposta. Aquesta vegada me n’alegro.'),
    tr('Hem finançat cadires. A secretaria ja em demanen la data de la primera entrevista de feina.'),
    n.furniture ? tr('Puc anunciar una comanda. Em nego a multiplicar-la per tots els mesos de l’any.') : tr('L’escola em pregunta si mantenim la foto. Dic que sí. Ja havíem convocat la premsa.'),
    n.sharing ? tr('La primera trucada és d’un veterà que vol saber quantes hores perdrà.') : tr('Hem deixat el repartiment com estava. Els socis em donen les gràcies per no forçar una votació.'),
    n.privateGate ? tr('El permís del pati ja no serveix. Demano que no multin l’assemblea a la vorera.') : tr('El taller obre sense esperar el nostre permís per a la plaça.'),
    n.protection ? tr('He trucat a la Marta. El primer que em pregunta és quant durarà.') : tr('He decidit no portar el conveni a votació. No puc dir que m’hagin faltat vots.'),
    n.lateCuts ? tr('Tinc trenta expedients nous. Per reforçar l’oficina necessito una altra votació.') : tr('No hi haurà expedients nous del torn de tarda. Els anteriors continuen oberts.'),
    n.repairs > s.repairs ? tr('He de trucar a les famílies que esperaven finestres.') : tr('He de trucar a les famílies que esperaven els baixants.'),
    n.rehired ? tr('El Vapor m’envia una nota conjunta per anunciar els deu contractes. Els noms encara no hi són.') : tr('La reunió s’acaba sense places. Ningú del consell es queda a parlar amb la premsa.'),
    tr('Deu jornades més. A la sortida em demanen quantes en quedaran al gener.')
  ]
  return speakers[role] + ' · ' + (role === 'Direcció' ? board : cabinet)[s.turn - 1]
}

function reaction(s, n, e) {
  const job = tr(n.trade === 'wood' ? 'fusteria' : 'llauneria')
  const t = e[n.trade]
  switch (s.turn) {
    case 1: return (n.feed ? tr('Tanco el vídeo a les dues. Al matí em desperta un missatge d’en Pau.') : tr('Al sopar, en Pau em diu que ningú més sap resoldre les reclamacions. L’endemà em truca des del carrer.')) +
      tr(' «Han desactivat la targeta.» L’assistent ja tramita les comandes. Han acomiadat ') + n.waiting + tr(' persones, en Pau entre elles. Jo encara entro per la mateixa porta.')
    case 2: return (n.training ? tr('Pago els 180 €. El curs repeteix el vídeo gratuït. A baix, en Pau entrega les signatures sense mi.') : tr('Mentre recollim signatures, en Pau em confessa que fa setmanes que no dorm.')) +
      (n.repairs ? tr(' El Govern encarrega deu jornades per arreglar els baixants.') : tr(' El bloc es queda sense els diners per als baixants.')) +
      tr(' Dels 20 que surten de l’escola, ') + (e.pipes.living - 80) + tr(' tenen prou feina. En Pau guarda el telèfon de secretaria.')
    case 3: return (n.report ? tr('Deixo l’informe d’errors sobre la taula.') : tr('La prova surt perfecta. En Bernat multiplica les hores estalviades pel nostre sou.')) +
      (n.factory < 100 ? tr(' Em fan fora amb dinou companys. El meu nom encara apareix als crèdits de l’eina. A la porta, la targeta ja no funciona. Ara entenc la trucada d’en Pau.') :
        tr(' Ens redueixen la jornada sense tocar el sou. En Pau m’espera a la sortida amb un fullet de l’escola.'))
    case 4: return (n.wish !== n.trade ? tr('L’ofici que havíem demanat s’ha quedat sense places. ') : '') +
      (n.job === 'course' ? tr('M’han donat una de les ') : tr('En Pau ha aconseguit una de les ')) + n.course[n.trade] + tr(' places de ') + job + '. ' +
      tr('Quan acabi el curs hi haurà ') + (t.people + n.course[n.trade]) + tr(' professionals per a les ') + t.orders + tr(' jornades que hi ha avui. «I les eines, qui les paga?», em pregunta en Pau.')
    case 5: return (n.member ? tr('Recollim les eines compartides a la nau.') : tr('Surto de la botiga amb 240 € menys.')) +
      (n.furniture ? tr(' El Vapor encarrega les taules al barri: vint jornades més de fusteria.') : tr(' Les taules arriben en un camió de fora. Els fusters perden l’encàrrec que esperaven.')) +
      tr(' En començar el mes 6 es gradua la segona promoció. A ') + job + tr(' hi ha ') + t.people + tr(' professionals per a ') + t.orders + tr(' jornades. ') +
      (n.job === 'factory' ? tr('Jo continuo a la fàbrica. En Pau em pregunta on ha de deixar el currículum.') : tr('Ara soc ') + tr(n.job === 'wood' ? 'fustera' : 'llaunera') + tr('. Ja no cobro la prestació: aquest mes facturo ') + n.pay + tr(' €.'))
    case 6: return (n.campaign ? tr('Llegeixo les tarifes al ple.') : tr('La cooperativa presenta les tarifes sense mi.')) +
      (n.sharing ? tr(' A partir d’ara es reparteixen les hores amb un complement del 25 %.') : tr(' Els veterans conserven els clients. A la resta ens queda el tauler de la nau.')) +
      tr(' A ') + job + ', ' + t.living + tr(' de ') + t.people + tr(' professionals arriben al mínim. ') + effectOnLaia(s, n) + tr(' A la porta de la nau hi ha un avís: el Vapor vol recuperar el pati.')
    case 7: return (n.game ? tr('En Pau em torna una captura del nivell que he acabat. A sota hi ha la foto de la nau.') : tr('Després de dues hores de vídeos, obro la foto que m’ha enviat en Pau.')) +
      (n.privateGate ? tr(' Una reixa talla el pas al pati del Vapor. La direcció ha gastat 3 M€ en vigilància. Ja no podem consultar el tauler i les 12 jornades de llauneria del taller es queden en un projecte. Demà ens trobarem al carrer.') :
        tr(' El Vapor obre el taller al pati. Conservem el tauler i els llauners guanyen 12 jornades. Hi quedem demà amb la plantilla.')) +
      ' ' + effectOnLaia(s, n)
    case 8: return (n.strike ? tr('Explico a l’assemblea què va passar amb el meu equip.') : tr('Segueixo la vaga per la ràdio.')) +
      (n.protection ? tr(' El conveni protegeix trenta llocs. La Marta em truca des del vestidor: «Demà hi tornem». ') :
        tr(' No hi ha conveni. Demà el consell pot suprimir trenta llocs. La Marta, del torn de tarda, em pregunta pel curs.'))
    case 9: return (n.honest ? tr('La Marta fa escoltar al consell el que cobren els nous professionals.') : tr('La Marta els diu que confiem en la reconversió.')) +
      (n.factory < s.factory ? (s.job === 'factory' ? tr(' Aquest cop em toca a mi. Soc una de les trenta persones acomiadades. Passo a cobrar la prestació.') : tr(' Trenta acomiadaments més. Al bloc ja ajornen les reformes.')) :
        n.furniture > s.furniture ? tr(' Conserven la plantilla i encarreguen quinze jornades als fusters per reformar el taller.') : tr(' El conveni aguanta. Els accionistes es reparteixen l’estalvi.')) +
      (s.job === 'factory' && n.job !== 'factory' ? '' : ' ' + effectOnLaia(s, n))
    case 10: return (n.funds === s.funds ? tr('Els dos pressupostos tornen al calaix.') : (n.repairs > s.repairs ? tr('Els llauners') : tr('Els fusters')) + tr(' reben vint-i-cinc jornades.')) +
      ' ' + effectOnLaia(s, n) + tr(' Al vespre arriba un correu del Vapor. Assumpte: «Borsa de suport». Potser busquen gent per a les oficines.')
    case 11: return n.job === 'factory' ? (n.office > s.office ? tr('Obren deu llocs de suport. Jo continuo a la línia.') : tr('No obren cap plaça de suport. Jo continuo a la línia.')) +
      (n.applied ? tr(' Havia enviat el currículum per tenir una sortida si el pròxim cop em toca a mi.') : tr(' Aquesta nit no he mirat més ofertes.')) :
      n.job === 'office' ? tr('He tornat a entrar amb una targeta nova. La primera tasca és documentar com faig la feina.') :
      (n.office > s.office ? tr('Deu persones recuperen la feina. Jo no soc a la llista.') : tr('No han obert cap plaça. Els diners van als accionistes.')) +
      (n.applied ? tr(' Al portal, al costat del meu currículum, encara hi diu «pendent de lectura».') : tr(' M’he estalviat una altra nit en blanc.')) +
      ' ' + effectOnLaia(s, n)
    case 12: return (n.funds === s.funds ? tr('El bloc es queda sense brigada.') : tr('Les deu jornades de la brigada són per als ') + (n.repairs > s.repairs ? tr('llauners.') : tr('fusters.'))) + ' ' + effectOnLaia(s, n) + ' ' + (n.disconnect ? tr('En Pau contesta. Feia mesos que no parlàvem de res que no fos feina.') : tr('El vídeo comença amb la mateixa frase de fa un any. Aquesta vegada me la sé de memòria.')) +
      (n.pay >= 1200 ? tr(' Puc pagar el lloguer. Encara em costa fer plans.') : tr(' Torno a treure la calculadora. Em falten ') + (1200 - n.pay) + tr(' € aquest mes.'))
  }
}
