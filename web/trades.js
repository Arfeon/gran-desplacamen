const tradeRooms = {
  school: [tr('Escola d’oficis'), tr('Aules de llauneria i fusteria separades per un passadís')],
  pipes: [tr('Llauneria'), tr('Taller amb canonades, una caldera i un tauler d’encàrrecs')],
  wood: [tr('Fusteria'), tr('Taller amb una cadira a mig fer i un tauler d’encàrrecs')]
}

function prospects(s, e, id) {
  const count = s.course?.[id] ?? 0
  const { people, orders } = e[id]
  const last = s.lives.graduation?.[id]
  if (!count && !s.course && last?.graduates) {
    const change = last.previous + tr(' professionals + ') + last.graduates + tr(' titulats = ') + last.people + tr(' per a ') + last.orders + tr(' jornades.')
    return tr('Mes ') + s.lives.graduation.month + ' · ' + change +
      (people === last.people && orders === last.orders ? '' : tr(' Ara són ') + people + tr(' per a ') + orders + tr(' jornades.'))
  }
  if (!count) return tr('Aquesta promoció no té alumnes d’aquest ofici. Al barri hi ha ') + people + tr(' professionals per a ') + orders + tr(' jornades.')
  const gap = people + count - orders
  return tr('En començar el mes ') + s.course.due + tr(' hi haurà ') + (people + count) + tr(' professionals: els ') + people + tr(' actuals i ') + count + tr(' titulats nous. Amb les ') + orders + tr(' jornades d’avui, ') +
    (gap > 0 ? tr('en faltaran ') + gap + tr(' perquè tothom en tingui una.') : tr('n’hi haurà almenys una per persona.'))
}

function schoolStories(s, e) {
  const vote = s.lives.votes.find(v => v.month === 4)
  const admissions = s.turn < 3 ? tr('La primera promoció de llauneria acaba al mes 3. Abans de donar-los el diploma, la mestra els demana qui té un primer client.')
    : s.turn < 5 ? tr('Els vint llauners ja han sortit a buscar feina. Per al pròxim curs hi ha vint persones acomiadades i quaranta joves que esperen plaça. De moment només n’hi ha deu per ofici.')
      : (vote?.approved ? tr('El Parlament ha aprovat el finançament.') : tr('La proposta no ha arribat als 51 vots. Han quedat deu places per ofici.')) +
        (s.course ? tr(' Hi entren 20 persones de la cua de l’atur') + (e.pupils > 20 ? tr(' i ') + (e.pupils - 20) + tr(' joves de la llista d’espera') : '') + tr('. Cap plaça garanteix un contracte.') : tr(' La segona promoció ja ha sortit. Tria un ofici per comparar el dia dels diplomes amb la situació actual.'))
  const voice = !s.lives.pauTrade ? tr('A la pissarra hi ha dibuixat com es canvia un colze de coure. Al marge algú ha escrit: «Quant es cobra la primera visita?»')
    : s.lives.pauBack ? tr('Pau · He tornat al Vapor a resoldre incidències. Encara tinc la caixa d’eines sota el llit.')
      : s.lives.firstDismissal && s.lives.pauTrade === s.trade ? tr('Laia · En Pau em va guardar lloc el primer dia. Ens vam deixar els apunts. Ara, quan sona un telèfon, tots dos mirem si és el nostre.')
        : tr('Pau · Vaig triar ') + tr(s.lives.pauCourse) + tr('. El primer dia ens van donar una llista d’eines. Jo esperava que al darrere hi hagués una llista de clients.')
  return {
    bench: [tr('Llauneria'), s.course ? s.course.pipes + tr(' alumnes de llauneria') : tr('Llauneria · Després del curs'), prospects(s, e, 'pipes')],
    boardJobs: [tr('Fusteria'), s.course ? s.course.wood + tr(' alumnes de fusteria') : tr('Fusteria · Després del curs'), prospects(s, e, 'wood')],
    intake: [s.course ? tr('Matrícula') : tr('Promoció'), s.course ? e.pupils + tr(' alumnes · Cada figura representa 5 alumnes') : tr('Aules buides · Promoció del mes ') + s.lives.graduation.month, admissions],
    voices: [tr('Passadís'), tr('Entre classes'), voice]
  }
}

function workshopStories(s, e, id) {
  const t = e[id]
  const shortfall = Math.max(0, t.people - t.orders)
  const below = t.people - t.living
  const wood = id === 'wood'
  const extra = wood ? s.furniture : s.repairs
  const base = wood ? 60 : 100
  const lost = base + extra - t.orders
  const orders = tr('Al gener hi havia ') + base + tr(' jornades.') +
    (extra ? tr(' Balanç de comandes locals i automatització: ') + (extra > 0 ? '+' : '') + extra + tr(' jornades.') : '') +
    (lost ? tr(' Amb menys sous al Vapor, les famílies han ajornat ') + lost + tr(' jornades de feina.') : '')
  const pay = Math.round(t.income * 1500)
  const split = s.sharing
    ? (s.supplementEnded ? tr('Amb les hores repartides i sense el complement, cadascú cobra ') : tr('Amb les hores repartides i el complement del 25 %, cadascú cobra ')) + pay + tr(' € dels 1.500 € de referència. ') + (below ? tr('Falten ') + (1200 - pay) + tr(' € per arribar al mínim de 1.200 €.') : tr('Tothom arriba al mínim de 1.200 €.'))
    : tr('Els veterans tenen prioritat perquè conserven la clientela. ') + (below ? tr('Qui acaba de sortir de l’escola és qui més nota que falten encàrrecs.') : tr('Avui hi ha prou jornades per a tothom.'))
  const voice = s.lives.pauTrade === id && !s.course && !s.lives.pauBack
    ? 'Pau · ' + (s.lives.pauSecure ? tr('Avui m’han tornat a trucar. No era per demanar preu. Era per dir-me quan podia començar.') : s.sharing ? tr('Per fi tinc hores al taller. He fet els números dos cops. Encara em falten ') + (1200 - pay) + tr(' € per cobrir les despeses.') : tr('M’he passat el matí fent pressupostos. A la llibreta hi ha feina per a tres setmanes. De signats, cap.'))
    : s.job === id ? 'Laia · ' + (below ? tr('He reconegut la lletra del company que em va ensenyar a fer el primer pressupost. El seu era al costat del meu.') : tr('He pogut cobrar la feina. Feia dies que no obria la llibreta sense por.'))
      : wood ? tr('Al taulell hi ha una cadira per reparar. «Abans em preguntaven quan la tindria. Ara em pregunten si els sortiria més a compte esperar.»')
        : tr('Una veïna ha deixat una foto de la taca d’humitat. «Em pots fer dos preus? Un per arreglar-ho i un per aguantar fins al mes que ve.»')
  return {
    bench: [tr('Repartiment'), t.living + tr(' de ') + t.people + tr(' amb sou suficient · Ocupació mitjana: ') + percent(t.hours), split],
    boardJobs: [tr('Encàrrecs'), t.people + tr(' professionals · ') + t.orders + tr(' jornades'), tr('Cada barra representa 10 persones. En verd, les que arriben a 1.200 €. ') + orders],
    intake: [tr('Diplomes'), tr('De l’aula al taller'), prospects(s, e, id)],
    voices: [tr('Taulell'), shortfall ? tr('Falten ', 2) + shortfall + tr(' jornades per tenir-ne una per persona') : tr('Hi ha prou jornades per a tothom'), voice]
  }
}

function tradeLabel(layer, text, side) {
  const tag = document.createElement('div')
  tag.className = 'trade-label ' + side
  tag.textContent = text
  layer.append(tag)
}

function fillClassrooms(layer, s) {
  for (const [index, id] of ['pipes', 'wood'].entries()) {
    const pupils = s.course?.[id] ?? 0
    if (!s.course) {
      const { graduates, people, orders } = s.lives.graduation[id]
      const card = document.createElement('div')
      card.className = 'promotion ' + id
      card.textContent = (graduates ? '+' + graduates + tr(' titulats') : tr('Sense titulats nous')) +
        '\n' + people + tr(' professionals\n') + orders + tr(' jornades')
      layer.append(card)
    }
    for (let i = 0; i < pupils / 5; i++) {
      const row = Math.floor(i / 4)
      const pupil = citizen(layer, 10 + index * 50 + i % 4 * 9 + row * 1.5, 53 + row * 16, 16, (i + row + index) % 4)
      if (!index) pupil.firstChild.style.scale = '-1 1'
    }
    tradeLabel(layer, tradeRooms[id][0] + (s.course ? ' · ' + pupils : tr(' · Mes ') + s.lives.graduation.month), id)
  }
}

function fillWorkshop(layer, trade) {
  citizen(layer, 69, 41, 12, 1, [35, 42, 9])
  // The footprint below each group is split when only some earn enough.
  for (let i = 0; i < trade.people / 10; i++) {
    const row = Math.floor(i / 8)
    const covered = Math.max(0, Math.min(10, trade.living - i * 10))
    const actor = citizen(layer, 10 + i % 8 * 11 + row * 2, 60 + row * 23, 17, (i + row) % 4)
    if (covered) actor.classList.add('at-work')
    actor.classList.add('trade-group')
    actor.style.setProperty('--covered', covered * 10 + '%')
  }
  tradeLabel(layer, trade.living + tr(' amb sou suficient'), 'paid')
  tradeLabel(layer, (trade.people - trade.living) + tr(' per sota del mínim'), 'unpaid')
}

function openTrades(id, s, e, role) {
  const floor = el('trades')
  const layer = el('trainees')
  const [name, alt] = tradeRooms[id]
  const image = floor.querySelector('img')
  image.alt = alt
  image.src = new URL(id + '.png', el('map').querySelector('img').src).href
  const school = id === 'school'
  const stories = school ? schoolStories(s, e) : workshopStories(s, e, id)
  for (const button of floor.querySelectorAll('[data-zone]')) {
    button.textContent = stories[button.dataset.zone][0]
  }
  layer.replaceChildren()
  if (school) fillClassrooms(layer, s)
  else fillWorkshop(layer, e[id])
  const notes = Object.fromEntries(Object.entries(stories).map(([key, [, title, text]]) => [key, [title, text]]))
  openInterior(role, name, floor, notes, school ? 'intake' : 'boardJobs')
}
