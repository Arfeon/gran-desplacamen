const el = id => document.getElementById(id)
const percent = n => Math.round(n * 100) + '%'
let state = initialState()
let selected = 'factory'
let previous = null

function showMap(s, e) {
  function pin(id, name, value, note, warning = false) {
    const button = el(id)
    button.textContent = name + '\n' + value
    button.style.color = warning ? 'var(--red)' : 'var(--gold)'
    button.setAttribute('aria-pressed', String(id === selected))
    if (id === selected) el('info').textContent = name + ' · ' + note
    button.onclick = () => {
      selected = id
      showMap(s, e)
    }
  }
  el('map').classList.toggle('strained', e.tension >= 45)
  pin('school', 'Escola', e.pupils + ' alumnes', s.course
    ? s.course.pipes + ' de llauneria i ' + s.course.wood + ' de fusteria. Acaben al torn ' + s.course.due + '.'
    : 'Cursos acabats. Tenir un títol no garanteix tenir clients.')
  pin('office', 'Oficines', s.office + ' llocs', 'De 100 llocs en queden ' + s.office + '. Menys sous al barri vol dir menys reformes als tallers.', s.office < 100)
  pin('factory', 'Fàbrica', s.factory + ' llocs', s.privateGate ? 'Accés restringit. La direcció té vigilància privada.' :
    'Toca els rètols per explorar el barri. Cada decisió avança un torn. La fàbrica va començar amb 100 llocs.')
  pin('square', 'Plaça', s.waiting + ' en atur', 'Sense feina: ' + s.waiting + '. Estudiant: ' + e.pupils +
    '. Amb ofici però sense prou ingressos: ' + (e.total - e.living - s.waiting - e.pupils) + '.', s.waiting > 0)
  function workshop(id, name) {
    const t = e[id]
    pin(id, name, t.people + ' / ' + t.orders, t.people + ' professionals per a ' + t.orders +
      ' jornades. Ocupació mitjana: ' + percent(t.hours) + '. En poden viure ' + t.living +
      (s.sharing ? '. Comandes compartides.' : '. Els veterans tenen prioritat.'), t.people > t.orders)
  }
  workshop('pipes', 'Llauners')
  workshop('wood', 'Fusters')
}

function showMetrics(s, e) {
  el('metrics').replaceChildren()
  function metric(label, value, max, tone, unit) {
    const name = document.createElement('span')
    name.textContent = label
    const number = document.createElement('b')
    number.textContent = value + unit
    number.style.color = 'var(--' + tone + ')'
    const bar = document.createElement('meter')
    bar.setAttribute('aria-label', label)
    bar.style.setProperty('--tone', number.style.color)
    bar.max = max
    bar.value = value
    el('metrics').append(name, number, bar)
  }
  metric(s.margin < 0 ? 'Pèrdues' : 'Benefici empresarial', Math.abs(s.margin), 100, s.margin < 0 ? 'red' : 'mint', ' M€')
  metric('Fons públics', s.funds, 80, 'gold', ' M€')
  metric('Sou suficient', e.living, e.total, 'mint', ' / ' + e.total)
  metric('Tensió social', e.tension, 100, 'red', '%')
}

function voice(s, e) {
  if (s.turn < 3) return '«Abans programava. Ara estudio llauneria. El lloguer no espera que acabi el curs.»'
  if (s.sharing) return '«Ens repartim els encàrrecs. Amb el complement cobro el ' + percent(e.pipes.income) + ' del sou de referència.»'
  if (e.pipes.orders < 100) return '«Soc la vintena de la promoció. Aquesta setmana només m’han trucat per fer un pressupost.»'
  if (e.pipes.people > e.pipes.orders) return '«Jo ja tinc clients. Als del curs següent els van prometre el mateix que a mi.»'
  return s.turn === 3 ? '«Avui he cobrat la primera factura. Potser sí que me’n sortiré.»' :
    '«Aquesta setmana tinc l’agenda plena. Ja no em fa por mirar el compte.»'
}

function reset() {
  state = initialState()
  selected = 'factory'
  render()
}

function render() {
  const s = state
  const e = economy(s)
  const done = s.turn > 12
  el('role').textContent = done ? 'Balanç' : s.turn % 2 ? 'CEO' : 'Govern'
  el('turn').textContent = 'Torn ' + Math.min(s.turn, 12) + ' / 12'
  showMap(s, e)
  showMetrics(s, e)
  el('voice').textContent = 'La Laia · ' + voice(s, e)
  el('journal').replaceChildren(...s.history.map(entry => {
    const li = document.createElement('li')
    li.textContent = entry
    return li
  }))
  const actions = el('actions')
  actions.replaceChildren()
  function action(label, handler) {
    const button = document.createElement('button')
    button.textContent = label
    button.onclick = handler
    actions.append(button)
  }
  if (done) {
    el('label').textContent = 'El barri del Vapor · Final'
    el('title').textContent = (e.total - e.living) + ' persones sense prou ingressos'
    el('story').textContent = 'Al principi, 330 de 350 vivien del sou. Ara, ' + e.living + ' de ' + e.total +
      '. El benefici ha passat de 20 a ' + s.margin + ' M€.\n\n' +
      (previous ? 'Partida anterior: ' + previous : 'Qui ha pogut decidir com ens adaptem i qui n’ha pagat el preu?')
    previous = e.living + '/' + e.total + ' amb sou suficient i ' + s.margin + ' M€ de benefici.'
    action('Torna a jugar', reset)
  } else {
    const [title, text, ...choices] = decisions(s)
    el('label').textContent = 'El barri del Vapor · ' + (s.turn <= 4 ? 'La bretxa' : s.turn <= 8 ? 'La reconversió' : 'El repartiment')
    el('title').textContent = title
    const graduates = s.turn === 3 ? 'Primera promoció: ' + (e.pipes.living - 80) + ' de 20 amb feina. ' : ''
    el('story').textContent = graduates + text
    for (const choice of choices) action(choice[0], () => {
      state = advance(s, title, choice)
      selected = state.course ? 'school' : state.turn === 9 ? 'factory' : 'pipes'
      render()
      el('title').focus({ preventScroll: true })
      window.scrollTo(0, 0)
    })
  }
}

el('restart').onclick = () => {
  el('confirm').returnValue = 'cancel'
  el('confirm').showModal()
}
el('confirm').onclose = () => {
  if (el('confirm').returnValue === 'reset') reset()
}
render()
