function officeStories(s) {
  const { firstCuts, pauCourse, pauBack, martaBack } = s.lives
  const headcount = s.office + ' de 100 llocs · Cada taula representa 10 llocs'
  if (!firstCuts) return {
    orders: [headcount, 'Pau · He passat sis mesos ensenyant a l’assistent a tramitar comandes. Avui, per primer cop, he acabat abans de dinar. A les quatre tinc una reunió amb recursos humans.'],
    board: ['Bernat · Abans de la reunió', 'L’assistent fa la feina de quaranta persones. Puc estalviar 20 M€ en sous o recol·locar-ne vint i estalviar-ne vuit. Personal m’ha deixat les llistes de baixes de cap per avall.'],
    assistant: ['Assistent IA · En proves', 'En Pau llegeix cada comanda abans d’enviar-la. Quan corregeix una adreça, la pantalla diu «Comanda completada». No hi diu qui l’ha corregida.'],
    coffee: ['Júlia · Dos cafès', 'En Pau i jo sempre fem una porra sobre qui acabarà primer. Avui ha guanyat ell. M’ha guardat la cadira del costat.']
  }

  const returns = [pauBack && 'en Pau', martaBack && 'la Marta', s.job === 'office' && 'la Laia'].filter(Boolean)
  const team = returns.length ? ' A suport hi trobo ' + returns.join(' i ') + '.' : ''
  const losses = firstCuts === 40 ? 'Quatre taules buides.' : 'Han recol·locat vint persones. Dues taules buides.'
  const orders = s.rehired
    ? 'Júlia · Han tornat a ocupar una taula. Ara som deu més per revisar les comandes que la IA dona per bones.' + team
    : 'Júlia · ' + losses + ' La cadira d’en Pau ja no es mou. A la seva pantalla, les comandes continuen entrant i sortint.'
  const board = s.rehired ? 'El consell ha destinat 8 M€ a recuperar deu llocs de suport. Encara hi ha ' + (100 - s.office) + ' llocs menys que al gener.'
    : s.turn > 11 ? 'Les incidències continuen arribant. En lloc de recuperar deu llocs de suport, el consell ha triat una prima per als accionistes. El benefici puja 10 M€.'
      : 'Bernat · He signat ' + firstCuts + ' acomiadaments, entre ells el d’en Pau. Al consell he presentat un estalvi de ' + (firstCuts === 40 ? 20 : 8) + ' M€. Al full de càlcul no hi ha cap columna per a les hores de revisar errors.'
  const assistant = s.rehired ? 'L’assistent continua tramitant comandes. El nou equip resol les incidències. El primer encàrrec que rep és documentar com ho fa.'
    : s.turn >= 11 ? 'S’acumulen les incidències. Abans en Pau detectava els errors abans d’enviar la comanda. Ara és el client qui truca quan no li arriba el paquet.'
      : 'A les taules amb el distintiu «IA», les comandes es tramiten sense ningú a la cadira. Quan una adreça no quadra, l’avís salta a una taula ocupada.'
  const coffee = s.rehired ? 'Avui he pogut sortir a fer un cafè sense endur-me el mòbil. Quan he tornat, hi havia un correu amb el mateix assumpte que el d’en Pau: «Expliqueu-nos com ho feu».'
    : s.turn > 11 ? 'Han dit que no vindrà ningú. He tret el so del correu. Encara em sembla que el sento.'
      : s.turn >= 9 ? 'A la fàbrica parlen de la nova línia. Aquí ningú no en parla. Quan arriba una invitació sense assumpte, tots mirem qui més l’ha rebuda.'
        : pauCourse ? 'En Pau em passa una foto del curs de ' + pauCourse + '. Li escric «quina sort, començar de nou». Ho esborro. Fa tres nits que miro quant costa apuntar-m’hi.'
          : 'Ahir deia que la meva feina era diferent. Avui he trigat vint minuts a contestar un correu que deia «ens pots explicar pas a pas què fas?».'
  return {
    orders: [headcount, orders],
    board: ['Direcció · El cost de la decisió', board],
    assistant: ['Assistent IA · Comandes automàtiques', assistant],
    coffee: ['Júlia · A la pausa', coffee]
  }
}

function openOffice(s, role) {
  const desks = el('desks')
  const lost = (100 - s.office) / 10
  // Keep the same workstations empty across visits. Support reopens the last one.
  const vacancies = [6, 3, 0, 8].slice(0, lost)
  const staff = [2, 3, 1, 0, 2, 1, 0, 3, 1, 2]
  desks.replaceChildren()
  staff.forEach((person, i) => {
    const vacant = vacancies.includes(i)
    const anxious = lost > 0 && (i === 9 || (lost >= 3 && i === 1))
    const frame = vacant ? 5 : anxious ? 4 : person
    const desk = document.createElement('div')
    desk.className = 'desk'
    desk.style.left = 13 + (i % 5) * 18.5 + (i >= 5 ? 2 : 0) + '%'
    desk.style.top = (i >= 5 ? 66 : 35) + Math.abs(2 - i % 5) * 2 + '%'
    desk.style.backgroundPosition = (frame % 3) * 50 + '% ' + Math.floor(frame / 3) * 100 + '%'
    desk.style.animationDelay = -i * .73 + 's'
    // The monitor shifts a few pixels left across the three sprite columns.
    const monitor = document.createElement('div')
    monitor.className = 'monitor'
    monitor.style.left = (61.5 - frame % 3 * 1.1) + '%'
    desk.append(monitor)
    if (vacant) desk.classList.add('automatic')
    if (anxious) {
      desk.classList.add('anxious')
      const thought = document.createElement('span')
      thought.textContent = s.rehired ? 'Un altre correu…' : i === 9 ? 'I si em toca?' : 'No arribo…'
      desk.append(thought)
    }
    desks.append(desk)
  })
  openInterior(role, 'Oficines', el('administration'), officeStories(s), 'orders')
}
