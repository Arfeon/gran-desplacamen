const el = id => document.getElementById(id)
const percent = n => Math.round(n * 100) + '%'
const deciders = { Direcció: tr('la direcció'), Govern: tr('el Govern') }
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
  pin('school', tr('Escola ↗'), e.pupils + tr(' alumnes'), s.course
    ? s.course.pipes + tr(' de llauneria i ') + s.course.wood + tr(' de fusteria. Acaben al torn ') + s.course.due + '.'
    : tr('Cursos acabats. Tenir un títol no garanteix tenir clients.'))
  pin('office', tr('Oficines ↗'), s.office + tr(' llocs'), tr('De 100 llocs en queden ') + s.office + tr('. Menys sous al barri vol dir menys reformes als tallers.'), s.office < 100)
  pin('factory', tr('Fàbrica ↗'), s.factory + tr(' llocs'), s.privateGate ? tr('La reixa del Vapor impedeix arribar al tauler. L’assemblea es reuneix al carrer.') :
    s.turn > 7 ? tr('El taller del pati dona 12 jornades de llauneria. El tauler continua obert.') : tr('Al pati del Vapor, la cooperativa comparteix eines i penja encàrrecs al tauler de la nau.'))
  pin('square', tr('Plaça ↗'), s.waiting + tr(' en atur'), tr('Sense feina: ') + s.waiting + tr('. Estudiant: ') + e.pupils +
    tr('. Amb ofici però sense prou ingressos: ') + (e.total - e.living - s.waiting - e.pupils) + '.', s.waiting > 0)
  function workshop(id, name) {
    const t = e[id]
    const count = streetPlan(s, id).open
    pin(id, name + ' ↗', count === 1 ? tr('1 local') : count + tr(' locals'), t.people + tr(' professionals per a ') + t.orders +
      tr(' jornades. Ocupació mitjana: ') + percent(t.hours) + tr('. En poden viure ') + t.living +
      (s.sharing ? tr('. Comandes compartides.') : tr('. Els veterans tenen prioritat.')), t.people > t.orders)
  }
  workshop('pipes', tr('Llauners'))
  workshop('wood', tr('Fusters'))
}

function showMetrics(s, e) {
  el('metrics').replaceChildren(...indicators(s, e).map(({ label, value, max, tone, unit, marks, alert, note }) => {
    const item = document.createElement('div')
    const name = document.createElement('span')
    name.textContent = label
    const number = document.createElement('b')
    number.textContent = unit.replace('{0}', value)
    number.style.color = 'var(--' + tone + ')'
    const track = document.createElement('div')
    track.className = 'track'
    const bar = document.createElement('meter')
    bar.setAttribute('aria-label', label)
    bar.style.setProperty('--tone', number.style.color)
    bar.max = max
    bar.value = value
    track.append(bar, ...marks.map(mark => {
      const limit = document.createElement('i')
      limit.style.left = mark / max * 100 + '%'
      return limit
    }))
    const hint = document.createElement('small')
    hint.textContent = note
    if (alert) hint.className = 'alert'
    item.append(name, number, track, hint)
    return item
  }))
}

function showChanges(changes) {
  el('changes').hidden = !changes.length
  el('changes').querySelector('ul').replaceChildren(...changes.map(({ text, good, reason }) => {
    const item = document.createElement('li')
    const change = document.createElement('b')
    change.textContent = text
    change.className = good ? 'better' : 'worse'
    item.append(change, ' · ' + reason)
    return item
  }))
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
    ? tr('La partida es desa automàticament en aquest navegador. No s’envia enlloc.')
    : tr('Aquest navegador no permet desar la partida. Si tanques la pàgina, la perdràs.')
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
  let notice = tr('No s’ha pogut recuperar la partida desada. Comences de nou.')
  if (!saved.invalid && replay(saved)) {
    notice = fingerprint(state) === saved.check ? tr('Partida recuperada. Continues on ho vas deixar.') :
      tr('El joc ha canviat des de l’última visita. Hem aplicat les teves decisions a la versió nova.')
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
  el('turn').textContent = tr('Mes ') + month + ' / ' + campaignMonths
  if (!replaying) {
    showMap(s, e)
    showMetrics(s, e)
    showChanges(scene?.changes || [])
  }
  el('voice').textContent = ''
  el('echo').textContent = ''
  el('endings').replaceChildren()
  document.body.classList.toggle('street', !!scene)
  el('journal').replaceChildren(...s.history.map(journalEntry).reverse())
  const actions = el('actions')
  actions.replaceChildren()
  handlers = []
  function action(label, handler, warnings = []) {
    const move = String(handlers.push(handler) - 1)
    const button = document.createElement('button')
    button.textContent = label
    for (const warning of warnings) {
      const line = document.createElement('small')
      line.textContent = warning
      button.append(line)
    }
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
      scene.changes = monthChanges(s, state)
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
  function options(choices) {
    const warnings = replaying ? [] : optionWarnings(s, role, choices.length)
    choices.forEach(([label], i) => action(label, () => choose(i), warnings[i]))
  }
  if (!role) {
    page(tr('El barri del Vapor · 36 mesos'), tr('Qui vols ser?'), tr('Dilluns entra en servei l’assistent de comandes del Vapor. En Bernat, el director, té dues llistes de personal damunt la taula. A la conselleria, la Núria prepara un discurs sobre les feines que crearà la inversió. Encara no ha vist cap de les dues llistes.\n\nLa Laia programa la línia de muntatge. En Pau, el seu veí, tramita comandes a les oficines. Els dissabtes fan un videojoc sobre el barri. Avui, mentre dibuixaven el camí de casa a la fàbrica, a en Pau li ha arribat una convocatòria de recursos humans.'),
      tr('Tria una mirada. Els altres actuaran pel seu compte. Pots canviar de rol al menú superior abans de cada decisió.'))
    const descriptions = [tr('Laia · Arribar a final de mes'), tr('Direcció · Gestionar l’empresa'), tr('Govern · Decidir les polítiques')]
    roles.forEach((name, i) => action(descriptions[i], () => {
      role = name
      render()
    }))
  } else if (scene?.talk) {
    const talk = scene.talk
    page(tr('Conversa · ') + talk.from + ' → ' + (talk.to === 'Laia' ? me : talk.to), talk.title, talk.question,
      scene.response || tr('Respon com a ') + talk.to + tr('. La conversa no consumeix cap mes.'))
    if (scene.response) {
      action(tr('Continua →'), () => {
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
    page(tr('Parlament · Pendent de votació') + (role === 'Laia' ? ' · ' + me : ''), scene.headline, scene.line, scene.bill)
    action(s.turn === campaignMonths ? tr('Veure la votació final') : tr('Mes següent · Veure la votació'), () => choose(scene.index, true))
  } else if (scene) {
    el('info').textContent = scene.impact
    el('echo').textContent = scene.echo
    page((scene.voting ? tr('Votació') : tr('Conseqüències')) + ' · ' + (scene.actor === role ? tr('La teva decisió') : me + tr(' · Decideix ') + deciders[scene.actor]),
      scene.headline, scene.line, scene.bill)
    const talk = s.turn <= 13 && conversation(s, role)
    action(talk ? tr('Missatge · ') + talk.from + ' →' : done ? tr('Veure el balanç') : scene.voting || graduating ? tr('Continua →') : tr('Mes següent →'), () => {
      scene = talk ? { talk, voting: scene.voting } : null
      render()
    })
  } else if (done && replaying) {
    // The final render, after the replay, shows the ending once.
    return
  } else if (done) {
    const result = e.living + '/' + e.total + tr(' amb sou suficient · ') + s.margin + tr(' M€ de resultat · Laia: ') + s.balance + tr(' € i estrès ') + s.stress + '%'
    page(tr('El barri del Vapor · Tres anys després'), (e.total - e.living) + tr(' persones sense prou ingressos'),
      tr('Abans: 330/350 amb sou suficient · 20 M€ de benefici · Laia: 1.800 € i estrès 22%.\n\nAra: ') + result +
      (previous ? tr('\n\nPartida anterior: ') + previous : ''),
      closingVoice(s, role, e))
    const heading = document.createElement('h2')
    heading.textContent = tr('Què se n’ha fet, de cadascú?')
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
    action(tr('Torna a jugar'), reset)
  } else if (s.turn > 12) {
    const c = futureChoices(s, role)
    const actor = institution(s.turn)
    const worker = role === 'Laia'
    page(tr(role) + tr(' · Any ') + Math.ceil(s.turn / 12) + (worker ? ' · ' + jobName(s) : ''),
      c.title, c.text, tr(actor) + ' · ' + c.contract)
    if (!worker && role !== actor) action(tr('Veure la decisió · ') + tr(actor), () => choose(null))
    else options(worker ? c.personal : c.policies)
  } else {
    const actor = institution(s.turn)
    const worker = role === 'Laia'
    const auto = !worker && role !== actor
    const [, , ...responses] = personalChoice(s)
    const employee = responses[automaticWorker(s)]
    const [title, text, ...choices] = worker ? personalChoice(s) : decisions({ ...s, ...employee[1] })
    const last = s.history.at(-1)?.split('\n')[1]
    page(worker ? 'Laia · ' + jobName(s) : speakers[role] + (auto ? tr(' · Decideix ') + deciders[actor] : tr(' · Tu decideixes')),
      title, worker ? text : perspective(s, role) + '\n\n' + text, worker ? perspective(s, role) : (last ? tr('Fins ara · ') + last : ''))
    if (auto) action(tr('Veure què decideix ') + deciders[actor], () => choose(null))
    else options(choices)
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
  return { factory: tr('Programadora'), office: tr('Suport tècnic'), waiting: tr('A l’atur'),
    course: tr('En formació'), pipes: tr('Llaunera'), wood: tr('Fustera') }[s.job]
}

function monthLabel(month) {
  return tr('Mes ') + month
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
