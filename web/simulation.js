// Fictional scenario. A step is one decision; training spans two decisions.
function initialState() {
  return {
    relationships: {},
    lives: { votes: [], difficultMonths: 0, pauDryMonths: 0 },
    job: 'factory', balance: 1800, pay: 1500, stress: 22,
    turn: 1, office: 100, factory: 100, pipes: 80, wood: 50, waiting: 0,
    course: { pipes: 20, wood: 0, due: 3 }, margin: 20, funds: 80,
    repairs: 0, furniture: 0, sharing: false, protection: false, history: []
  }
}

function economy(s) {
  const pupils = s.course ? s.course.pipes + s.course.wood : 0
  const displaced = 200 - s.office - s.factory
  // A lost payroll reduces spending; households still out of work cut back further.
  const lostOrders = Math.floor((displaced + s.waiting) / 8)
  function trade(people, demand, postponed) {
    const orders = Math.max(0, demand - postponed)
    const hours = Math.min(1, orders / people)
    const income = Math.min(1, hours * (s.sharing && !s.supplementEnded ? 1.25 : 1))
    // Established workshops keep their clients unless the cooperative pools orders.
    const living = s.sharing ? (income >= .8 ? people : 0) : Math.min(people, orders)
    return { people, orders, hours, income, living, postponed: Math.min(Math.max(0, demand), postponed) }
  }
  const pipes = trade(s.pipes, 100 + s.repairs, Math.floor(lostOrders / 2))
  const wood = trade(s.wood, 60 + s.furniture, lostOrders)
  const total = s.office + s.factory + s.waiting + pupils + s.pipes + s.wood
  const living = s.office + s.factory + pipes.living + wood.living
  const tension = Math.min(100, Math.round(300 * (total - living) / total))
  return { pipes, wood, total, living, pupils, tension }
}

function decisions(s) {
  const cuts = (sector, jobs, gain) => ({ [sector]: s[sector] - jobs, waiting: s.waiting + jobs, margin: s.margin + gain })
  const course = (pipes, wood) => ({
    course: { pipes, wood, due: 6 }, waiting: s.waiting - 20, funds: s.funds - (pipes + wood) / 2
  })
  const rounds = [
    [tr('El primer acomiadament'), tr('Al Vapor, en Pau ha ensenyat a l’assistent d’IA a tramitar comandes. Ara fa la feina de quaranta persones. El consell vol estalviar 20 M€ en sous i exigeix un benefici mínim de 20 M€ per renovar el director. Recol·locar-ne vint salvaria la meitat dels llocs, però l’estalvi baixaria a 8 M€.'),
      [tr('Retallar 40 llocs'), cuts('office', 40, 20)], [tr('Recol·locar-ne 20 · perdre’n 20'), cuts('office', 20, 8)]],
    [tr('Una factura pendent'), (s.petition ? tr('La Laia i en Pau presenten al ple les signatures del bloc.') : tr('Des que l’han acomiadat, en Pau recull signatures per arreglar els baixants del bloc.')) + tr(' L’escola d’oficis té vint llauners a punt de graduar-se. Les obres els donarien deu jornades.'),
      [tr('Contractar 10 jornades · −10 M€'), { repairs: 10, funds: s.funds - 10 }], [tr('Reservar el pressupost'), {}]],
    [tr('La demostració de la Laia'), tr('Després de retallar a les oficines, el consell es fixa en la fàbrica. L’eina de la Laia estalvia tres hores de feina diària a la fàbrica. El consell inclou el seu lloc entre els vint que considera prescindibles. La decisió sobre les hores estalviades és d’en Bernat.'),
      [tr('Suprimir 20 llocs'), cuts('factory', 20, 15)], [tr('Reduir hores sense abaixar sous'), { margin: s.margin - 5 }]],
    [tr('Un ofici amb futur'), tr('En Pau ha fet córrer el telèfon de l’escola entre els acomiadats. Hi ha 20 sol·licituds i 40 joves en espera. L’escola ja té 10 places de llauneria i 10 de fusteria. La Núria ha de triar quina oferta porta al ple. Cap plaça garanteix un contracte.'),
      [tr('60 de llauneria · −30 M€'), course(60, 0)], [tr('30 per ofici · −30 M€'), course(30, 30)], [tr('Només 20 de fusteria · −10 M€'), course(0, 20)]],
    [tr('Comandes locals'), tr('Els alumnes han de comprar eines i compten amb les taules noves del Vapor. Encarregar-les als tallers del barri donaria vint jornades als fusters. El proveïdor de fora és més barat.'),
      [tr('Comprar fora · +8 M€'), { margin: s.margin + 8 }], [tr('Afegir 20 jornades de fusteria'), { furniture: 20, margin: s.margin - 6 }]],
    [tr('La segona promoció'), (s.campaign ? tr('La Laia defensa al ple la proposta de la cooperativa.') : tr('La cooperativa de la nau del Vapor envia per escrit les tarifes que ofereixen als alumnes acabats de graduar.')) + tr(' Repartir encàrrecs i pagar un 25 % més per hora a càrrec de les empreses. Per viure cal el 80 % del sou de referència.'),
      [tr('Mantenir les carteres de clients'), {}], [tr('Repartir i compensar · −12 M€'), { sharing: true, margin: s.margin - 12 }]],
    [tr('Una ciutat dins la ciutat'), tr('La cooperativa penja els encàrrecs a la nau del pati del Vapor. Seguretat vol restringir-hi el pas per protegir la maquinària. Els veïns volen mantenir el tauler i obrir un taller que crearia dotze jornades de llauneria.'),
      [tr('Tancar el pati del Vapor · −3 M€'), { privateGate: true, margin: s.margin - 3 }], [tr('Obrir-hi un taller · −8 M€'), { repairs: s.repairs + 12, margin: s.margin - 8 }]],
    [tr('El dret a quedar-se'), (s.strike ? tr('La Laia parla davant la fàbrica. El sindicat aporta 5 M€ de la caixa de resistència.') : tr('La vaga arriba al Parlament sense el testimoni de la Laia.')) + tr(' La plantilla exigeix reduir la jornada en lloc d’acomiadar trenta persones.'),
      [tr('No intervenir'), {}], [tr('Blindar els llocs · −') + (s.strike ? 10 : 15) + tr(' M€ públics'), { protection: true, funds: s.funds - (s.strike ? 10 : 15) }]],
    [tr('Arriba la nova línia'), s.protection ? tr('El conveni evita els acomiadaments. Queda per decidir el destí de l’estalvi.') : tr('Sense conveni, el pla industrial preveu 30 acomiadaments. El consell encara pot aturar-los.'),
      s.protection ? [tr('Repartir dividends'), { margin: s.margin + 6 }] : [tr('Executar el pla'), cuts('factory', 30, 20)],
      [tr('Reformar el taller · 15 jornades'), { furniture: s.furniture + 15, margin: s.margin - 4 }]],
    [tr('Persianes abaixades'), tr('El bloc ha enviat dos pressupostos al ple. Els habitatges públics necessiten manteniment. La Núria pot destinar-hi 20 M€, però només a un dels dos.'),
      [tr('Canonades · 25 jornades'), { repairs: s.repairs + 25, funds: s.funds - 20 }], [tr('Finestres · 25 jornades'), { furniture: s.furniture + 25, funds: s.funds - 20 }]],
    [tr('L’últim trimestre'), tr('L’assistent que va substituir en Pau acumula incidències. Recursos humans ja recull currículums, però el consell ha de triar entre recuperar deu llocs de suport i pagar una prima als accionistes.'),
      [tr('Premiar els accionistes'), { margin: s.margin + 10 }], [tr('Recuperar 10 llocs · −8 M€'), {
        office: s.office + 10, waiting: Math.max(0, s.waiting - 10), margin: s.margin - 8,
        // If nobody is waiting, former employees return from the second cohort.
        [s.wood > 50 ? 'wood' : 'pipes']: (s.wood > 50 ? s.wood : s.pipes) - Math.max(0, 10 - s.waiting)
      }]],
    [tr('Què comptarem?'), tr('Els veïns han tornat al ple amb la llibreta de pressupostos. Queden ') + s.funds + tr(' M€ de fons públics. Destinar-ne 5 a la brigada permetria pagar deu jornades més. Quin ofici rebrà l’encàrrec?'),
      [tr('10 jornades de llauneria · −5 M€'), { repairs: s.repairs + 10, funds: s.funds - 5 }], [tr('10 jornades de fusteria · −5 M€'), { furniture: s.furniture + 10, funds: s.funds - 5 }]]
  ]
  return rounds[s.turn - 1]
}

function advance(s, title, [choice, changes]) {
  const next = { ...s, ...changes, turn: s.turn + 1 }
  if (next.course?.due === next.turn) {
    next.pipes += next.course.pipes
    next.wood += next.course.wood
    next.course = null
  }
  const { living, total } = economy(next)
  next.history = [...s.history, title + ' · ' + choice + ' → ' + living + '/' + total + tr(' amb sou suficient')]
  return next
}
