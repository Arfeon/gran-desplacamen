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
  ['La llibreta dels preus', 'Al bar corren dos pressupostos per la mateixa feina. Algú ha hagut de treure’n les hores de desplaçament per guanyar-la.', 'Dur les tarifes al ple', 'La Núria les llegeix en veu alta. Per primer cop hi compten el trajecte.', 'organise'],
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
  ['La reunió de pares', 'A l’institut demanen voluntaris per explicar quins estudis tenen futur. Em toca parlar després del director del Vapor.', 'Explicar també què va passar després', 'Un noi pregunta si m’agrada programar. Feia molt que ningú m’ho preguntava.', 'organise'],
  ['L’última factura', 'La noia del web demana un cop de mà amb els comptes. Hi ha una columna per a les hores que ningú li ha pagat.', 'Fer els comptes per 140 €', 'Al final de la columna hi havia tots els diumenges.', 'work'],
  ['La còpia', 'En Pau ha trobat una foto de quan vam començar el joc. A la pissarra hi deia: «Ho acabarem per Nadal».', 'Preparar una versió per al barri', 'He posat els dos noms als crèdits. Per una vegada no són els d’un informe.', 'create'],
  ['Diumenge, un altre cop', 'El mòbil vibra. «Què fas dissabte?», diu en Pau. Miro el calendari buit. Abans m’hauria semblat una bona notícia.', 'Reservar dissabte per al nostre joc', 'He escrit «sí» sense afegir «si no em surt res».', 'create']
]

function futureChoices(s) {
  let [title, text, label, , kind] = evenings[s.turn - 13]
  if (s.turn === 19 && !s.madeSite) text = text.replace('La noia del web', 'La noia que em va demanar el web')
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
  const order = ['portes', 'baixants', 'finestres', 'calderes', 'armaris', 'aixetes',
    'mobles modulars', 'canonades prefabricades', 'cuines', 'radiadors', 'persianes', 'dutxes'][Math.floor((s.turn - 13) / 2)]
  const publicWorks = institution(s.turn) === 'Govern'
  const robot = s.turn >= 25
  const contract = publicWorks ? 'El bloc vol renovar ' + order + '. ' + (s.funds < 5 ? 'No hi ha prou pressupost per dur-ho a votació.' : 'Calen 51 vots. Les obres duren quatre mesos.') :
    'El Vapor renova ' + order + '. ' + (robot ? 'La línia robotitzada pot substituir vuit jornades de ' + trade + ' cada mes.' +
      (s.protection ? ' El conveni protegeix la plantilla del Vapor, no els tallers.' : '') : 'Comprar fora surt més barat. El contracte local duraria quatre mesos.')
  const policies = publicWorks
    ? [['Finançar el bloc · +5 jornades · −5 M€', 5], ['Reservar els diners', 0]]
    : [['Comprar al barri · +4 jornades · −2 M€', 4], [robot ? 'Automatitzar · −8 jornades · +6 M€' : 'Comprar fora · +3 M€', robot ? -8 : 0]]
  if (publicWorks && s.funds < 5) policies.splice(0, 2, ['Obres ajornades · sense pressupost', 0])
  return { title, text, personal, field, trade, contract, policies, publicWorks, robot, order }
}

function expireContract(s) {
  const active = s.contracts || []
  const ending = active.find(job => job.until === s.turn)
  const next = { ...s, contracts: active.filter(job => job.until > s.turn) }
  if (ending) next[ending.field] -= ending.days
  return next
}

function futureTurn(s, role, index, voting) {
  const c = futureChoices(s)
  const actor = institution(s.turn)
  const [label, kind] = c.personal[role === 'Laia' ? index : s.stress >= 80 ? 1 : 0]
  const pressure = kind === 'organise' && (!c.robot || s.turn === 33)
  const auto = c.publicWorks || pressure || (!c.robot && (s.sharing || s.protection)) ? 0 : 1
  const [policy, change] = c.policies[role === actor ? index : auto]
  const ballot = c.publicWorks && change ? vote(s, { campaign: kind === 'organise' }, { funds: s.funds - 5 }) : null
  if (ballot && !voting) return {
    next: s, pending: true, index, actor, headline: policy, line: c.contract,
    bill: 'Laia · ' + label + '. Encara no hi ha cap encàrrec confirmat.'
  }
  const delta = ballot && !ballot.approved ? 0 : change
  const next = expireContract(s)
  const ending = s.contracts?.find(job => job.until === s.turn)
  next.turn++
  next[c.field] += delta
  if (delta > 0) next.contracts.push({ field: c.field, days: delta, until: s.turn + 4, order: c.order })
  if (s.turn === 14) next.madeSite = kind === 'work'
  if (s.turn === 22) next.rain = kind === 'create'
  if (s.turn === 19) next.undercut = kind === 'bid'
  if (s.turn === 36) next.keptSaturday = kind === 'create'
  if (c.publicWorks) next.funds -= delta
  else next.margin += delta > 0 ? -2 : c.robot ? 6 : 3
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
    kind === planned ? outcome : kind === 'rest' ? 'El mòbil és al calaix. Aquest vespre el sopar encara era calent.' :
    'He obert el joc en comptes del correu. Avui he tingut una estona meva.'
  const t = c.field === 'repairs' ? e.pipes : e.wood
  const impact = c.trade + ' · ' + t.people + ' professionals per a ' + t.orders + ' jornades. ' +
    (t.people > t.living ? (t.people - t.living) + ' no arriben a 1.200 €.' : 'Tothom arriba a 1.200 €.')
  const headline = actor + ' · ' + (ballot && !ballot.approved ? 'Proposta rebutjada' : policy)
  const line = (ballot ? ballot.votes + '/100 vots. ' : '') +
    (pressure && c.robot && delta > 0 ? 'Després de sentir-me a l’institut, en Bernat ha reservat aquesta comanda per als tallers. ' : '') +
    (ending ? 'S’acaba el contracte: ' + ending.order + ' (−' + ending.days + ' jornades). ' : '') +
    (delta > 0 ? 'Entren ' + delta + ' jornades mensuals de ' + c.trade + ' durant quatre mesos.' :
      delta < 0 ? 'El robot assumeix vuit jornades mensuals de ' + c.trade + '. Ja no sortiran al tauler.' : 'No entra cap encàrrec nou.') +
    '\n\nLaia · ' + voice
  const bill = 'Ingressos ' + next.pay + ' € − 1.200 € · Estrès ' + next.stress + '% · ' + next.nights + ' vespres de joc'
  const base = monthlyPay(s, economy(s))
  const pay = next.pay - extra
  const echo = pay !== base ? 'Sense comptar els extres, passo de ' + base + ' a ' + pay + ' €.' +
    (pay < 1200 ? ' Em falten ' + (1200 - pay) + ' € per cobrir el mes només amb l’ofici.' : ' Encara cobreixo el mes.') :
    s.turn === 20 && s.undercut ? 'El company del replà s’ha assabentat que vaig oferir-me per 140 €. Avui ha pujat per l’escala.' :
    s.turn === 25 && delta < 0 ? 'Fa dos anys vaig ser jo qui va fer la demostració. Avui m’ha tocat seure a la primera fila.' :
    next.balance < 0 ? 'Dec ' + -next.balance + ' €. ' + (next.pay < 1200 ? 'Aquest mes el deute encara creix.' : 'Avui no he hagut de demanar més diners.') :
    next.pay < 1200 ? 'Aquest mes he tret ' + (1200 - next.pay) + ' € dels estalvis.' :
    extra ? 'Sense el vespre extra hauria cobrat ' + pay + ' €.' : ''
  next.history = [...s.history, [c.title, headline, label, line, bill, impact, ballot?.reason].filter(Boolean).join('\n')]
  return { next, actor, headline, line, echo, bill, impact, voting }
}
