const avenues = {
  pipes: ['Llauneries', 80, ['Puig', 'Font', 'Vidal', 'Riu', 'Nou', 'Roca', 'Clau', 'Vall', 'Blau', 'Pou']],
  wood: ['Fusteries', 50, ['Soler', 'Pi', 'Oms', 'Bosc', 'Serra', 'Faig', 'Roure', 'Vila']]
}

// The shops represent groups of professionals, not new jobs.
// After a closure the same people compete for work through the remaining shops.
function streetPlan(s, id) {
  return s.market?.[id] ?? { open: 2, units: 2, dry: 0 }
}

function updateMarket(before, next) {
  const e = economy(next)
  next.market = {}
  for (const id of Object.keys(avenues)) {
    const t = e[id]
    let { open, units, dry } = streetPlan(before, id)
    const entrants = Math.ceil(Math.max(0, next[id] - before[id]) / 10)
    units += entrants
    open += entrants
    const viable = Math.max(1, Math.round(t.living / t.people * units))
    dry = open > viable && !entrants ? dry + 1 : 0
    let notice = entrants ? '+' + entrants + ' locals · promoció nova' : ''
    if (dry >= 3) {
      open--
      dry = 0
      notice = 'Tanca ' + avenues[id][2][open] + ' · tres mesos sense prou feina'
    } else if (!entrants && open < viable) {
      notice = 'Reobre ' + avenues[id][2][open]
      open++
    }
    next.market[id] = { open, units, dry, notice }
  }
}

function showMarket(s, e) {
  const map = el('market')
  map.replaceChildren()
  for (const [id, [title, , names]] of Object.entries(avenues)) {
    const { open, units, dry, notice } = streetPlan(s, id)
    const t = e[id]
    const strip = document.createElement('section')
    strip.className = 'avenue ' + id
    const label = document.createElement('strong')
    label.textContent = title + ' · ' + open + ' obertes · ' + t.orders + ' jornades per a ' + t.people + ' persones'
    const row = document.createElement('div')
    const detail = document.createElement('div')
    detail.setAttribute('aria-live', 'polite')
    detail.textContent = notice || (dry ? names[open - 1] + ' en risc · ' + dry + ' de 3 mesos amb ingressos insuficients' :
      (units - open) + ' locals buits · ' + (t.people - t.living) + ' persones per sota de 1.200 €')
    for (let i = 0; i < units; i++) {
      const shop = document.createElement('button')
      const closed = i >= open
      const risk = dry > 0 && i === open - 1
      shop.className = closed ? 'vacant' : risk ? 'risk' : ''
      shop.textContent = names[i]
      shop.setAttribute('aria-label', names[i] + (closed ? ', tancat' : risk ? ', en risc' : ', obert'))
      shop.onclick = () => {
        // Oldest shops keep their clients first; pooling divides orders proportionally.
        const share = total => Math.floor(total * (i + 1) / open) - Math.floor(total * i / open)
        const people = share(t.people)
        const orders = s.sharing ? share(t.orders) : Math.max(0, Math.min(people, t.orders - Math.floor(t.people * i / open)))
        detail.textContent = names[i] + ' · ' + (closed ? 'Es traspassa. Els professionals continuen buscant clients al barri.' :
          people + ' professionals · ' + orders + ' jornades assignades. ' +
          (s.sharing ? 'Repartiment cooperatiu.' : 'Els locals més antics tenen prioritat.'))
      }
      row.append(shop)
    }
    strip.append(label, row, detail)
    map.append(strip)
  }
}
