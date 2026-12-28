function factoryStories(s) {
  const life = s.lives
  const control = life.firstDismissal
    ? tr('El programa de la Laia continua funcionant. Quan van suprimir vint llocs, el seu era a la llista. A la pantalla encara hi surt el seu nom.')
    : s.lateCuts
      ? tr('El primer cop, la Laia va guanyar tres hores al dia. Amb la nova línia, ella i la Marta han perdut la feina. El programa continua en marxa.')
    : s.turn > 3
      ? tr('La direcció va convertir les tres hores que estalvia el programa en una jornada més curta. La Laia tanca el portàtil amb el mateix sou.')
      : tr('Laia · Quan el programa s’encalla, ho arreglo a mà. Si a la demostració només ensenyo la part que funciona, qui comptarà aquestes hores?')
  const line = s.lateCuts
    ? tr('La nova línia ha entrat sense conveni. La direcció ha suprimit trenta llocs i ha guanyat 20 M€. El banc d’eines de la Marta ha quedat buit.')
    : s.turn > 9
      ? (s.protection ? tr('El conveni ha protegit trenta llocs.') : tr('Tot i no tenir conveni, el consell ha triat reformar el taller en lloc de fer fora trenta persones.')) + tr(' La Marta continua al torn de tarda.')
      : s.turn > 3
        ? (life.firstDismissal ? tr('La demostració de la Laia va acabar amb vint acomiadaments i 15 M€ més de benefici.') : tr('La plantilla ha conservat els cent llocs. Avui, el torn plega tres hores abans.'))
        : tr('La Marta ajusta les peces abans que passi el braç. Des de la sala de control, la Laia prova com escurçar el procés.')
  const coffee = life.martaLostJob
    ? (life.martaBack ? tr('La Marta ha tornat al Vapor, però ara resol incidències a les oficines. A les cinc ja no coincideix amb el torn de tarda.')
      : tr('La targeta de la Marta ja no obre la porta. Ha anul·lat la reforma del pis. El fuster del barri també ha perdut una feina.'))
    : life.firstDismissal
      ? tr('Marta · Encara faig dos cafès per costum. El de la Laia se’m refreda abans que recordi que ja no baixa.')
      : s.turn > 3 ? tr('Marta · Avui hem plegat amb sol. La Laia i jo hem fet el cafè a la plaça, com dèiem que faríem quan tinguéssim temps.')
        : tr('Marta · La Laia em diu que el programa ens estalviarà tres hores cada dia. Li he preguntat si ja sap de qui seran.')
  const access = s.privateGate ? tr('La reixa del pati és tancada. L’assemblea s’ha traslladat al carrer.')
    : s.turn > 7 ? tr('El pati continua obert. El nou taller ha donat dotze jornades als llauners.')
      : tr('La cooperativa penja els encàrrecs al tauler del pati. Aquí es troben els del torn i els veïns que busquen feina.')
  const vote = s.protection ? tr(' El Parlament ha blindat els trenta llocs en risc.')
    : s.turn > 8 ? tr(' No es va aprovar el conveni.') : life.organised ? tr(' En Pau ha reunit dues signatures més per al conveni.') : ''
  return {
    control: [s.job === 'factory' ? tr('Laia · Programació') : tr('La cadira de la Laia'), control],
    line: [s.factory + tr(' de 100 llocs · ') + (100 - s.factory) + tr(' perduts'), line],
    break: [tr('Descans · El cafè de les cinc'), coffee],
    union: [s.privateGate ? tr('Comitè · Sala buida') : tr('Comitè · Tauler del pati'), access + vote]
  }
}

function populateFactory(s) {
  const crew = el('crew')
  crew.replaceChildren()
  function place(x, y, height, className) {
    const item = document.createElement('div')
    item.className = className
    item.style.left = x / 1672 * 100 + '%'
    item.style.bottom = (941 - y) / 941 * 100 + '%'
    item.style.height = height / 941 * 100 + '%'
    item.style.setProperty('--delay', -(x % 41) / 10 + 's')
    crew.append(item)
    return item
  }
  function worker(x, y, frame, flip = false) {
    const item = place(x, y, 132, frame === 'walk' ? 'worker walking' : 'worker')
    if (frame !== 'walk') item.style.setProperty('--frame', frame * 100 / 3 + '%')
    const sprite = document.createElement('div')
    if (flip) sprite.style.scale = '-1 1'
    item.append(sprite)
  }
  function robot(x, y, flip = false) {
    const arm = place(x, y, 215, 'machine')
    if (flip) arm.classList.add('reverse')
    arm.innerHTML = `<svg viewBox="0 0 230 215" stroke="#291935" stroke-width="5" fill="#ee651e">
      <ellipse cx="46" cy="199" rx="45" ry="12" fill="#271c3266" stroke="none"/>
      <path d="M10 198v-19l33-11 38 11v19l-38 10z" fill="#494362"/>
      <path d="M10 179l33 9 38-9-38-11z" fill="#96859a"/>
      <path d="M23 179v-33h40v33q-18 9-40 0"/>
      <g class="shoulder">
        <path d="M30 150Q-9 58 86 43" fill="none" stroke-width="10"/>
        <path d="M21 142l47-101 37 15-46 104z"/>
        <path d="M29 135l42-87 10 5-40 90" fill="#ffb331" stroke="none"/>
        <circle cx="42" cy="149" r="23"/><circle cx="42" cy="149" r="12" fill="#635773"/>
        <g class="wrist">
          <path d="M80 66l96 36 11-27-95-42z"/>
          <path d="M94 41l87 37-6 10-86-34" fill="#ffbc46" stroke="none"/>
          <circle cx="85" cy="50" r="23"/><circle cx="85" cy="50" r="12" fill="#68617a"/>
          <path d="M169 93l15 30 14-7-8-30z" fill="#67617e"/>
          <circle cx="179" cy="87" r="15"/>
          <path d="M191 119l7 17" stroke-width="8"/>
          <path class="spark" d="M199 137l24-12-17 16 21 9-24-3 3 22-10-19-18 14 12-20-20-5z" fill="#ffffcd" stroke="#ffaf24" stroke-width="2"/>
        </g>
      </g>
    </svg>`
  }

  if (s.job === 'factory') worker(255, 353, 0)
  worker(1275, 335, 2)
  if (!s.lives.firstDismissal) worker(1460, 360, 3, true)
  if (!s.lateCuts) worker(1550, 375, 2, true)
  if (!s.lives.firstDismissal) worker(765, 443, 'walk')
  if (s.turn > 9) robot(1450, 498, true)
  if (s.turn > 3) robot(1060, 510)
  robot(671, 576)
  if (!s.lives.martaLostJob) worker(330, 700, 1)
  if (!s.lateCuts) worker(570, 809, 3, true)
  worker(650, 824, 'walk')
  if (!s.privateGate) {
    worker(1190, 869, 3)
    worker(1525, 895, 2, true)
  }
}

function openFactory(s, role) {
  populateFactory(s)
  openInterior(role, tr('Fàbrica'), el('production'), factoryStories(s), 'line')
}

function openInterior(role, name, floor, stories, initialZone) {
  const plant = el('plant')
  el('plant-title').textContent = 'El Vapor · ' + name
  for (const room of plant.querySelectorAll('.floor')) room.hidden = room !== floor
  const buttons = floor.querySelectorAll('[data-zone]')
  function select(zone) {
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.zone === zone))
    el('zone-title').textContent = stories[zone][0]
    el('zone-story').textContent = stories[zone][1]
  }
  for (const button of buttons) button.onclick = () => select(button.dataset.zone)
  el('plant-time').textContent = el('turn').textContent + (role ? ' · ' + tr(role) : '')
  function pause(still) {
    plant.classList.toggle('still', still)
    el('motion').textContent = still ? tr('Reprèn') : tr('Pausa')
  }
  pause(matchMedia('(prefers-reduced-motion: reduce)').matches)
  el('motion').onclick = () => pause(!plant.classList.contains('still'))
  select(initialZone)
  plant.showModal()
  plant.onclose = () => floor.querySelector('.occupants').replaceChildren()
}
