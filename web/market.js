const avenues = {
  pipes: ['Llauneries', 80, ['Puig', 'Font', 'Vidal', 'Riu', 'Nou', 'Roca', 'Clau', 'Vall', 'Blau', 'Pou']],
  wood: ['Fusteries', 50, ['Soler', 'Pi', 'Oms', 'Bosc', 'Serra', 'Faig', 'Roure', 'Vila']]
}

// The same person keeps the lease through a closure and a possible return.
const shopkeeperProfiles = {
  Puig: {
    owner: 'Mercè Puig',
    stake: 'Fa trenta anys que tinc les claus de mig barri per si hi ha una fuita. Vaig hipotecar el pis per comprar els baixos.',
    strain: 'Avui he anat a tornar unes claus. M’han dit que posaran una galleda fins que cobrin.',
    loss: 'Torno les claus una per una. La hipoteca del pis la continuo pagant.',
    return: 'Tres comunitats m’han avançat la quota de manteniment. Ja torno a tenir claus al calaix.'
  },
  Font: {
    owner: 'Biel Font',
    stake: 'El meu germà i jo fèiem guàrdies alternes. Li vaig comprar la seva meitat a terminis perquè pogués plegar.',
    strain: 'Ara faig totes les nits. El telèfon, en canvi, dorm.',
    loss: 'Demano al meu germà que em deixi ajornar els terminis. Feia mesos que no sopàvem junts.',
    return: 'El meu germà ha tornat a posar-hi diners. Aquest cop hem escrit qui fa les nits.'
  },
  Vidal: {
    owner: 'Sílvia Vidal',
    start: 'Pago una veïna perquè cuidi la mare mentre treballo.',
    stake: 'Cuidava la mare als matins. He començat a pagar una veïna perquè em cobreixi mentre faig instal·lacions.',
    strain: 'La veïna ja ha arribat i encara no sé si avui sortiré a fer cap servei.',
    loss: 'Torno a cuidar la mare tot el matí. La veïna també perd un sou.',
    return: 'Una bestreta dels clients paga l’arrencada. La veïna ara només pot venir els dimarts.'
  },
  Riu: {
    owner: 'Jordi Riu',
    start: 'Tota la indemnització és a la furgoneta del riu blau.',
    stake: 'Quan em van acomiadar vaig gastar la indemnització en una furgoneta. La meva filla hi va pintar el riu blau de la porta.',
    strain: 'He fet una foto de la furgoneta per vendre-la. Encara no he penjat l’anunci.',
    loss: 'Venc la furgoneta. La meva filla em pregunta si el comprador deixarà el riu blau.',
    return: 'Els socis hi han posat diners. Ara lloguem la furgoneta per hores. El riu blau és al rètol.'
  },
  Nou: {
    owner: 'Samira Benali',
    start: 'He avançat la fiança de tots els companys del curs.',
    stake: 'Al curs ens asseiem al mateix banc. Per obrir el taller Nou vaig avançar la fiança de tot el grup.',
    strain: 'Al grup del curs tots enviem ofertes. Avui hem enviat la mateixa tres vegades.',
    loss: 'Descompten els rebuts pendents de la fiança. Al grup, ningú no sap com tornar-me els diners.',
    return: 'Hem tornat a fer una col·lecta. Aquesta vegada cadascú ha pagat la seva part de la fiança.'
  },
  Roca: {
    owner: 'Cesc Roca',
    start: 'He deixat el torn de nit. Avui sopo amb els nens.',
    stake: 'Vaig deixar el torn de nit del magatzem per treballar de dia i poder sopar amb els nens.',
    strain: 'He tornat a mirar si busquen gent de nit. Ho faig quan els nens ja dormen.',
    loss: 'M’apunto a la llista de suplents del magatzem. Deixo els sopars fets per si em truquen.',
    return: 'Amb un préstec petit torno a obrir. No he esborrat el número del magatzem.'
  },
  Clau: {
    owner: 'Aina Mas',
    start: 'La tieta m’ha avalat per comprar el detector de fuites.',
    stake: 'La tieta va avalar el crèdit per comprar la càmera que troba fuites sense haver de picar paret.',
    strain: 'Una clienta m’ha preguntat quant costa no arreglar-ho.',
    loss: 'Retorno la càmera al proveïdor. Truco a la tieta abans que ho faci el banc.',
    return: 'Una altra colla comparteix el cost del local. La càmera la demanem en préstec.'
  },
  Vall: {
    owner: 'Nil Vall',
    start: 'He canviat el pis per una habitació per pagar el local.',
    stake: 'He canviat el pis de lloguer per una habitació per poder pagar el local.',
    strain: 'Cada cop que transfereixo el lloguer del taller penso en el balcó que tenia.',
    loss: 'Deixo les eines sota el llit de l’habitació. Encara no em puc permetre tornar a viure sol.',
    return: 'Un soci nou paga l’entrada. Per fi puc treure les eines de casa.'
  },
  Blau: {
    owner: 'Mei Chen',
    start: 'Els estalvis del màster són aquí, en recanvis.',
    stake: 'Vaig posar els estalvis del màster en una botiga de recanvis i un petit servei de reparacions.',
    strain: 'Fa dies que em demanen peces i m’expliquen que ja s’ho faran ells.',
    loss: 'Liquido els recanvis a pes. Demano si encara soc a temps de sol·licitar una beca.',
    return: 'El distribuïdor em deixa pagar a noranta dies. Ja no omplo tots els prestatges.'
  },
  Pou: {
    owner: 'Òscar Pou',
    start: 'He avançat la fiança per ser a peu d’obra.',
    stake: 'Vaig demanar diners per a la fiança d’un local a prop de les obres dels pisos nous.',
    strain: 'Des del taulell veig passar les furgonetes de la contractista. Cap no s’atura.',
    loss: 'Perdo la fiança. Reparteixo targetes a peu d’obra per si necessiten un reforç.',
    return: 'Una bestreta per instal·lar comptadors em permet tornar. Ara pago mes a mes.'
  },
  Soler: {
    owner: 'Roser Soler',
    stake: 'Vaig heretar la fusteria del pare i el préstec de la serra. Encara hi ha les nostres alçades marcades al bastiment.',
    strain: 'He deixat de comprar fusta per avançat. Treballo amb els retalls que guardava el pare.',
    loss: 'Entrego la serra per cobrir part del préstec. Abans de marxar, calco les ratlles del bastiment.',
    return: 'Una cooperativa hi posa una serra de segona mà. Les ratlles encara hi són.'
  },
  Pi: {
    owner: 'Damià Pi',
    stake: 'Faig finestres des dels setze anys. Vaig ajornar la jubilació per pagar la màquina nova a terminis.',
    strain: 'Avui he reparat dues frontisses. Havia pressupostat sis finestres.',
    loss: 'La financera s’endú la màquina. Faig números per saber quan em podré jubilar.',
    return: 'Dos antics aprenents han comprat una participació. Hem pactat una data perquè jo pugui plegar.'
  },
  Oms: {
    owner: 'Irene Oms',
    start: 'Ens hem gastat l’entrada del pis en eines.',
    stake: 'Vaig aprendre a fer taules a l’escola d’oficis. La meva parella i jo vam gastar l’entrada del pis a equipar el taller.',
    strain: 'A casa hem deixat de mirar pisos. A la feina encara tinc oberta la pestanya.',
    loss: 'Torno a casa amb la taula de mostra. Per passar pel passadís ens hem de posar de costat.',
    return: 'Un restaurant ha avançat la meitat de la comanda. Ha triat la taula que teníem al passadís.'
  },
  Bosc: {
    owner: 'Adrià Bosc',
    start: 'Hem deixat les feines de cap de setmana per fer mobles.',
    stake: 'Dues companyes del curs i jo vam deixar les feines de cap de setmana per fer mobles a mida. Vaig ser jo qui les va convèncer.',
    strain: 'Avui ens hem presentat tots tres al mateix pressupost sense saber-ho.',
    loss: 'Ajudo les companyes a recuperar els torns del cap de setmana. Per a mi no en queda cap.',
    return: 'Una de les companyes hi torna amb estalvis. L’altra prefereix conservar els torns.'
  },
  Serra: {
    owner: 'Mar Serra',
    start: 'Els pares m’han pagat la instal·lació del garatge.',
    stake: 'He convertit el garatge de casa en un taller de restauració. Els meus pares han pagat la instal·lació elèctrica.',
    strain: 'M’han deixat una cadira per arreglar. La resta del joc, diuen, ja ho faran l’any que ve.',
    loss: 'Buido el garatge. Continuo tornant diners als pares quan em surt alguna feina.',
    return: 'Una associació compra una part de les eines i comparteix el garatge. Ara obrim per torns.'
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
  ['Riu', 'Oms', 64, 'En Jordi ha encarregat a la Irene uns calaixos per a la cuina.',
    'En Jordi anul·la la reforma. La Irene ja havia tallat els fronts a mida. A casa tornen a fer números per al pis.'],
  ['Oms', 'Font', 85, 'La Irene compta amb en Biel per instal·lar una pica al taller.',
    'La Irene torna les claus i cancel·la la pica. En Biel mira els tubs tallats i pensa en el termini que deu al seu germà.'],
  ['Vidal', 'Soler', 42, 'La Sílvia ha demanat a la Roser una barana per a la mare.',
    'La Sílvia no pot pagar la barana. La Roser li porta un passamà que guardava al magatzem. La fusta nova va a càrrec seu.'],
  ['Nou', 'Pi', 75, 'La Samira ha encarregat a en Damià un aparador a mida.',
    'La Samira deixa el local sense estrenar l’aparador. En Damià paga el vidre. Hi duu gravat el nom d’un negoci que ja no existeix.'],
  ['Roca', 'Bosc', 48, 'En Cesc ha promès una llitera als nens. L’Adrià ja en té les mides.',
    'En Cesc ajorna la llitera. L’Adrià es queda els taulons perforats i pregunta si hi ha torns de diumenge.'],
  ['Clau', 'Serra', 52, 'L’Aina ha demanat a la Mar que restauri l’armari de la tieta.',
    'L’Aina reserva els diners per al crèdit. La Mar paga les frontisses especials i aquest mes torna menys diners als pares.'],
  ['Bosc', 'Puig', 56, 'L’Adrià ha reservat amb la Mercè la instal·lació d’un rentamans.',
    'L’Adrià cancel·la el rentamans. La Mercè paga les peces i agafa dues guàrdies més.'],
  ['Serra', 'Font', 36, 'La Mar ha demanat a en Biel un desguàs per al garatge.',
    'La Mar deixa el garatge com estava. En Biel assumeix el cost del material i torna a fer guàrdies.'],
  ['Puig', 'Pi', 60, 'La Mercè vol que en Damià li canviï les finestres del menjador.',
    'La Mercè ha de prioritzar la hipoteca. En Damià es queda els marcs tallats i ajorna una altra vegada la jubilació.'],
  ['Font', 'Soler', 58, 'En Biel ha encarregat a la Roser una taula per als sopars de família.',
    'En Biel cancel·la la taula. La Roser assumeix el cost del sobre i torna a treballar amb retalls.'],
  ['Soler', 'Puig', 50, 'La Roser ha demanat a la Mercè un circuit nou per a la caldera.',
    'La Roser anul·la l’obra. La Mercè es queda els tubs i ajorna una reparació a casa seva.'],
  ['Pi', 'Font', 45, 'En Damià vol adaptar la dutxa de casa amb l’ajuda d’en Biel.',
    'En Damià ajorna la dutxa. En Biel paga el plat tallat a mida i retalla les despeses de casa.'],
  ['Vall', 'Oms', 38, 'En Nil ha encarregat a la Irene un llit amb calaixos per a l’habitació.',
    'En Nil cancel·la el llit. La Irene paga les guies i torna a tocar els estalvis del pis.'],
  ['Blau', 'Bosc', 44, 'La Mei vol que l’Adrià li faci prestatges per als recanvis.',
    'La Mei anul·la les lleixes. L’Adrià paga la fusta i busca feina per al dissabte.'],
  ['Pou', 'Serra', 40, 'L’Òscar ha demanat a la Mar un taulell per atendre els clients.',
    'L’Òscar cancel·la el taulell. La Mar es queda amb la peça tallada i demana temps als pares.']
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
      notices.push('Tanca ' + shop.name + ' · ' + story.owner + ': «' + closureLine(shop) + '»')
    }
  }
  for (let i = 0; i < entrants; i++) {
    const shop = newShop(id, shops.length, month)
    shops.push(shop)
    const story = shopkeeperProfiles[shop.name]
    notices.push('Obre ' + shop.name + ' · ' + story.owner + ': «' + story.start + '»')
  }
  const active = shops.filter(shop => !shop.closed)
  // Reopen only when demand recovers, never on the closing month.
  const vacant = shops.find(shop => shop.closed && month - shop.closedAt >= 3)
  if (vacant && !entrants && trade.orders >= trade.people && active.every(shop => !shop.losses)) {
    Object.assign(vacant, newShop(id, shops.indexOf(vacant), month), { loyalty: 0 })
    active.push(vacant)
    const story = shopkeeperProfiles[vacant.name]
    notices.push('Reobre ' + vacant.name + ' · ' + story.owner + ': «' + story.return + '»')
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
      const combined = lost.length > 1 ? 'En total, ' + lost.length + ' anul·lacions al taller: ' + shop.materials + ' €. ' : ''
      const outcome = shop.cash <= 0
        ? (shop.cash + shop.materials > 0 ? 'Sense les anul·lacions del mes, el taller hauria pogut continuar.' : 'Ja no hi havia prou caixa per continuar.')
        : shop.net >= 0 ? 'El taller cobreix el cost sense tocar la reserva.' :
          'El taller recorre a la reserva. Hi queden ' + shop.cash + ' €.'
      for (const order of lost) order.outcome = combined + outcome
    }
    shop.losses = shop.net < 0 ? shop.losses + 1 : 0
    shop.loyalty = Math.max(0, Math.min(7, shop.loyalty + (shop.orders >= shop.people ? 1 : -1)))
    if (shop.cash <= 0) notices.push(shop.name + ' es queda sense caixa. Tancarà el mes vinent.')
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
  if (dismissed) news.push(dismissed + ' persones dels tallers que tanquen tornen a la cua de l’atur.')
  const last = before.district || initialDistrict
  const { empty, luxury } = next.district
  if (luxury > last.luxury) news.push([
    '', 'Al Vapor substitueixen els finestrals de direcció per vidre tintat.',
    'S’inaugura la segona torre del Vapor. La recepció té un jardí privat.',
    'A la terrassa de direcció estrenen piscina. Des del carrer només se’n veu la llum blava.'
  ][luxury])
  if (empty > last.empty && empty === 1) news.push('Al carrer del Rec, una família torna les claus. La bústia encara duu el cognom.')
  if (empty > last.empty && empty % 3 === 0) news.push([
    '', 'La merceria del Rec penja el cartell de lloguer. A dalt, al primer, encara hi ha una faldilla pendent de fer la vora.',
    'La fruitera deixa de venir al Rec. Les últimes caixes les reparteix entre les veïnes.',
    'El forn del Rec abaixa la persiana. Demà el pa s’haurà d’anar a buscar a la rambla.',
    'Tanca el darrer local del Rec. A la nit, els dotze pisos són a les fosques.'
  ][empty / 3])
  if (empty < last.empty) news.push(last.empty % 3 === 0
    ? 'Torna una família al Rec. En un dels baixos han tret el cartell de lloguer i tornen a obrir.'
    : 'Hi ha llum en un altre pis del Rec. Aquest vespre han pujat un matalàs per l’escala.')
  return news
}

function rippleText(order) {
  return order.from + ' → ' + order.to + ' · ' + order.consequence + ' Material perdut: ' + order.cost + ' €. ' + order.outcome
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
  return (id === 'wood' ? 'Fusteria ' : 'Llauneria ') + shop.name
}

function shopStatus(shop) {
  if (shop.closed) return 'Tancat'
  if (shop.cash <= 0) return 'Tancament imminent'
  if (shop.losses) return 'En pèrdues'
  if (shop.fee < 30) return 'En oferta'
  return shop.orders < shop.people ? 'Amb hores lliures' : 'Ple'
}

function closureLine(shop) {
  if (shop.firstClosure === shop.closedAt) return shopkeeperProfiles[shop.name].loss
  return 'Hem tornat a tancar. Aquest cop hem aguantat ' + (shop.closedAt - shop.since) + ' mesos.'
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
    add('Mes ' + shop.firstClosure, story.loss)
    if (shop.firstClosure !== shop.closedAt) add('Mes ' + shop.closedAt, 'Hem hagut de tornar a tancar.')
    if (!shop.closed) add('Mes ' + shop.since, story.return)
  }
  if (!shop.closed && !shop.closedAt && shop.losses) add('Ara', story.strain)
  return voice
}

function shopDetail(detail, id, street, shop, sharing) {
  const title = document.createElement('strong')
  title.textContent = shopName(id, shop) + ' · ' + shopStatus(shop)
  const accounts = document.createElement('div')
  accounts.className = 'accounts'
  const note = document.createElement('div')
  for (const [label, value] of [['Ingressos', shop.revenue], ['Cost fix', shop.rent], ['Resultat', shop.net], ['Caixa', Math.max(0, shop.cash)]]) {
    const cell = document.createElement('div')
    const amount = document.createElement('b')
    amount.textContent = value + ' €'
    if (value < 0) amount.className = 'deficit'
    cell.append(label, amount)
    accounts.append(cell)
  }
  if (shop.materials) {
    const expense = document.createElement('div')
    expense.className = 'deficit'
    expense.textContent = 'Descomptat del resultat: ' + shop.materials + ' € de material per encàrrecs anul·lats.'
    accounts.append(expense)
  }
  if (shop.closed) {
    title.textContent += ' · Últims comptes'
    note.textContent = 'Va abaixar la persiana el mes ' + shop.closedAt + ' després de ' + shop.losses +
      ' mesos seguits de pèrdues. ' + shop.people + ' professionals han hagut de buscar feina per altres vies.'
    detail.replaceChildren(title, workshopVoice(shop), accounts, note)
    return
  }
  const peers = street.shops.filter(other => !other.closed && other !== shop)
  const rival = peers.sort((a, b) => b.orders / b.people - a.orders / a.people)[0]
  const comparison = rival ? ' Al costat, ' + rival.name + ': ' + rival.orders + '/' + rival.people +
    ' a ' + rival.fee + ' €.' : ' És l’últim local obert.'
  const reason = shop.cash <= 0 ? 'Sense caixa. El mes vinent tanca.' :
    shop.losses ? 'Perd diners des de fa ' + shop.losses + (shop.losses === 1 ? ' mes.' : ' mesos.') :
    sharing ? 'La cooperativa reparteix les jornades.' : shop.fee < 30 ? 'La rebaixa ha cobert el cost fix.' :
    shop.since ? 'Va obrir el mes ' + shop.since + '.' : 'Ja tenia clients abans dels acomiadaments.'
  const rate = shop.fee < 30 ? ' Ha rebaixat la tarifa de 30 a ' : ' Cobra una tarifa de '
  note.textContent = reason + rate + shop.fee + ' € per jornada, a part del sou.' + comparison +
    (shop.payout ? ' Reparteix ' + shop.payout + ' € entre els socis i manté la reserva.' : '')
  title.textContent += ' · ' + shop.orders + ' jornades per a ' + shop.people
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
  el('rec-count').textContent = 'REC · ' + empty + ' pisos buits · ' + closed + ' locals buits'
  el('vapor-level').textContent = ['VAPOR · Oficines', 'VAPOR · Vidre nou', 'VAPOR · Dues torres', 'VAPOR · Piscina'][luxury]
}

function districtLife(s, e, market) {
  showRec(s)
  const { empty, luxury } = s.district || initialDistrict
  el('district-contrast').textContent = 'Carrer del Rec: ' + empty + ' de 12 pisos buits i ' +
    Math.floor(empty / 3) + ' de 4 locals sense negoci. Vapor: ' + s.margin + ' M€ de resultat · ' +
    ['seu original', 'façana de vidre', 'segona torre i jardí privat', 'piscina a la terrassa'][luxury] + '.'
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
  const mood = scene.rally ? 'PROTESTA A LA RAMBLA' :
    stalls < 3 ? 'PERSIANES ABAIXADES' : stalls < 5 ? 'MENYS CLIENTS' : 'MERCAT OBERT'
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
  office.textContent = 'ATUR'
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
  el('district-report').textContent = stalls + ' de 5 parades obertes a la rambla · ' +
    s.waiting + ' persones a l’atur · ' + (s.factory + s.office) + ' llocs a la fàbrica i les oficines.'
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
    link.textContent = order.month ? 'Mes ' + order.month + ' · ' + rippleText(order) :
      order.from + ' → ' + order.to + ' · ' + order.promise
    link.textContent += ' Veure ' + other + ' ↗'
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
  el('district-count').textContent = (month ? 'Balanç M' + month : 'Inici') + ' · ' + open + ' oberts · ' +
    (shops.length - open) + ' tancats'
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
  detail.textContent = 'Toca un taller per conèixer qui hi ha al darrere. Barra: feina coberta · %: rebaixa · !: pèrdues · ×: tancat.'
  const shock = document.createElement('div')
  shock.className = 'demand'
  const lost = e.wood.postponed + e.pipes.postponed
  shock.textContent = s.waiting + ' a l’atur · ' + (lost ?
    'Menys sous al barri: ' + lost + ' jornades ajornades per les famílies.' : 'Les famílies mantenen les comandes.')
  summary.append(shock)
  if (recent.length) {
    const warning = document.createElement('div')
    warning.className = 'deficit'
    warning.textContent = recent.map(order => order.from + ' → ' + order.to + ' −' + order.cost + ' €').join(' · ')
    summary.append(warning)
  }
  const endings = (s.contracts || []).filter(job => job.until < s.turn + 4 && job.until <= campaignMonths)
  if (endings.length) {
    const forecast = document.createElement('div')
    forecast.className = 'demand'
    forecast.textContent = 'Obres que s’acaben aviat: ' + endings.sort((a, b) => a.until - b.until)
      .map(job => job.order + ' −' + job.days + ' (mes ' + job.until + ')').join(' · ')
    summary.append(forecast)
  }
  let selectedShop
  for (const id of Object.keys(avenues)) {
    const street = market[id]
    const t = e[id]
    const line = document.createElement('div')
    line.className = id
    line.textContent = avenues[id][0] + ' · ' + street.open + ' locals · ' + t.orders + ' jornades per a ' + t.people +
      (street.open ? '' : ' · Treballen pel seu compte')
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
        (shop.closed ? '' : ' · ' + shop.orders + ' jornades per a ' + shop.people)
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
