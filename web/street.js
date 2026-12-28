function streetScene(s, e) {
  const rally = s.turn === 8 || s.turn === 9 || s.lateCuts
  const slogan = s.lateCuts ? tr('30 ACOMIADATS') : s.protection ? tr('CONVENI!') : tr('NI UN MENYS')
  return {
    rally, slogan,
    crowd: rally ? 7 + Number(!!s.strike) * 2 + Number(!!s.lives.organised) * 2
      : s.lives.organised ? 4 : 0,
    queue: Math.ceil(s.waiting / 10),
    shifts: Math.ceil((s.factory + s.office) / 25),
    pressure: Math.min(1, e.tension / 75)
  }
}

// Coordinates mark each pedestrian's feet as percentages of the scene.
function citizen(layer, x, y, height, frame, route) {
  const actor = document.createElement('div')
  const sprite = document.createElement('div')
  const index = layer.childElementCount
  actor.className = 'pedestrian'
  actor.style.left = x + '%'
  actor.style.top = y + '%'
  actor.style.height = height + '%'
  actor.style.setProperty('--delay', -(index * 2.71 + 1) + 's')
  actor.style.setProperty('--frame', frame * 100 / 3 + '%')
  if (route) {
    const [endX, endY, duration] = route
    actor.classList.add('commuter')
    actor.style.setProperty('--dx', (endX - x) + 'cqw')
    actor.style.setProperty('--dy', (endY - y) + 'cqh')
    actor.style.setProperty('--duration', duration + 's')
    if (endX < x) sprite.style.scale = '-1 1'
    if (frame % 2) actor.classList.add('toolbox')
    if (frame > 1) sprite.style.filter = 'saturate(.6) brightness(.93)'
  }
  actor.append(sprite)
  layer.append(actor)
  return actor
}

function banner(actor, text) {
  const sign = document.createElement('span')
  sign.textContent = text
  actor.append(sign)
}

const mapMotion = document.getElementById('street-motion')
function pauseStreets(paused) {
  document.getElementById('streets').classList.toggle('still', paused)
  mapMotion.textContent = paused ? '▶' : 'Ⅱ'
  mapMotion.setAttribute('aria-label', (paused ? tr('Reprèn') : tr('Pausa', 2)) + tr(' el moviment del barri'))
}
pauseStreets(matchMedia('(prefers-reduced-motion: reduce)').matches)
mapMotion.onclick = () => pauseStreets(!el('streets').classList.contains('still'))

function showStreets(s, e) {
  const streets = el('streets')
  const scene = streetScene(s, e)
  const key = JSON.stringify(scene)
  if (streets.dataset.scene === key) return
  streets.dataset.scene = key
  streets.replaceChildren()
  const routes = [
    [20, 54, 40, 65], [90, 37, 68, 28], [15, 88, 42, 77], [86, 91, 56, 78]
  ]
  for (let i = 0; i < scene.shifts; i++) {
    const [x, y, endX, endY] = routes[i % 4]
    citizen(streets, x, y, 4.7, i % 4, [endX, endY, 8])
  }
  for (let i = 0; i < scene.queue; i++) citizen(streets, 67 + i * 2, 67 - i, 4.6, i % 4)
  if (scene.rally) {
    for (let i = 0; i < 6; i++) {
      const person = citizen(streets, 43 + i * 2.7, 76 + i % 2, 5, i % 4)
      if (i === 3) banner(person, scene.slogan)
    }
  }
}

function fillSquare(s, scene) {
  const layer = el('neighbours')
  layer.replaceChildren()
  el('plaza').style.setProperty('--pressure', scene.pressure)
  for (let i = 0; i < scene.shifts; i++) {
    const right = i % 2 === 0
    citizen(layer, right ? 31 : 77, 52, 11, i % 4, [55, 42, 9])
  }
  for (let i = 0; i < scene.queue; i++) {
    citizen(layer, 17 + 3.2 * i, 46 + 3.9 * i, 12 + i * .45, i % 4)
  }
  for (let i = 0; i < scene.crowd; i++) {
    const row = Math.floor(i / 6)
    const actor = citizen(layer, 47 + (i % 6) * 5 + row * 2, 65 + row * 9 + i % 2, 14, (i + 1) % 4)
    if (scene.rally && i === 1) banner(actor, scene.slogan)
    if (scene.rally && i === 5) banner(actor, tr('FEINA DIGNA'))
  }
  const patrons = scene.pressure > .8 ? 1 : scene.pressure > .4 ? 2 : 4
  for (let i = 0; i < patrons; i++) {
    const guest = citizen(layer, 79 + i * 5, 48 + i % 2 * 3, 11, i)
    if (i % 2 === 0) guest.firstChild.style.scale = '-1 1'
  }
  citizen(layer, -5, 80, 17, 1, [105, 99, 18])
  if (s.office + s.factory >= 160) citizen(layer, 105, 94, 16, 0, [-5, 76, 17])
}

function assemblyStory(s) {
  if (s.turn < 8) return s.petition
    ? tr('La Laia i en Pau han portat les signatures del bloc al ple. A la plaça encara hi ha qui s’atura a preguntar si arreglaran els baixants.')
    : tr('Al banc de la font, en Pau desplega la llibreta. És on els veïns queden per parlar del bloc abans d’anar al ple.')
  const meeting = s.privateGate ? tr('Amb el pati tancat, l’assemblea ha sortit al carrer. ') : tr('Des del taller del pati han baixat a la plaça. ')
  if (s.turn === 8) return meeting + tr('La nova línia posa trenta llocs en risc. Demanen a la Laia que expliqui què va passar amb el seu programa.')
  const voice = s.strike ? tr('La Laia ha parlat al piquet. ') : tr('La vaga ha arribat al Parlament sense el testimoni de la Laia. ')
  if (s.turn === 9) return voice + (s.protection ? tr('Han aprovat el conveni. La Marta pot tornar a casa sabent que demà tindrà torn.') : tr('No hi ha conveni. En Bernat encara pot aturar els acomiadaments.'))
  if (s.lateCuts) return voice + tr('El consell ha suprimit trenta llocs. La pancarta que demanava que no marxés ningú ara porta la xifra dels qui falten.')
  return (s.protection ? tr('El conveni ha protegit els trenta llocs.') : tr('La direcció ha reformat el taller en lloc d’acomiadar trenta persones.')) +
    (s.lives.organised ? tr(' El grup d’en Pau encara es troba aquí els dijous.') : tr(' Han plegat les pancartes. La Marta torna al torn de tarda.'))
}

function openSquare(s, e, role) {
  const scene = streetScene(s, e)
  fillSquare(s, scene)
  const below = e.total - e.living - s.waiting - e.pupils
  const queue = s.rehired ? tr('Han recuperat deu llocs de suport a les oficines.')
    : s.course && s.turn >= 5 ? tr('Vint persones han canviat la cua per l’aula. Han deixat de comptar com a aturades, però encara no tenen cap contracte.')
      : s.lateCuts ? tr('Després del segon acomiadament col·lectiu, trenta persones més han vingut a demanar hora.')
        : s.waiting ? tr('A la cua es reconeixen pel cordó de la targeta del Vapor. Alguns encara el porten posat.')
          : tr('Avui no hi ha cua. Això no vol dir que tothom arribi a final de mes.')
  const lost = 200 - s.office - s.factory
  const stories = {
    queue: [s.waiting + tr(' a l’atur · ') + e.pupils + tr(' en formació'), queue + tr(' Cada figura de la cua representa deu persones.')],
    shift: [s.factory + tr(' llocs a la fàbrica · ') + s.office + tr(' a les oficines'),
      lost ? tr('Al Vapor hi ha ') + lost + tr(' llocs menys que al gener. ') + (s.lives.pauBack ? tr('En Pau torna a entrar al Vapor, ara per resoldre incidències.') : tr('En Pau ja no travessa la plaça amb la Laia per anar a tramitar comandes.'))
        : tr('Cada matí en Pau i la Laia es troben al portal. Travessen la plaça junts. Al rellotge del Vapor, ell gira cap a les oficines i ella entra a la fàbrica.')],
    cafe: [tr('Tensió social · ') + e.tension + '%', below
      ? tr('Hi ha ') + below + tr(' persones amb ofici però sense prou ingressos. Al cafè, una parella comparteix un tallat i repassa els pressupostos que ningú no ha signat.')
      : tr('A la terrassa se senten culleretes i converses de torn. «Un cafè per a mi i un altre per a qui arribi tard.»')],
    rally: [scene.rally ? tr('Manifestació · Davant del Vapor') : tr('El banc de la font'), assemblyStory(s)]
  }
  openInterior(role, tr('Plaça'), el('plaza'), stories, scene.rally ? 'rally' : s.waiting ? 'queue' : 'shift')
}
