// Explains the indicators: their limits, what moved them each month and which limits an option crosses.
// It only reads the rules. Nothing here may change the state.
const livingCost = 1200
const limits = { profit: requiredProfit, lobby: 50, works: 5, tension: 60, stress: 75 }

function say(text, ...values) {
  return values.reduce((line, value, i) => line.replace('{' + i + '}', value), text)
}

function signed(n) {
  return (n < 0 ? '−' : '+') + Math.abs(n)
}

function indicators(s, e) {
  const loss = s.margin < 0
  const debt = s.balance < 0
  return [
    { label: loss ? tr('Pèrdues') : tr('Benefici empresarial'), value: Math.abs(s.margin), max: 100, tone: loss ? 'red' : 'mint', unit: tr('{0} M€'),
      marks: loss ? [] : [limits.profit, limits.lobby],
      alert: s.margin < limits.profit,
      note: s.margin < limits.profit ? tr('Per sota dels 20 M€ que exigeix el consell: si acaba així, en Bernat perd el càrrec.') :
        s.margin >= limits.lobby ? tr('A partir de 50 M€, la patronal pressiona més: les propostes perden 2 vots.') :
        tr('El consell n’exigeix 20. A partir de 50, les propostes perden 2 vots.') },
    { label: tr('Fons públics'), value: s.funds, max: 80, tone: 'gold', unit: tr('{0} M€'), marks: [limits.works],
      alert: s.funds < limits.works,
      note: s.funds < limits.works ? tr('No n’hi ha prou per votar cap obra nova.') : tr('Amb menys de 5 M€ no es poden votar obres noves.') },
    { label: tr('Sou suficient'), value: e.living, max: e.total, tone: 'mint', unit: '{0} / ' + e.total, marks: [],
      note: tr('Persones que cobren 1.200 € o més. Com menys n’hi ha, més tensió.') },
    { label: tr('Tensió social'), value: e.tension, max: 100, tone: 'red', unit: '{0}%', marks: [limits.tension],
      alert: e.tension >= limits.tension,
      note: e.tension >= limits.tension ? tr('Si acaba així, la Núria perd la majoria. Ara les propostes guanyen 2 vots.') :
        tr('Si acaba al 60 % o més, la Núria perd la majoria.') },
    { label: debt ? tr('Deute de la Laia') : tr('Estalvis de la Laia'), value: Math.abs(s.balance), max: 5400, tone: debt ? 'red' : 'mint', unit: tr('{0} €'), marks: [],
      alert: debt,
      note: say(tr('L’últim mes ha cobrat {0} €. Viure li’n costa 1.200.'), s.pay) },
    { label: tr('Estrès de la Laia'), value: s.stress, max: 100, tone: 'red', unit: '{0}%', marks: [limits.stress],
      alert: s.stress >= limits.stress,
      note: s.stress >= limits.stress ? tr('Ja no descansa bé. Baixa si cobra prou o es reserva temps.') :
        tr('Cada mes que cobra menys de 1.200 € puja 8 punts. A partir del 75 % no descansa bé.') }
  ]
}

function monthChanges(before, after) {
  const was = economy(before)
  const now = economy(after)
  const changes = []
  const add = (label, delta, unit, good, reason) => {
    if (delta) changes.push({ text: label + ' ' + (delta < 0 ? '−' : '+') + say(unit, Math.abs(delta)), good: good === delta > 0, reason })
  }
  add(tr('Benefici empresarial'), after.margin - before.margin, tr('{0} M€'), true, profitReason(before, after))
  add(tr('Fons públics'), after.funds - before.funds, tr('{0} M€'), true, tr('la proposta aprovada'))
  const sectors = [
    [tr('oficines'), after.office - before.office], [tr('fàbrica'), after.factory - before.factory],
    [tr('llauners'), now.pipes.living - was.pipes.living], [tr('fusters'), now.wood.living - was.wood.living]
  ].filter(([, delta]) => delta).map(([name, delta]) => name + ' ' + signed(delta))
  add(tr('Sou suficient'), now.living - was.living, '{0}', true, sectors.join(' · '))
  const short = (now.total - now.living) - (was.total - was.living)
  const tension = now.tension - was.tension
  add(tr('Tensió social'), tension, '{0}', false, short * tension > 0
    ? say(tr('persones que no arriben al mínim: {0}'), signed(short)) : tr('ha canviat el nombre de veïns'))
  const saved = after.balance - before.balance
  add(saved < 0 && after.balance < 0 ? tr('Compte de la Laia') : tr('Estalvis de la Laia'), saved, tr('{0} €'), true,
    say(tr('cobra {0} € i en gasta {1}'), after.pay, after.pay - saved))
  add(tr('Estrès de la Laia'), after.stress - before.stress, '{0}', false, stressReason(before, after))
  return changes
}

function profitReason(before, after) {
  const renewed = before.sharing && !after.supplementEnded && supplementMonths.includes(before.turn)
  if (!renewed) return before.turn <= 12 && institution(before.turn) === 'Govern' ? tr('la proposta aprovada') : tr('la decisió de la direcció')
  const rest = after.margin - before.margin + supplementCost
  return say(tr('complement del 25 %: −{0} · encàrrec: {1}'), supplementCost, signed(rest))
}

function stressReason(before, after) {
  if (after.stress === 0 || after.stress === 100) return after.stress ? tr('ha arribat al màxim') : tr('ha arribat a zero')
  const fromPay = after.pay < livingCost ? 8 : -2
  const fromChoice = after.stress - before.stress - fromPay
  return say(fromPay > 0 ? tr('cobrar menys de 1.200 €: {0}') : tr('cobrar prou: {0}'), signed(fromPay)) +
    (fromChoice ? ' · ' + say(tr('el que ha triat: {0}'), signed(fromChoice)) : '')
}

function crossedLimits(before, after) {
  const was = economy(before).tension
  const now = economy(after).tension
  const falls = (key, limit) => before[key] >= limit && after[key] < limit
  const rises = (key, limit) => before[key] < limit && after[key] >= limit
  return [
    falls('margin', limits.profit) && tr('⚠ El benefici baixarà dels 20 M€ que exigeix el consell.'),
    rises('margin', limits.lobby) && tr('⚠ El benefici arribarà als 50 M€: les propostes perdran 2 vots.'),
    falls('funds', limits.works) && tr('⚠ No quedaran fons per votar més obres.'),
    was < limits.tension && now >= limits.tension && tr('⚠ La tensió arribarà al 60 %: la Núria podria perdre la majoria.'),
    falls('balance', 0) && tr('⚠ La Laia començarà a deure diners.'),
    rises('stress', limits.stress) && tr('⚠ L’estrès de la Laia arribarà al 75 %.'),
    rises('margin', limits.profit) && tr('✓ El benefici tornarà a complir el mínim del consell.'),
    was >= limits.tension && now < limits.tension && tr('✓ La tensió baixarà del 60 %.')
  ].filter(Boolean)
}

// Plays each option on a copy. Laia only sees what depends on her: the rest would reveal other people's decisions.
function optionWarnings(s, role, count) {
  const crossed = Array.from({ length: count }, (_, i) => {
    const before = structuredClone(s)
    const { next } = (s.turn > 12 ? futureTurn : resolveTurn)(before, role, i, true)
    updateMarket(before, next)
    return crossedLimits(s, next)
  })
  if (role !== 'Laia') return crossed
  return crossed.map(list => list.filter(line => !crossed.every(other => other.includes(line))))
}
