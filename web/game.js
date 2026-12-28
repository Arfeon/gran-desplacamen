const el = id => document.getElementById(id)
const percent = n => Math.round(n * 100) + '%'
const deciders = { Direcció: 'la direcció', Govern: 'el Govern' }
let state = initialState()
let selected = 'office'
let scene = null
let role = ''
let previous = null
let moves = ''
let handlers = []
let replaying = false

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
      if (id === 'factory') openFactory(s, role)
      if (id === 'office') openOffice(s, role)
      if (id === 'square') openSquare(s, e, role)
      if (['school', 'pipes', 'wood'].includes(id)) openTrades(id, s, e, role)
    }
  }
  el('map').classList.toggle('strained', e.tension >= 45)
  showStreets(s, e)
  showMarket(s, e)
  pin('school', 'Escola ↗', e.pupils + ' alumnes', s.course
    ? s.course.pipes + ' de llauneria i ' + s.course.wood + ' de fusteria. Acaben al torn ' + s.course.due + '.'
    : 'Cursos acabats. Tenir un títol no garanteix tenir clients.')
  pin('office', 'Oficines ↗', s.office + ' llocs', 'De 100 llocs en queden ' + s.office + '. Menys sous al barri vol dir menys reformes als tallers.', s.office < 100)
  pin('factory', 'Fàbrica ↗', s.factory + ' llocs', s.privateGate ? 'La reixa del Vapor impedeix arribar al tauler. L’assemblea es reuneix al carrer.' :
    s.turn > 7 ? 'El taller del pati dona 12 jornades de llauneria. El tauler continua obert.' : 'Al pati del Vapor, la cooperativa comparteix eines i penja encàrrecs al tauler de la nau.')
  pin('square', 'Plaça ↗', s.waiting + ' en atur', 'Sense feina: ' + s.waiting + '. Estudiant: ' + e.pupils +
    '. Amb ofici però sense prou ingressos: ' + (e.total - e.living - s.waiting - e.pupils) + '.', s.waiting > 0)
  function workshop(id, name) {
    const t = e[id]
    const count = streetPlan(s, id).open
    pin(id, name + ' ↗', count === 1 ? '1 local' : count + ' locals', t.people + ' professionals per a ' + t.orders +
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
  metric(s.balance < 0 ? 'Deute de la Laia' : 'Estalvis de la Laia', Math.abs(s.balance), 5400, s.balance < 0 ? 'red' : 'mint', ' €')
  metric('Estrès de la Laia', s.stress, 100, 'red', '%')
}

function reset() {
  moves = ''
  role = ''
  state = initialState()
  scene = null
  selected = 'office'
  render()
}

// Clicks and replays share this path. A move is a role initial or an action number.
function perform(move) {
  const chosen = roles.find(name => name[0] === move)
  if (chosen) {
    if (el('role').disabled) return false
    moves = moves.replace(/[LDG]$/, '') + move
    role = chosen
    render()
    return true
  }
  const handler = handlers[move]
  if (!handler) return false
  moves += move
  handler()
  return true
}

function save() {
  el('resumed').textContent = ''
  el('saving').textContent = writeSave(moves, state)
    ? 'La partida es desa automàticament en aquest navegador. No s’envia enlloc.'
    : 'Aquest navegador no permet desar la partida. Si tanques la pàgina, la perdràs.'
}

function replay(saved) {
  replaying = true
  try {
    return [...saved.moves].every(perform)
  } catch {
    return false
  } finally {
    replaying = false
  }
}

function resume() {
  const saved = readSave()
  previous = null
  reset()
  if (!saved) return
  let notice = 'No s’ha pogut recuperar la partida desada. Comences de nou.'
  if (!saved.invalid && replay(saved)) {
    notice = fingerprint(state) === saved.check ? 'Partida recuperada. Continues on ho vas deixar.' :
      'El joc ha canviat des de l’última visita. Hem aplicat les teves decisions a la versió nova.'
    render()
  } else reset()
  el('resumed').textContent = notice
}

function render() {
  const s = state
  const e = economy(s)
  const done = s.turn > campaignMonths
  el('manifest').hidden = !!role
  el('metrics').hidden = !role
  el('role').value = role
  el('role').disabled = !!scene || done
  el('role').options[0].disabled = true
  const graduating = s.lives.graduation?.month === s.turn
  const priorMonth = scene && !scene.pending && !scene.voting && !graduating
  const month = Math.min(campaignMonths, priorMonth ? s.turn - 1 : s.turn)
  el('turn').textContent = 'Mes ' + month + ' / ' + campaignMonths
  if (!replaying) {
    showMap(s, e)
    showMetrics(s, e)
  }
  el('voice').textContent = ''
  el('echo').textContent = ''
  el('endings').replaceChildren()
  document.body.classList.toggle('street', !!scene)
  el('journal').replaceChildren(...s.history.map(journalEntry).reverse())
  const actions = el('actions')
  actions.replaceChildren()
  handlers = []
  function action(label, handler) {
    const move = String(handlers.push(handler) - 1)
    const button = document.createElement('button')
    button.textContent = label
    button.onclick = event => {
      if (event.detail > 1) return
      perform(move)
      save()
      el('title').focus({ preventScroll: true })
      if (window.innerWidth <= 760) el('label').scrollIntoView({ block: 'start' })
      else window.scrollTo(0, 0)
    }
    actions.append(button)
  }
  const me = role === 'Laia' ? 'Laia, ' + jobName(s).toLowerCase() : speakers[role]
  function page(label, title, story, voice = '') {
    el('label').textContent = label
    el('title').textContent = title
    el('story').textContent = story
    el('voice').textContent = voice
  }
  function choose(index, voting = false) {
    scene = (s.turn > 12 ? futureTurn : resolveTurn)(s, role, index, voting)
    state = scene.next
    if (!scene.pending) {
      const ripples = updateMarket(s, state)
      const notices = Object.entries(state.market).filter(([, street]) => street.notice)
        .map(([id, street]) => avenues[id][0] + ' · ' + street.notice)
      notices.push(...ripples)
      if (notices.length) {
        scene.echo = [scene.echo, ...notices].filter(Boolean).join('\n')
        state.history[state.history.length - 1] += '\n' + notices.join('\n')
      }
    }
    if (s.turn > 12) {
      selected = futureChoices(s).field === 'repairs' ? 'pipes' : 'wood'
      render()
      return
    }
    selected = ['office','pipes','factory','school','wood','pipes','factory','square','factory','wood','office','pipes'][s.turn - 1]
    if (s.turn === 5 || s.turn === 6) selected = state.trade
    if (s.turn === 7) selected = 'factory'
    else if (state.repairs > s.repairs) selected = 'pipes'
    if (s.turn !== 5 && state.furniture > s.furniture) selected = 'wood'
    render()
  }
  if (!role) {
    page('El barri del Vapor · 36 mesos', 'Qui vols ser?', 'Dilluns entra en servei l’assistent de comandes del Vapor. En Bernat, el director, té dues llistes de personal damunt la taula. A la conselleria, la Núria prepara un discurs sobre les feines que crearà la inversió. Encara no ha vist cap de les dues llistes.\n\nLa Laia programa la línia de muntatge. En Pau, el seu veí, tramita comandes a les oficines. Els dissabtes fan un videojoc sobre el barri. Avui, mentre dibuixaven el camí de casa a la fàbrica, a en Pau li ha arribat una convocatòria de recursos humans.',
      'Tria una mirada. Els altres actuaran pel seu compte. Pots canviar de rol al menú superior abans de cada decisió.')
    const descriptions = ['Laia · Arribar a final de mes', 'Direcció · Gestionar l’empresa', 'Govern · Decidir les polítiques']
    roles.forEach((name, i) => action(descriptions[i], () => {
      role = name
      render()
    }))
  } else if (scene?.talk) {
    const talk = scene.talk
    page('Conversa · ' + talk.from + ' → ' + (talk.to === 'Laia' ? me : talk.to), talk.title, talk.question,
      scene.response || 'Respon com a ' + talk.to + '. La conversa no consumeix cap mes.')
    if (scene.response) {
      action('Continua →', () => {
        scene = null
        render()
      })
    } else {
      talk.answers.forEach(([label, response], i) => action(label, () => {
        state = answerConversation(s, talk, i)
        scene = { ...scene, response: talk.to + ' · ' + label + '\n\n' + talk.from + ' · ' + response }
        render()
      }))
    }
  } else if (scene?.pending) {
    page('Parlament · Pendent de votació' + (role === 'Laia' ? ' · ' + me : ''), scene.headline, scene.line, scene.bill)
    action(s.turn === campaignMonths ? 'Veure la votació final' : 'Mes següent · Veure la votació', () => choose(scene.index, true))
  } else if (scene) {
    el('info').textContent = scene.impact
    el('echo').textContent = scene.echo
    page((scene.voting ? 'Votació' : 'Conseqüències') + ' · ' + (scene.actor === role ? 'La teva decisió' : me + ' · Decideix ' + deciders[scene.actor]),
      scene.headline, scene.line, scene.bill)
    const talk = s.turn <= 13 && conversation(s, role)
    action(talk ? 'Missatge · ' + talk.from + ' →' : done ? 'Veure el balanç' : scene.voting || graduating ? 'Continua →' : 'Mes següent →', () => {
      scene = talk ? { talk, voting: scene.voting } : null
      render()
    })
  } else if (done && replaying) {
    // The final render, after the replay, shows the ending once.
    return
  } else if (done) {
    const result = e.living + '/' + e.total + ' amb sou suficient · ' + s.margin + ' M€ de resultat · Laia: ' + s.balance + ' € i estrès ' + s.stress + '%'
    page('El barri del Vapor · Tres anys després', (e.total - e.living) + ' persones sense prou ingressos',
      'Abans: 330/350 amb sou suficient · 20 M€ de benefici · Laia: 1.800 € i estrès 22%.\n\nAra: ' + result +
      (previous ? '\n\nPartida anterior: ' + previous : ''),
      closingVoice(s, role, e))
    const heading = document.createElement('h2')
    heading.textContent = 'Què se n’ha fet, de cadascú?'
    el('endings').append(heading)
    const letters = lastWords(s)
    for (const [i, [name, text]] of epilogues(s, e).entries()) {
      const card = document.createElement('section')
      const title = document.createElement('h3')
      title.textContent = name
      card.append(title, text)
      if (letters[i]) {
        const note = document.createElement('p')
        note.textContent = letters[i]
        card.append(note)
      }
      el('endings').append(card)
    }
    previous = result
    action('Torna a jugar', reset)
  } else if (s.turn > 12) {
    const c = futureChoices(s, role)
    const actor = institution(s.turn)
    const worker = role === 'Laia'
    page(role + ' · Any ' + Math.ceil(s.turn / 12) + (worker ? ' · ' + jobName(s) : ''),
      c.title, c.text, actor + ' · ' + c.contract)
    if (!worker && role !== actor) action('Veure la decisió · ' + actor, () => choose(null))
    else (worker ? c.personal : c.policies).forEach(([label], i) => action(label, () => choose(i)))
  } else {
    const actor = institution(s.turn)
    const worker = role === 'Laia'
    const auto = !worker && role !== actor
    const [, , ...responses] = personalChoice(s)
    const employee = responses[automaticWorker(s)]
    const [title, text, ...choices] = worker ? personalChoice(s) : decisions({ ...s, ...employee[1] })
    const last = s.history.at(-1)?.split('\n')[1]
    page(worker ? 'Laia · ' + jobName(s) : speakers[role] + (auto ? ' · Decideix ' + deciders[actor] : ' · Tu decideixes'),
      title, worker ? text : perspective(s, role) + '\n\n' + text, worker ? perspective(s, role) : (last ? 'Fins ara · ' + last : ''))
    if (auto) action('Veure què decideix ' + deciders[actor], () => choose(null))
    else choices.forEach(([label], i) => action(label, () => choose(i)))
  }
}

// One foldable entry per month. The newest comes first and starts open.
function journalEntry(entry, i, entries) {
  const [title, ...lines] = entry.split('\n')
  const item = document.createElement('li')
  const month = document.createElement('details')
  const heading = document.createElement('summary')
  heading.textContent = monthLabel(i + 1) + ' · ' + title
  month.open = i === entries.length - 1
  month.append(heading, lines.join('\n'))
  item.append(month)
  return item
}

function jobName(s) {
  return { factory: 'Programadora', office: 'Suport tècnic', waiting: 'A l’atur',
    course: 'En formació', pipes: 'Llaunera', wood: 'Fustera' }[s.job]
}

function monthLabel(month) {
  return 'Mes ' + month
}

el('role').onchange = event => {
  perform(event.target.value[0])
  save()
}

el('restart').onclick = () => {
  el('confirm').returnValue = 'cancel'
  el('confirm').showModal()
}
el('confirm').onclose = () => {
  if (el('confirm').returnValue !== 'reset') return
  reset()
  save()
}
// Keep a second tab from overwriting newer progress with its older moves.
window.addEventListener('storage', event => {
  if (event.key === saveKey || event.key === null) resume()
})
resume()
