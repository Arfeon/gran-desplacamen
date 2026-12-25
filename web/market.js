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
    let notice = entrants ? '+' + entrants + (entrants === 1 ? ' local' : ' locals') + ' · promoció nova' : ''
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

// Coordinates are percentages of the square neighbourhood painting.
const shopSites = {
  pipes: [[15, 91], [25, 87.5], [35, 91], [5, 94.5], [45, 94.5],
    [6, 79], [16, 76], [26, 73], [6, 48], [16, 45]],
  wood: [[85, 91], [75, 87.5], [65, 91], [95, 94.5], [55, 94.5]]
}

function shopLoad(t, i, open, sharing) {
  const share = total => Math.floor(total * (i + 1) / open) - Math.floor(total * i / open)
  const people = share(t.people)
  const remaining = t.orders - Math.floor(t.people * i / open)
  const orders = sharing ? share(t.orders) : Math.max(0, Math.min(people, remaining))
  return { people, orders }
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
  </svg><span aria-hidden="true"></span>`
  el('shopfronts').append(shop)
  return shop
}

function showMarket(s, e) {
  const layer = el('shopfronts')
  const summary = el('market-summary')
  const detail = el('shop-detail')
  summary.replaceChildren()
  detail.textContent = 'Toca un taller per veure qui s’emporta la feina. Menys llum, menys encàrrecs.'
  if (s.turn === 1 && layer.childElementCount > 4) layer.replaceChildren()
  for (const [id, [title, , names]] of Object.entries(avenues)) {
    const { open, units, dry, notice } = streetPlan(s, id)
    const t = e[id]
    const line = document.createElement('div')
    line.className = id
    line.textContent = title + ' · ' + open + ' obertes · ' + t.orders + ' jornades per a ' + t.people + ' persones'
    if (notice || dry) line.textContent += ' · ' + (notice || names[open - 1] + ' en risc (' + dry + '/3)')
    summary.append(line)
    for (let i = 0; i < units; i++) {
      const key = id + '-' + i
      const shop = el(key) || buildShop(id, i)
      shop.id = key
      const closed = i >= open
      const risk = dry > 0 && i === open - 1
      const { people, orders } = closed ? { people: 0, orders: 0 } : shopLoad(t, i, open, s.sharing)
      const status = closed ? 'tancat' : risk ? 'en risc' : orders < people ? 'poca feina' : 'obert'
      const name = (id === 'wood' ? 'Fusteria ' : 'Llauneria ') + names[i]
      shop.classList.toggle('vacant', closed)
      shop.classList.toggle('risk', risk)
      shop.classList.toggle('quiet', orders < people || closed)
      shop.style.setProperty('--shut', closed ? 1 : risk ? dry / 3 : 0)
      shop.querySelector('span').textContent = closed ? '×' : risk ? '!' : ''
      shop.title = name + ' · ' + status + (closed ? '' : ' · ' + orders + ' jornades per a ' + people)
      shop.setAttribute('aria-label', shop.title)
      shop.setAttribute('aria-pressed', 'false')
      shop.onclick = () => {
        for (const other of layer.children) other.setAttribute('aria-pressed', String(other === shop))
        detail.textContent = name + ' · ' + (closed ? 'Es traspassa. La gent que hi treballava continua buscant clients al barri.' :
          orders + ' jornades per a ' + people + ' professionals. ' +
          (s.sharing ? 'La cooperativa reparteix la feina.' : 'Els més antics conserven la clientela.') +
          (risk ? ' Si no remunta, tancarà d’aquí a ' + (3 - dry) + (dry === 2 ? ' mes.' : ' mesos.') : ''))
      }
    }
  }
}
