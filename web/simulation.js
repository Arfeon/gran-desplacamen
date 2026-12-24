// Fictional scenario. A step is one decision; training spans two decisions.
function initialState() {
  return {
    turn: 1, office: 100, factory: 100, pipes: 80, wood: 50, waiting: 0,
    course: { pipes: 20, wood: 0, due: 3 }, margin: 20, funds: 80,
    repairs: 0, furniture: 0, sharing: false, protection: false, history: []
  }
}

function economy(s) {
  const pupils = s.course ? s.course.pipes + s.course.wood : 0
  const displaced = 200 - s.office - s.factory
  const lostOrders = Math.floor(displaced / 4)
  function trade(people, orders) {
    const hours = Math.min(1, orders / people)
    const income = Math.min(1, hours * (s.sharing ? 1.25 : 1))
    // Established workshops keep their clients unless the cooperative pools orders.
    const living = s.sharing ? (income >= .8 ? people : 0) : Math.min(people, orders)
    return { people, orders, hours, income, living }
  }
  const pipes = trade(s.pipes, 100 + s.repairs - Math.floor(lostOrders / 2))
  const wood = trade(s.wood, 60 + s.furniture - lostOrders)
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
    ['El primer acomiadament', 'La Laia ja estudia per ser llaunera. A les oficines, un assistent nou pot assumir la feina de 40 persones. El consell exigeix un estalvi.',
      ['Retallar 40 llocs', cuts('office', 40, 20)], ['Recol·locar-ne 20 · perdre’n 20', cuts('office', 20, 8)]],
    ['Una factura pendent', 'L’escola té 20 alumnes a punt de graduar-se. Els veïns demanen que es reparin les canonades dels blocs públics.',
      ['Contractar 10 jornades · −10 M€', { repairs: 10, funds: s.funds - 10 }], ['Reservar el pressupost', {}]],
    ['El primer titular', 'La primera promoció ja ha sortit al carrer. La fàbrica vol automatitzar una altra línia. Què faràs amb el temps que estalvies?',
      ['Suprimir 20 llocs', cuts('factory', 20, 15)], ['Reduir hores sense abaixar sous', { margin: s.margin - 5 }]],
    ['Un ofici amb futur', '20 persones acomiadades demanen plaça. 40 joves també s’hi apuntarien si amplieu el curs. Es graduaran al torn 6. Les comandes no estan garantides.',
      ['60 de llauneria · −30 M€', course(60, 0)], ['30 per ofici · −30 M€', course(30, 30)], ['Només 20 de fusteria · −10 M€', course(0, 20)]],
    ['Comandes locals', 'Els tallers volen fabricar el mobiliari de les oficines. Importar-lo deixa més marge als accionistes.',
      ['Comprar fora · +8 M€', { margin: s.margin + 8 }], ['Afegir 20 jornades de fusteria', { furniture: 20, margin: s.margin - 6 }]],
    ['La segona promoció', 'Els tallers veterans tenen clients fixos. La cooperativa proposa repartir comandes i cobrar un 25 % més per hora amb càrrec a les empreses. Cal un 80 % del sou de referència per viure.',
      ['Mantenir les carteres de clients', {}], ['Repartir i compensar · −12 M€', { sharing: true, margin: s.margin - 12 }]],
    ['Una ciutat dins la ciutat', 'La direcció anuncia que aviat no caldrà treballar. Mentrestant, estudia tancar el recinte obert al barri.',
      ['Tancar el recinte · −3 M€', { privateGate: true, margin: s.margin - 3 }], ['Obrir-hi un taller · −8 M€', { repairs: s.repairs + 12, margin: s.margin - 8 }]],
    ['El dret a quedar-se', 'La plantilla convoca una vaga. Exigeix que els nous robots redueixin la jornada en lloc de reduir la plantilla.',
      ['No intervenir', {}], ['Blindar els llocs · −15 M€ públics', { protection: true, funds: s.funds - 15 }]],
    ['Arriba la nova línia', s.protection ? 'El conveni evita els acomiadaments. Queda per decidir el destí de l’estalvi.' : 'Sense conveni, el pla industrial preveu 30 acomiadaments. El consell encara pot aturar-los.',
      s.protection ? ['Repartir dividends', { margin: s.margin + 6 }] : ['Executar el pla', cuts('factory', 30, 20)],
      ['Reformar el taller · 15 jornades', { furniture: s.furniture + 15, margin: s.margin - 4 }]],
    ['Persianes abaixades', 'Les famílies ajornarien les reformes, però els habitatges públics encara necessiten manteniment. On destines 20 M€?',
      ['Canonades · 25 jornades', { repairs: s.repairs + 25, funds: s.funds - 20 }], ['Finestres · 25 jornades', { furniture: s.furniture + 25, funds: s.funds - 20 }]],
    ['L’últim trimestre', 'La seu presenta resultats. Una part del benefici podria recuperar 10 llocs de suport tècnic.',
      ['Premiar els accionistes', { margin: s.margin + 10 }], ['Recuperar 10 llocs · −8 M€', {
        office: s.office + 10, waiting: Math.max(0, s.waiting - 10), margin: s.margin - 8,
        // If nobody is waiting, former employees return from the second cohort.
        [s.wood > 50 ? 'wood' : 'pipes']: (s.wood > 50 ? s.wood : s.pipes) - Math.max(0, 10 - s.waiting)
      }]],
    ['Què comptarem?', 'Queden recursos per a una última brigada municipal. El balanç distingirà entre tenir un ofici i poder-ne viure.',
      ['10 jornades de llauneria · −5 M€', { repairs: s.repairs + 10, funds: s.funds - 5 }], ['10 jornades de fusteria · −5 M€', { furniture: s.furniture + 10, funds: s.funds - 5 }]]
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
  next.history = [...s.history, title + ' · ' + choice + ' → ' + living + '/' + total + ' amb sou suficient']
  return next
}
