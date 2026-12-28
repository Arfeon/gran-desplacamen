const avenues = {
  pipes: [tr('Llauneries'), 80, ['Puig', 'Font', 'Vidal', 'Riu', 'Nou', 'Roca', 'Clau', 'Vall', 'Blau', 'Pou']],
  wood: [tr('Fusteries'), 50, ['Soler', 'Pi', 'Oms', 'Bosc', 'Serra', 'Faig', 'Roure', 'Vila']]
}

// The same person keeps the lease through a closure and a possible return.
const shopkeeperProfiles = {
  Puig: {
    owner: 'Mercè Puig',
    stake: tr('Fa trenta anys que tinc les claus de mig barri per si hi ha una fuita. Vaig hipotecar el pis per comprar els baixos.'),
    strain: tr('Avui he anat a tornar unes claus. M’han dit que posaran una galleda fins que cobrin.'),
    loss: tr('Torno les claus una per una. La hipoteca del pis la continuo pagant.'),
    return: tr('Tres comunitats m’han avançat la quota de manteniment. Ja torno a tenir claus al calaix.')
  },
  Font: {
    owner: 'Biel Font',
    stake: tr('El meu germà i jo fèiem guàrdies alternes. Li vaig comprar la seva meitat a terminis perquè pogués plegar.'),
    strain: tr('Ara faig totes les nits. El telèfon, en canvi, dorm.'),
    loss: tr('Demano al meu germà que em deixi ajornar els terminis. Feia mesos que no sopàvem junts.'),
    return: tr('El meu germà ha tornat a posar-hi diners. Aquest cop hem escrit qui fa les nits.')
  },
  Vidal: {
    owner: 'Sílvia Vidal',
    start: tr('Pago una veïna perquè cuidi la mare mentre treballo.'),
    stake: tr('Cuidava la mare als matins. He començat a pagar una veïna perquè em cobreixi mentre faig instal·lacions.'),
    strain: tr('La veïna ja ha arribat i encara no sé si avui sortiré a fer cap servei.'),
    loss: tr('Torno a cuidar la mare tot el matí. La veïna també perd un sou.'),
    return: tr('Una bestreta dels clients paga l’arrencada. La veïna ara només pot venir els dimarts.')
  },
  Riu: {
    owner: 'Jordi Riu',
    start: tr('Tota la indemnització és a la furgoneta del riu blau.'),
    stake: tr('Quan em van acomiadar vaig gastar la indemnització en una furgoneta. La meva filla hi va pintar el riu blau de la porta.'),
    strain: tr('He fet una foto de la furgoneta per vendre-la. Encara no he penjat l’anunci.'),
    loss: tr('Venc la furgoneta. La meva filla em pregunta si el comprador deixarà el riu blau.'),
    return: tr('Els socis hi han posat diners. Ara lloguem la furgoneta per hores. El riu blau és al rètol.')
  },
  Nou: {
    owner: 'Samira Benali',
    start: tr('He avançat la fiança de tots els companys del curs.'),
    stake: tr('Al curs ens asseiem al mateix banc. Per obrir el taller Nou vaig avançar la fiança de tot el grup.'),
    strain: tr('Al grup del curs tots enviem ofertes. Avui hem enviat la mateixa tres vegades.'),
    loss: tr('Descompten els rebuts pendents de la fiança. Al grup, ningú no sap com tornar-me els diners.'),
    return: tr('Hem tornat a fer una col·lecta. Aquesta vegada cadascú ha pagat la seva part de la fiança.')
  },
  Roca: {
    owner: 'Cesc Roca',
    start: tr('He deixat el torn de nit. Avui sopo amb els nens.'),
    stake: tr('Vaig deixar el torn de nit del magatzem per treballar de dia i poder sopar amb els nens.'),
    strain: tr('He tornat a mirar si busquen gent de nit. Ho faig quan els nens ja dormen.'),
    loss: tr('M’apunto a la llista de suplents del magatzem. Deixo els sopars fets per si em truquen.'),
    return: tr('Amb un préstec petit torno a obrir. No he esborrat el número del magatzem.')
  },
  Clau: {
    owner: 'Aina Mas',
    start: tr('La tieta m’ha avalat per comprar el detector de fuites.'),
    stake: tr('La tieta va avalar el crèdit per comprar la càmera que troba fuites sense haver de picar paret.'),
    strain: tr('Una clienta m’ha preguntat quant costa no arreglar-ho.'),
    loss: tr('Retorno la càmera al proveïdor. Truco a la tieta abans que ho faci el banc.'),
    return: tr('Una altra colla comparteix el cost del local. La càmera la demanem en préstec.')
  },
  Vall: {
    owner: 'Nil Vall',
    start: tr('He canviat el pis per una habitació per pagar el local.'),
    stake: tr('He canviat el pis de lloguer per una habitació per poder pagar el local.'),
    strain: tr('Cada cop que transfereixo el lloguer del taller penso en el balcó que tenia.'),
    loss: tr('Deixo les eines sota el llit de l’habitació. Encara no em puc permetre tornar a viure sol.'),
    return: tr('Un soci nou paga l’entrada. Per fi puc treure les eines de casa.')
  },
  Blau: {
    owner: 'Mei Chen',
    start: tr('Els estalvis del màster són aquí, en recanvis.'),
    stake: tr('Vaig posar els estalvis del màster en una botiga de recanvis i un petit servei de reparacions.'),
    strain: tr('Fa dies que em demanen peces i m’expliquen que ja s’ho faran ells.'),
    loss: tr('Liquido els recanvis a pes. Demano si encara soc a temps de sol·licitar una beca.'),
    return: tr('El distribuïdor em deixa pagar a noranta dies. Ja no omplo tots els prestatges.')
  },
  Pou: {
    owner: 'Òscar Pou',
    start: tr('He avançat la fiança per ser a peu d’obra.'),
    stake: tr('Vaig demanar diners per a la fiança d’un local a prop de les obres dels pisos nous.'),
    strain: tr('Des del taulell veig passar les furgonetes de la contractista. Cap no s’atura.'),
    loss: tr('Perdo la fiança. Reparteixo targetes a peu d’obra per si necessiten un reforç.'),
    return: tr('Una bestreta per instal·lar comptadors em permet tornar. Ara pago mes a mes.')
  },
  Soler: {
    owner: 'Roser Soler',
    stake: tr('Vaig heretar la fusteria del pare i el préstec de la serra. Encara hi ha les nostres alçades marcades al bastiment.'),
    strain: tr('He deixat de comprar fusta per avançat. Treballo amb els retalls que guardava el pare.'),
    loss: tr('Entrego la serra per cobrir part del préstec. Abans de marxar, calco les ratlles del bastiment.'),
    return: tr('Una cooperativa hi posa una serra de segona mà. Les ratlles encara hi són.')
  },
  Pi: {
    owner: 'Damià Pi',
    stake: tr('Faig finestres des dels setze anys. Vaig ajornar la jubilació per pagar la màquina nova a terminis.'),
    strain: tr('Avui he reparat dues frontisses. Havia pressupostat sis finestres.'),
    loss: tr('La financera s’endú la màquina. Faig números per saber quan em podré jubilar.'),
    return: tr('Dos antics aprenents han comprat una participació. Hem pactat una data perquè jo pugui plegar.')
  },
  Oms: {
    owner: 'Irene Oms',
    start: tr('Ens hem gastat l’entrada del pis en eines.'),
    stake: tr('Vaig aprendre a fer taules a l’escola d’oficis. La meva parella i jo vam gastar l’entrada del pis a equipar el taller.'),
    strain: tr('A casa hem deixat de mirar pisos. A la feina encara tinc oberta la pestanya.'),
    loss: tr('Torno a casa amb la taula de mostra. Per passar pel passadís ens hem de posar de costat.'),
    return: tr('Un restaurant ha avançat la meitat de la comanda. Ha triat la taula que teníem al passadís.')
  },
  Bosc: {
    owner: 'Adrià Bosc',
    start: tr('Hem deixat les feines de cap de setmana per fer mobles.'),
    stake: tr('Dues companyes del curs i jo vam deixar les feines de cap de setmana per fer mobles a mida. Vaig ser jo qui les va convèncer.'),
    strain: tr('Avui ens hem presentat tots tres al mateix pressupost sense saber-ho.'),
    loss: tr('Ajudo les companyes a recuperar els torns del cap de setmana. Per a mi no en queda cap.'),
    return: tr('Una de les companyes hi torna amb estalvis. L’altra prefereix conservar els torns.')
  },
  Serra: {
    owner: 'Mar Serra',
    start: tr('Els pares m’han pagat la instal·lació del garatge.'),
    stake: tr('He convertit el garatge de casa en un taller de restauració. Els meus pares han pagat la instal·lació elèctrica.'),
    strain: tr('M’han deixat una cadira per arreglar. La resta del joc, diuen, ja ho faran l’any que ve.'),
    loss: tr('Buido el garatge. Continuo tornant diners als pares quan em surt alguna feina.'),
    return: tr('Una associació compra una part de les eines i comparteix el garatge. Ara obrim per torns.')
  }
}

// A shop is a shared order book. Its fee pays for the premises, not wages.
function newShop(id, index, month) {
  const veteran = index < 2
  const size = veteran ? avenues[id][1] / 2 : 10
  const cash = size * (veteran ? 45 : 10 + index % 3 * 4)
  return {
    name: avenues[id][2][index], size, since: month, loyalty: veteran ? 6 - index : 0,
    cash, reserve: cash,
    rent: size * (veteran ? 17 + index : 19 + index % 3),
    fee: 30, losses: 0, closed: false
  }
}

// Weighted fair allocation: never promise a day twice or exceed capacity.
// Cooperatives pool orders in proportion to the number of people.
function distribute(shops, trade, sharing) {
  const size = shops.reduce((sum, shop) => sum + shop.size, 0)
  let assigned = 0
  let weight = 0
  for (const shop of shops) {
    weight += shop.size
    shop.people = Math.round(trade.people * weight / size) - assigned
    assigned += shop.people
    shop.orders = 0
    shop.fee = sharing ? 30 : Math.max(22, 30 - 4 * shop.losses)
    shop.bid = shop.people * (sharing ? 1 : (10 + shop.loyalty) / shop.fee)
  }
  for (let day = 0; day < Math.min(trade.people, trade.orders); day++) {
    let best
    for (const shop of shops) {
      if (shop.orders >= shop.people) continue
      if (!best || shop.bid * (best.orders + 1) > best.bid * (shop.orders + 1)) best = shop
    }
    best.orders++
  }
}

// A household commissions work; the supplier orders bespoke materials on credit.
// The estimate isn't a paid workday. Only the sunk cost hits the supplier's books.
const neighbourhoodOrders = [
  ['Riu', 'Oms', 64, tr('En Jordi ha encarregat a la Irene uns calaixos per a la cuina.'),
    tr('En Jordi anul·la la reforma. La Irene ja havia tallat els fronts a mida. A casa tornen a fer números per al pis.')],
  ['Oms', 'Font', 85, tr('La Irene compta amb en Biel per instal·lar una pica al taller.'),
    tr('La Irene torna les claus i cancel·la la pica. En Biel mira els tubs tallats i pensa en el termini que deu al seu germà.')],
  ['Vidal', 'Soler', 42, tr('La Sílvia ha demanat a la Roser una barana per a la mare.'),
    tr('La Sílvia no pot pagar la barana. La Roser li porta un passamà que guardava al magatzem. La fusta nova va a càrrec seu.')],
  ['Nou', 'Pi', 75, tr('La Samira ha encarregat a en Damià un aparador a mida.'),
    tr('La Samira deixa el local sense estrenar l’aparador. En Damià paga el vidre. Hi duu gravat el nom d’un negoci que ja no existeix.')],
  ['Roca', 'Bosc', 48, tr('En Cesc ha promès una llitera als nens. L’Adrià ja en té les mides.'),
    tr('En Cesc ajorna la llitera. L’Adrià es queda els taulons perforats i pregunta si hi ha torns de diumenge.')],
  ['Clau', 'Serra', 52, tr('L’Aina ha demanat a la Mar que restauri l’armari de la tieta.'),
    tr('L’Aina reserva els diners per al crèdit. La Mar paga les frontisses especials i aquest mes torna menys diners als pares.')],
  ['Bosc', 'Puig', 56, tr('L’Adrià ha reservat amb la Mercè la instal·lació d’un rentamans.'),
    tr('L’Adrià cancel·la el rentamans. La Mercè paga les peces i agafa dues guàrdies més.')],
  ['Serra', 'Font', 36, tr('La Mar ha demanat a en Biel un desguàs per al garatge.'),
    tr('La Mar deixa el garatge com estava. En Biel assumeix el cost del material i torna a fer guàrdies.')],
  ['Puig', 'Pi', 60, tr('La Mercè vol que en Damià li canviï les finestres del menjador.'),
    tr('La Mercè ha de prioritzar la hipoteca. En Damià es queda els marcs tallats i ajorna una altra vegada la jubilació.')],
  ['Font', 'Soler', 58, tr('En Biel ha encarregat a la Roser una taula per als sopars de família.'),
    tr('En Biel cancel·la la taula. La Roser assumeix el cost del sobre i torna a treballar amb retalls.')],
  ['Soler', 'Puig', 50, tr('La Roser ha demanat a la Mercè un circuit nou per a la caldera.'),
    tr('La Roser anul·la l’obra. La Mercè es queda els tubs i ajorna una reparació a casa seva.')],
  ['Pi', 'Font', 45, tr('En Damià vol adaptar la dutxa de casa amb l’ajuda d’en Biel.'),
    tr('En Damià ajorna la dutxa. En Biel paga el plat tallat a mida i retalla les despeses de casa.')],
  ['Vall', 'Oms', 38, tr('En Nil ha encarregat a la Irene un llit amb calaixos per a l’habitació.'),
    tr('En Nil cancel·la el llit. La Irene paga les guies i torna a tocar els estalvis del pis.')],
  ['Blau', 'Bosc', 44, tr('La Mei vol que l’Adrià li faci prestatges per als recanvis.'),
    tr('La Mei anul·la les lleixes. L’Adrià paga la fusta i busca feina per al dissabte.')],
  ['Pou', 'Serra', 40, tr('L’Òscar ha demanat a la Mar un taulell per atendre els clients.'),
    tr('L’Òscar cancel·la el taulell. La Mar es queda amb la peça tallada i demana temps als pares.')]
].map(([from, to, cost, promise, consequence]) => ({ from, to, cost, promise, consequence }))

function localOrders(market, history = []) {
  const shops = Object.values(market).flatMap(street => street.shops)
  const open = new Set(shops.filter(shop => !shop.closed).map(shop => shop.name))
  const cancelled = new Set(history.map(order => order.from))
  return neighbourhoodOrders.filter(order => !cancelled.has(order.from) && open.has(order.from) && open.has(order.to))
}

function settleStreet(previous, id, trade, entrants, sharing, month, cancellations = []) {
  const shops = previous ? previous.shops.map(shop => ({ ...shop })) :
    [newShop(id, 0, 0), newShop(id, 1, 0)]
  const notices = []
  for (const shop of shops) {
    if (!shop.closed && shop.cash <= 0) {
      shop.closed = true
      shop.closedAt = month
      shop.firstClosure ??= month
      const story = shopkeeperProfiles[shop.name]
      notices.push(tr('Tanca ') + shop.name + ' · ' + story.owner + tr(': «') + closureLine(shop) + tr('»'))
    }
  }
  for (let i = 0; i < entrants; i++) {
    const shop = newShop(id, shops.length, month)
    shops.push(shop)
    const story = shopkeeperProfiles[shop.name]
    notices.push(tr('Obre ') + shop.name + ' · ' + story.owner + tr(': «') + story.start + tr('»'))
  }
  const active = shops.filter(shop => !shop.closed)
  // Reopen only when demand recovers, never on the closing month.
  const vacant = shops.find(shop => shop.closed && month - shop.closedAt >= 3)
  if (vacant && !entrants && trade.orders >= trade.people && active.every(shop => !shop.losses)) {
    Object.assign(vacant, newShop(id, shops.indexOf(vacant), month), { loyalty: 0 })
    active.push(vacant)
    const story = shopkeeperProfiles[vacant.name]
    notices.push(tr('Reobre ') + vacant.name + ' · ' + story.owner + tr(': «') + story.return + tr('»'))
  }
  if (active.length) distribute(active, trade, sharing)
  for (const shop of active) {
    const lost = cancellations.filter(order => order.to === shop.name)
    shop.materials = lost.reduce((sum, order) => sum + order.cost, 0)
    shop.revenue = shop.fee * shop.orders
    shop.net = shop.revenue - shop.rent - shop.materials
    if (!month) continue
    // Surplus above the opening reserve goes back to the members.
    shop.payout = Math.max(0, shop.cash + shop.net - shop.reserve)
    shop.cash += shop.net - shop.payout
    if (lost.length) {
      const combined = lost.length > 1 ? tr('En total, ') + lost.length + tr(' anul·lacions al taller: ') + shop.materials + tr(' €. ') : ''
      const outcome = shop.cash <= 0
        ? (shop.cash + shop.materials > 0 ? tr('Sense les anul·lacions del mes, el taller hauria pogut continuar.') : tr('Ja no hi havia prou caixa per continuar.'))
        : shop.net >= 0 ? tr('El taller cobreix el cost sense tocar la reserva.') :
          tr('El taller recorre a la reserva. Hi queden ') + shop.cash + tr(' €.')
      for (const order of lost) order.outcome = combined + outcome
    }
    shop.losses = shop.net < 0 ? shop.losses + 1 : 0
    shop.loyalty = Math.max(0, Math.min(7, shop.loyalty + (shop.orders >= shop.people ? 1 : -1)))
    if (shop.cash <= 0) notices.push(shop.name + tr(' es queda sense caixa. Tancarà el mes vinent.'))
  }
  return { month, shops, open: active.length, notice: notices.join('\n') }
}

function streetPlan(s, id) {
  return s.market?.[id] ?? settleStreet(null, id, economy(s)[id], 0, false, 0)
}

// A sample street, not a census. Each occupied flat takes longer to refill than to lose.
const initialDistrict = { empty: 0, trend: 0, luxury: 0, investment: 0 }

function advanceDistrict(previous = initialDistrict, economy, margin) {
  const target = Math.min(12, Math.max(0, Math.floor((economy.total - economy.living - 20) / 8)))
  let { empty, trend, luxury, investment } = previous
  const direction = Math.sign(target - empty)
  trend = Math.sign(trend) === direction ? trend + direction : direction
  if (trend === 2 || trend === -3) {
    empty += direction
    trend = 0
  }
  // The building stays even if next month's profit falls.
  const thresholds = [35, 52, 72]
  investment = luxury < thresholds.length && margin >= thresholds[luxury] ? investment + 1 : 0
  if (investment === 3 + luxury * 2) {
    luxury++
    investment = 0
  }
  return { empty, trend, luxury, investment }
}

// Each closed workshop sends ten people back to the unemployment queue.
function returnToQueue(streets, closing, next) {
  let dismissed = 0
  for (const id of Object.keys(streets)) {
    const people = 10 * streets[id].shops.filter(shop => closing.has(shop.name)).length
    next[id] -= people
    dismissed += people
  }
  next.waiting += dismissed
  return dismissed
}

function updateMarket(before, next) {
  const people = { pipes: next.pipes, wood: next.wood }
  // Snapshot both streets first: a second insolvency can only spread next month.
  const prior = before.market || { pipes: streetPlan(before, 'pipes'), wood: streetPlan(before, 'wood') }
  const closing = new Set(Object.values(prior).flatMap(street => street.shops)
    .filter(shop => !shop.closed && shop.cash <= 0).map(shop => shop.name))
  const lost = localOrders(prior, before.ripples).filter(order => closing.has(order.from) && !closing.has(order.to))
    .map(order => ({ ...order, month: before.turn }))
  next.ripples = [...(before.ripples || []), ...lost]
  const dismissed = next.turn > 13 ? returnToQueue(prior, closing, next) : 0
  const e = economy(next)
  next.district = advanceDistrict(before.district, e, next.margin)
  next.market = {}
  for (const id of Object.keys(avenues)) {
    const entrants = Math.ceil(Math.max(0, people[id] - before[id]) / 10)
    next.market[id] = settleStreet(prior[id], id, e[id], entrants, next.sharing, before.turn, lost)
  }
  const news = lost.map(rippleText)
  if (dismissed) news.push(dismissed + tr(' persones dels tallers que tanquen tornen a la cua de l’atur.'))
  const last = before.district || initialDistrict
  const { empty, luxury } = next.district
  if (luxury > last.luxury) news.push([
    '', tr('Al Vapor substitueixen els finestrals de direcció per vidre tintat.'),
    tr('S’inaugura la segona torre del Vapor. La recepció té un jardí privat.'),
    tr('A la terrassa de direcció estrenen piscina. Des del carrer només se’n veu la llum blava.')
  ][luxury])
  if (empty > last.empty && empty === 1) news.push(tr('Al carrer del Rec, una família torna les claus. La bústia encara duu el cognom.'))
  if (empty > last.empty && empty % 3 === 0) news.push([
    '', tr('La merceria del Rec penja el cartell de lloguer. A dalt, al primer, encara hi ha una faldilla pendent de fer la vora.'),
    tr('La fruitera deixa de venir al Rec. Les últimes caixes les reparteix entre les veïnes.'),
    tr('El forn del Rec abaixa la persiana. Demà el pa s’haurà d’anar a buscar a la rambla.'),
    tr('Tanca el darrer local del Rec. A la nit, els dotze pisos són a les fosques.')
  ][empty / 3])
  if (empty < last.empty) news.push(last.empty % 3 === 0
    ? tr('Torna una família al Rec. En un dels baixos han tret el cartell de lloguer i tornen a obrir.')
    : tr('Hi ha llum en un altre pis del Rec. Aquest vespre han pujat un matalàs per l’escala.'))
  return news
}

function rippleText(order) {
  return order.from + ' → ' + order.to + ' · ' + order.consequence + tr(' Material perdut: ') + order.cost + tr(' €. ') + order.outcome
}

// Coordinates are percentages of the square neighbourhood painting.
const shopSites = {
  pipes: [[15, 91], [25, 87.5], [35, 91], [5, 94.5], [45, 94.5],
    [6, 79], [16, 76], [26, 73], [6, 48], [16, 45]],
  wood: [[85, 91], [75, 87.5], [65, 91], [95, 94.5], [55, 94.5]]
}


// Static pixel artwork. The awning, shutter and queue change without replacing the building.
function buildShop(id, i) {
  const [x, y] = shopSites[id][i]
  const shop = document.createElement('button')
  shop.type = 'button'
  shop.className = 'premises ' + id
  shop.style.left = x + '%'
  shop.style.top = y + '%'
  shop.style.setProperty('--brick', ['#cb805d', '#dfac76', '#b76a50'][i % 3])
  shop.innerHTML = `<svg viewBox="0 0 56 56" aria-hidden="true" shape-rendering="crispEdges">
    <path fill="#30203188" d="M0 39 27 28 56 39 56 46 23 56 0 48Z"/>
    <g stroke="#402439" stroke-width="1.5" stroke-linejoin="round">
      <path fill="#864952" d="M2 14 23 23V52L2 43Z"/>
      <path fill="var(--brick)" d="M23 23 54 11V40L23 52Z"/>
      <path fill="#ffca8c" d="M1 14 33 2 55 11 23 24Z"/>
      <path fill="#a14d3d" d="M6 14 33 4 50 11 23 21Z"/>
    </g>
    <path stroke="#e3814d" d="M10 15 36 5M14 17 40 7M18 19 44 9M24 13 32 17"/>
    <path fill="#583448" d="M12 12V4L18 2 22 4V12L17 14Z"/>
    <path fill="#eba46f" d="M17 7 21 5V11L17 13Z"/>
    <path fill="#ffd797" d="M11 4 18 1 23 4 17 7Z"/>
    <g transform="translate(4 19) skewY(23)">
      <path fill="#492d43" d="M0 0H17V21H0Z"/>
      <path fill="#28344c" stroke="#d69472" d="M1 1H16V12H1Z"/>
      <path class="sign" stroke="var(--paint)" stroke-width="2.5" fill="none"
        d="${id === 'pipes' ? 'M4 10V5H12V9M6 3H10M8 3V5' : 'M3 9 10 3 14 7 12 9 10 7 6 11'}"/>
      <path fill="#bd7c5c" d="M1 15H9V16H1ZM7 18H16V19H7Z"/>
    </g>
    <g transform="translate(26 27) skewY(-21)">
      <path fill="#392436" d="M0 0H25V23H0Z"/>
      <path class="light" fill="#ffdc83" d="M2 4H23V21H2Z"/>
      <path fill="#ad6641" d="M2 17H23V21H2ZM5 12H11V17H5ZM19 7H21V17H19Z"/>
      <path fill="#533548" d="M12 5H14V22H12ZM2 15H12V17H2Z"/>
      <g class="blind">
        <path fill="#596074" stroke="#262237" d="M1 4H24V22H1Z"/>
        <path stroke="#9296a0" d="M2 7H23M2 10H23M2 13H23M2 16H23M2 19H23"/>
        <path stroke="#171a31" stroke-width="2" d="M1 22H24"/>
      </g>
      <path fill="var(--paint)" stroke="#442b40" d="M-1 -3H26L28 3V6H-1Z"/>
      <path stroke="#ffe8b0" stroke-width="3" d="M3 -2 4 5M10 -2 11 5M17 -2 18 5M24 -2 25 5"/>
    </g>
    <g class="clients">
      <path fill="#161c33" d="M37 44H43V53H37ZM46 40H52V49H46Z"/>
      <path fill="#ffc097" d="M38 43H42V47H38ZM47 39H51V43H47Z"/>
      <path fill="#4a8cc4" d="M37 47H43V51H37Z"/>
      <path fill="#dd5951" d="M46 43H52V47H46Z"/>
    </g>
  </svg><span aria-hidden="true"></span><i aria-hidden="true"></i>`
  el('shopfronts').append(shop)
  return shop
}

function shopName(id, shop) {
  return (id === 'wood' ? tr('Fusteria {0}') : tr('Llauneria {0}')).replace('{0}', shop.name)
}

function shopStatus(shop) {
  if (shop.closed) return tr('Tancat')
  if (shop.cash <= 0) return tr('Tancament imminent')
  if (shop.losses) return tr('En pèrdues')
  if (shop.fee < 30) return tr('En oferta')
  return shop.orders < shop.people ? tr('Amb hores lliures') : tr('Ple')
}

function closureLine(shop) {
  if (shop.firstClosure === shop.closedAt) return shopkeeperProfiles[shop.name].loss
  return tr('Hem tornat a tancar. Aquest cop hem aguantat ') + (shop.closedAt - shop.since) + tr(' mesos.')
}

function workshopVoice(shop) {
  const story = shopkeeperProfiles[shop.name]
  const voice = document.createElement('div')
  voice.className = 'workshop-voice'
  const owner = document.createElement('b')
  owner.textContent = story.owner
  voice.append(owner, story.stake)
  function add(label, line) {
    const entry = document.createElement('div')
    entry.textContent = label + ' · ' + line
    voice.append(entry)
  }
  if (shop.closedAt) {
    add(tr('Mes ') + shop.firstClosure, story.loss)
    if (shop.firstClosure !== shop.closedAt) add(tr('Mes ') + shop.closedAt, tr('Hem hagut de tornar a tancar.'))
    if (!shop.closed) add(tr('Mes ') + shop.since, story.return)
  }
  if (!shop.closed && !shop.closedAt && shop.losses) add(tr('Ara'), story.strain)
  return voice
}

function shopDetail(detail, id, street, shop, sharing) {
  const title = document.createElement('strong')
  title.textContent = shopName(id, shop) + ' · ' + shopStatus(shop)
  const accounts = document.createElement('div')
  accounts.className = 'accounts'
  const note = document.createElement('div')
  for (const [label, value] of [[tr('Ingressos'), shop.revenue], [tr('Cost fix'), shop.rent], [tr('Resultat'), shop.net], [tr('Caixa'), Math.max(0, shop.cash)]]) {
    const cell = document.createElement('div')
    const amount = document.createElement('b')
    amount.textContent = tr('{0} €').replace('{0}', value)
    if (value < 0) amount.className = 'deficit'
    cell.append(label, amount)
    accounts.append(cell)
  }
  if (shop.materials) {
    const expense = document.createElement('div')
    expense.className = 'deficit'
    expense.textContent = tr('Descomptat del resultat: ') + shop.materials + tr(' € de material per encàrrecs anul·lats.')
    accounts.append(expense)
  }
  if (shop.closed) {
    title.textContent += tr(' · Últims comptes')
    note.textContent = tr('Va abaixar la persiana el mes ') + shop.closedAt + tr(' després de ') + shop.losses +
      tr(' mesos seguits de pèrdues. ') + shop.people + tr(' professionals han hagut de buscar feina per altres vies.')
    detail.replaceChildren(title, workshopVoice(shop), accounts, note)
    return
  }
  const peers = street.shops.filter(other => !other.closed && other !== shop)
  const rival = peers.sort((a, b) => b.orders / b.people - a.orders / a.people)[0]
  const comparison = rival ? tr(' Al costat, ') + rival.name + ': ' + rival.orders + '/' + rival.people +
    tr(' a ', 2) + rival.fee + tr(' €.') : tr(' És l’últim local obert.')
  const reason = shop.cash <= 0 ? tr('Sense caixa. El mes vinent tanca.') :
    shop.losses ? tr('Perd diners des de fa ') + shop.losses + (shop.losses === 1 ? tr(' mes.') : tr(' mesos.')) :
    sharing ? tr('La cooperativa reparteix les jornades.') : shop.fee < 30 ? tr('La rebaixa ha cobert el cost fix.') :
    shop.since ? tr('Va obrir el mes ') + shop.since + '.' : tr('Ja tenia clients abans dels acomiadaments.')
  const rate = shop.fee < 30 ? tr(' Ha rebaixat la tarifa de 30 a ') : tr(' Cobra una tarifa de ')
  note.textContent = reason + rate + shop.fee + tr(' € per jornada, a part del sou.') + comparison +
    (shop.payout ? tr(' Reparteix ') + shop.payout + tr(' € entre els socis i manté la reserva.') : '')
  title.textContent += ' · ' + shop.orders + tr(' jornades per a ') + shop.people
  detail.replaceChildren(title, workshopVoice(shop), accounts, note)
}

// Fixed addresses: a shutter stays on the same plot when its neighbours open.
const blocks = { pipes: [6, 2, 12, 4, 0, 10, 13, 9, 11, 14], wood: [7, 1, 3, 5, 8] }
const districtPlots = [
  [42, 116], [156, 113], [253, 117], [352, 116], [452, 112],
  [49, 233], [149, 237], [262, 233], [350, 236], [455, 234],
  [46, 354], [139, 350], [249, 352], [348, 355], [448, 350]
]

function districtSprite(layer, id, x, y, colour, scale = 1) {
  const sprite = document.createElementNS(layer.namespaceURI, 'use')
  sprite.setAttribute('href', '#' + id)
  sprite.setAttribute('transform', 'translate(' + x + ' ' + y + ') scale(' + scale + ')')
  if (colour) sprite.setAttribute('color', colour)
  layer.append(sprite)
  return sprite
}

const recAddresses = [2, 8, 4, 10, 0, 7, 5, 11, 1, 6, 9, 3]

function showRec(s) {
  const { empty, luxury } = s.district || initialDistrict
  const street = el('rec-buildings')
  const closed = Math.floor(empty / 3)
  const key = empty + ':' + luxury
  if (street.dataset.scene === key) return
  street.dataset.scene = key
  street.replaceChildren()
  for (let block = 0; block < 4; block++) {
    const x = 7 + block * 67
    districtSprite(street, 'rec-house', x, 12, ['#c97f57','#bca167','#bc6c54','#7c9c96'][block])
    for (let flat = 0; flat < 3; flat++) {
      const vacant = recAddresses.indexOf(block * 3 + flat) < empty
      districtSprite(street, vacant ? 'rec-empty' : 'rec-window', x + 3 + 18 * flat, 25)
    }
    const vacant = [0, 2, 3, 1].indexOf(block) < closed
    districtSprite(street, vacant ? 'rec-lease' : 'terrace-shop', x + 6, 48, ['#bc3b42','#d68729','#318b72','#6c59a0'][block])
    if (vacant) districtSprite(street, 'rec-cracks', x, 12)
    else districtSprite(street, 'tree', x + 58, 68, null, .8)
  }
  districtSprite(street, 'vapor-base', 301, 0)
  if (luxury >= 1) districtSprite(street, 'vapor-glass', 312, 21)
  if (luxury >= 2) districtSprite(street, 'vapor-tower', 398, 2)
  if (luxury >= 3) districtSprite(street, 'vapor-pool', 308, 4)
  el('rec-count').textContent = tr('REC · ') + empty + tr(' pisos buits · ') + closed + tr(' locals buits')
  el('vapor-level').textContent = [tr('VAPOR · Oficines'), tr('VAPOR · Vidre nou'), tr('VAPOR · Dues torres'), tr('VAPOR · Piscina')][luxury]
}

function districtLife(s, e, market) {
  showRec(s)
  const { empty, luxury } = s.district || initialDistrict
  el('district-contrast').textContent = tr('Carrer del Rec: ') + empty + tr(' de 12 pisos buits i ') +
    Math.floor(empty / 3) + tr(' de 4 locals sense negoci. Vapor: ') + s.margin + tr(' M€ de resultat · ') +
    [tr('seu original'), tr('façana de vidre'), tr('segona torre i jardí privat'), tr('piscina a la terrassa')][luxury] + '.'
  const scene = streetScene(s, e)
  const buildings = el('district-buildings')
  const people = el('district-life')
  const cars = el('district-cars')
  const occupied = new Set()
  const customers = []
  for (const id of Object.keys(market)) {
    market[id].shops.forEach((shop, i) => {
      const plot = blocks[id][i]
      occupied.add(plot)
      if (!shop.closed && shop.orders >= shop.people * .85) customers.push(plot)
    })
  }
  const stalls = Math.max(1, 5 - Math.floor((e.total - e.living) / 30))
  const key = JSON.stringify([scene, s.waiting, s.factory + s.office, stalls, [...occupied], customers])
  if (people.dataset.scene === key) return
  people.dataset.scene = key
  buildings.replaceChildren()
  people.replaceChildren()
  cars.replaceChildren()
  const mood = scene.rally ? tr('PROTESTA A LA RAMBLA') :
    stalls < 3 ? tr('PERSIANES ABAIXADES') : stalls < 5 ? tr('MENYS CLIENTS') : tr('MERCAT OBERT')
  el('district-mood').textContent = mood
  el('district').style.setProperty('--glass', scene.pressure > .7 ? '#8293a1' : '#ffd585')

  // Rows of flats above the workshops, with quieter courtyards between them.
  const facades = ['#d19367', '#e7b97e', '#81a69b', '#ce7760', '#e0bc99']
  const starts = [[1, 40, 112, 149, 214, 254, 320, 365, 449],
    [4, 44, 131, 167, 229, 270, 339, 411, 450], [4, 73, 110, 150, 218, 264, 325, 413, 455]]
  for (const [row, y] of [49, 187, 306].entries()) {
    for (const [i, x] of starts[row].entries()) {
      const streetShop = (i + row * 2) % 4 === 2
      districtSprite(buildings, streetShop ? 'terrace-shop' : 'flats', x, y + (streetShop ? 7 : i % 3),
        facades[(i + row) % 5], i % 3 === 0 ? .8 : .68)
    }
    for (const x of [36, 80, 119, 181, 244, 289, 378, 445, 489]) {
      districtSprite(buildings, 'tree', x, y + 23, null, x % 2 ? .72 : 1)
    }
  }
  for (const [x, y] of [[6,151],[118,146],[407,145],[221,265],[473,272],[9,387],[296,387],[400,381]]) {
    districtSprite(buildings, 'bench', x, y)
    districtSprite(buildings, 'tree', x + 17, y - 10)
  }
  for (const [x, y] of [[195,64],[420,59],[314,197],[52,318],[380,319]]) {
    districtSprite(buildings, 'tree', x, y, null, 1.15)
    districtSprite(buildings, 'tree', x + 10, y + 9)
  }
  districtPlots.forEach(([x, y], i) => {
    if (occupied.has(i)) return
    // Markets and courtyards occupy vacant sites before conversion.
    if ([0, 3, 9].includes(i)) districtSprite(buildings, 'garden', x - 26, y - 18)
    else if ([4, 10].includes(i)) districtSprite(buildings, 'mill', x - 30, y - 14)
    else if ([12, 14].includes(i)) districtSprite(buildings, 'courtyard', x - 32, y - 22)
    else if ([5, 13].includes(i)) {
      districtSprite(buildings, 'cafe', x - 23, y - 17)
      districtSprite(buildings, 'tree', x + 24, y + 21)
    } else {
      districtSprite(buildings, 'flats', x - 29, y - 17, facades[i % 5])
      districtSprite(buildings, 'tree', x + 24, y + 4)
      districtSprite(buildings, 'tree', x - 32, y + 26, null, .8)
      districtSprite(buildings, 'terrace-shop', x - 13, y + 9, '#c34b45', .8)
    }
  })

  // The promenade and the employment office remain visible even at peak density.
  const insert = (x, y, frame) => citizen(people, x / 5, y / 5, 4, frame % 4)
  districtSprite(buildings, 'flats', 4, 423, '#7b9dae', 1.08)
  const office = document.createElementNS(buildings.namespaceURI, 'text')
  office.setAttribute('x', 6)
  office.setAttribute('y', 448)
  office.setAttribute('class', 'job-centre')
  office.textContent = tr('ATUR')
  buildings.append(office)
  for (let i = 0; i < scene.queue; i++) insert(54 + i * 10, 460 - i % 2 * 3, i)
  for (let i = 0; i < 5; i++) {
    const x = 216 + i * 57
    districtSprite(buildings, i < stalls ? 'terrace-shop' : 'closed-stall', x, 424,
      ['#db4e43','#238e79','#e39836','#5c83bb','#bd4652'][i])
    if (i < stalls) insert(x + 13, 464, i)
    districtSprite(buildings, 'tree', x + 51, 454, null, .77)
  }
  if (scene.rally) {
    for (let i = 0; i < scene.crowd; i++) {
      const actor = insert(142 + i % 6 * 11, 448 + Math.floor(i / 6) * 13, i)
      if (i === 2) banner(actor, scene.slogan)
    }
  } else {
    for (const x of [142, 165, 185]) districtSprite(buildings, 'tree', x, 439)
  }
  for (const plot of customers) {
    const [x, y] = districtPlots[plot]
    insert(x + 35, y + 27, plot)
  }
  for (let i = 0; i < scene.shifts; i++) {
    const y = [161, 282, 400][i % 3] / 5
    citizen(people, i % 2 ? 98 : 2, y, 4, i % 4, [i % 2 ? 2 : 98, y, 18 + i])
  }
  const lanes = [173, 293, 411]
  const fleet = ['#e69442', '#86cdc6', '#e6d9bb', '#ef7357', '#9cb2cc', '#ffcd5b']
  const traffic = Math.min(fleet.length, Math.ceil(scene.shifts / 3) + Math.floor(stalls / 2) + Number(customers.length > 3))
  for (let i = 0; i < traffic; i++) {
    const car = document.createElementNS(cars.namespaceURI, 'g')
    const reverse = i >= 3
    const body = districtSprite(car, 'car', 0, 0, fleet[i])
    if (reverse) body.setAttribute('transform', 'translate(23 0) scale(-1 1)')
    car.style.setProperty('--lane', (lanes[i % 3] - (reverse ? 10 : 1)) + 'px')
    car.style.setProperty('--travel', (9 + i % 3 * 2) + 's')
    car.style.setProperty('--start', -(i * 3.9 + 2) + 's')
    car.classList.toggle('reverse', reverse)
    cars.append(car)
  }
  el('district-report').textContent = stalls + tr(' de 5 parades obertes a la rambla · ') +
    s.waiting + tr(' persones a l’atur · ') + (s.factory + s.office) + tr(' llocs a la fàbrica i les oficines.')
}

function districtRoutes(orders, addresses) {
  const routes = el('district-links')
  routes.replaceChildren()
  for (const order of orders) {
    const [x, y] = addresses[order.from]
    const [u, v] = addresses[order.to]
    const length = Math.hypot(u - x, v - y)
    const dx = (u - x) / length
    const dy = (v - y) / length
    const end = length - (dy < -.8 ? 50 : 32)
    const arrow = document.createElementNS(routes.namespaceURI, 'path')
    arrow.setAttribute('transform', 'matrix(' + [dx, dy, -dy, dx, x, y].join(' ') + ')')
    arrow.setAttribute('d', 'M' + (dy > .8 ? 50 : 32) + ' 0H' + end + 'm-9 -7 9 7-9 7')
    arrow.setAttribute('class', order.month ? 'cancelled' : 'commission')
    routes.append(arrow)
  }
}

function showConnections(detail, shop, orders, history, layer) {
  const related = order => order.from === shop.name || order.to === shop.name
  for (const order of [...orders.filter(related), ...history.filter(related).reverse()]) {
    const other = order.from === shop.name ? order.to : order.from
    const link = document.createElement('button')
    link.className = order.month ? 'cancelled' : 'commission'
    link.textContent = order.month ? tr('Mes ') + order.month + ' · ' + rippleText(order) :
      order.from + ' → ' + order.to + ' · ' + order.promise
    link.textContent += tr(' Veure ') + other + ' ↗'
    link.onclick = () => {
      const target = Array.from(layer.children).find(button => button.dataset.shop === other)
      target.click()
      target.focus({ preventScroll: true })
    }
    detail.append(link)
  }
}

function showMarket(s, e) {
  const layer = el('shopfronts')
  const summary = el('market-summary')
  const detail = el('shop-detail')
  const market = s.market || { pipes: streetPlan(s, 'pipes'), wood: streetPlan(s, 'wood') }
  const orders = localOrders(market, s.ripples)
  const history = s.ripples || []
  const addresses = {}
  const month = market.pipes.month
  districtLife(s, e, market)
  const shops = Object.values(market).flatMap(street => street.shops)
  const open = shops.filter(shop => !shop.closed).length
  const recent = history.filter(order => order.month === month)
  el('district-count').textContent = (month ? tr('Balanç M') + month : tr('Inici')) + ' · ' + open + tr(' oberts · ') +
    (shops.length - open) + tr(' tancats')
  function view(aerial) {
    el('map').classList.toggle('aerial', aerial)
    el('street-view').setAttribute('aria-pressed', String(!aerial))
    el('district-view').setAttribute('aria-pressed', String(aerial))
  }
  el('street-view').onclick = () => view(false)
  el('district-view').onclick = () => view(true)
  if (s.turn === 1 && !s.market && layer.dataset.started) {
    layer.replaceChildren()
    delete layer.dataset.started
  }
  if (s.market) layer.dataset.started = 'yes'
  summary.replaceChildren()
  detail.textContent = tr('Toca un taller per conèixer qui hi ha al darrere. Barra: feina coberta · %: rebaixa · !: pèrdues · ×: tancat.')
  const shock = document.createElement('div')
  shock.className = 'demand'
  const lost = e.wood.postponed + e.pipes.postponed
  shock.textContent = s.waiting + tr(' a l’atur · ') + (lost ?
    tr('Menys sous al barri: ') + lost + tr(' jornades ajornades per les famílies.') : tr('Les famílies mantenen les comandes.'))
  summary.append(shock)
  if (recent.length) {
    const warning = document.createElement('div')
    warning.className = 'deficit'
    warning.textContent = recent.map(order => order.from + ' → ' + order.to + ' ' + tr('−{0} €').replace('{0}', order.cost)).join(' · ')
    summary.append(warning)
  }
  const endings = (s.contracts || []).filter(job => job.until < s.turn + 4 && job.until <= campaignMonths)
  if (endings.length) {
    const forecast = document.createElement('div')
    forecast.className = 'demand'
    forecast.textContent = tr('Obres que s’acaben aviat: ') + endings.sort((a, b) => a.until - b.until)
      .map(job => tr(job.order) + ' −' + job.days + tr(' (mes ') + job.until + ')').join(' · ')
    summary.append(forecast)
  }
  let selectedShop
  for (const id of Object.keys(avenues)) {
    const street = market[id]
    const t = e[id]
    const line = document.createElement('div')
    line.className = id
    line.textContent = avenues[id][0] + ' · ' + street.open + tr(' locals · ') + t.orders + tr(' jornades per a ') + t.people +
      (street.open ? '' : tr(' · Treballen pel seu compte'))
    summary.append(line)
    street.shops.forEach((shop, i) => {
      const button = el(id + '-' + i) || buildShop(id, i)
      button.id = id + '-' + i
      const block = blocks[id][i]
      const [x, y] = districtPlots[block]
      addresses[shop.name] = [x, y]
      button.style.setProperty('--east', x / 5 + '%')
      button.style.setProperty('--south', y / 5 + '%')
      button.dataset.shop = shop.name
      button.classList.toggle('new-shop', month > 0 && shop.since === month)
      const risk = !shop.closed && shop.losses > 0
      button.classList.toggle('vacant', shop.closed)
      button.classList.toggle('risk', risk)
      button.classList.toggle('quiet', shop.orders < shop.people || shop.closed)
      button.classList.toggle('discount', shop.fee < 30 && !shop.closed)
      button.style.setProperty('--shut', shop.closed ? 1 : risk ? Math.min(.8, shop.losses / 4) : 0)
      button.style.setProperty('--load', percent(shop.orders / shop.people))
      button.querySelector('span').textContent = shop.closed ? '×' : risk ? (shop.fee < 30 ? '%!' : '!') : shop.fee < 30 ? '%' : ''
      button.title = shopName(id, shop) + ' · ' + shopkeeperProfiles[shop.name].owner + ' · ' + shopStatus(shop) +
        (shop.closed ? '' : ' · ' + shop.orders + tr(' jornades per a ') + shop.people)
      button.setAttribute('aria-label', button.title)
      button.setAttribute('aria-controls', 'shop-detail')
      const inspect = () => {
        shopDetail(detail, id, street, shop, s.sharing)
        showConnections(detail, shop, orders, history, layer)
        const related = order => order.from === shop.name || order.to === shop.name
        districtRoutes([...orders.filter(related), ...history.filter(related)], addresses)
      }
      if (button.getAttribute('aria-pressed') === 'true') selectedShop = inspect
      else button.setAttribute('aria-pressed', 'false')
      button.onclick = () => {
        for (const other of layer.children) other.setAttribute('aria-pressed', String(other === button))
        inspect()
        detail.scrollIntoView({ block: detail.offsetHeight > window.innerHeight ? 'start' : 'nearest' })
      }
    })
  }
  if (selectedShop) selectedShop()
  else districtRoutes(recent.length ? recent : orders, addresses)
}
