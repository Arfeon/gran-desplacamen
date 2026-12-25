function perspective(s, role) {
  const m = s.lives
  if (s.turn === 6 && s.relationships.ledger?.yes) return 'La Marta ha guanyat dos vots per al repartiment gràcies a la llibreta. Encara cal que el Govern presenti la proposta.'
  if (s.turn === 11 && s.relationships.jointCase) return 'La Núria ha aconseguit que en Bernat escolti en Pau i la Marta. El consell espera una resposta sobre els deu contractes.'
  if (role === 'Direcció') {
    if (s.turn === 1) return 'Soc en Bernat. Si tanco l’any per sota dels 20 M€ de benefici, el consell em farà fora.'
    if (s.turn % 2) return 'Bernat · ' + (s.margin < 20
      ? 'El consell ja m’ha advertit. Em falten ' + (20 - s.margin) + ' M€ per salvar el càrrec.'
      : 'Tinc ' + (s.margin - 20) + ' M€ de marge abans de baixar del mínim que em demana el consell.')
  }
  if (role === 'Govern') {
    if (s.turn === 1) return 'Soc la Núria. Tinc 46 escons i en necessito 51. Els socis em retiraran el suport si acabem amb un 60 % de tensió social o més.'
    if (s.turn === 8 && m.organised) return 'Núria · En Pau m’ha portat dues signatures més per al conveni. Per primer cop, la seva llibreta conté noms de diputades.'
    if (s.turn % 2 === 0) return 'Núria · ' + m.votes.filter(v => !v.approved).length + ' propostes rebutjades fins ara. ' +
      (economy(s).tension >= 60 ? 'Si la tensió no baixa del 60 %, perdré la majoria.' : 'Els socis mantenen el pacte mentre la tensió no arribi al 60 %.')
  }
  if (role === 'Laia') {
    if (s.turn === 8 && m.organised) return 'En Pau ja ha convençut dues diputades. Ara em demana que hi posi la cara.'
    if (s.turn === 11 && m.firstDebt) return 'Des del mes ' + m.firstDebt + ' sé què és haver de negociar el lloguer. Per això torno a mirar ofertes del Vapor.'
    if (s.turn === 7 && s.stress >= 75) return 'Torno a obrir el joc per descansar. Al cap d’un minut ja em sento culpable de no estar estudiant.'
  }
  return ''
}

// These lives belong to one playthrough. A pending bill is not a decision yet.
function rememberMonth(before, s, e, ballot) {
  const month = before.turn
  const life = { ...before.lives }
  if (before.course && !s.course) {
    // Keep the graduation-day figures even when demand or employment changes later.
    life.graduation = { month: before.course.due }
    for (const id of ['pipes', 'wood']) {
      life.graduation[id] = {
        graduates: before.course[id], previous: before[id],
        people: e[id].people, orders: e[id].orders
      }
    }
  }
  if (ballot) life.votes = [...life.votes, { month, approved: ballot.approved }]
  if (s.stress >= 75) life.difficultMonths++
  if (month === 1) life.firstCuts = s.waiting
  if (month === 3) life.firstDismissal = s.factory < before.factory
  if (month === 4) {
    // When both study, Pau takes the other trade if the school offers it.
    const other = s.trade === 'pipes' ? 'wood' : 'pipes'
    life.pauTrade = life.firstDismissal && s.course[other] ? other : s.trade
    life.pauCourse = life.pauTrade === 'wood' ? 'fusteria' : 'llauneria'
  }
  if (month === 9) life.martaLostJob = s.lateCuts
  if (month === 11 && s.rehired) {
    // Ten existing vacancies, not additional jobs. If nobody was waiting,
    // the simulation recalls trainees from the trade whose headcount fell.
    life.pauBack = before.waiting === 0 && s[life.pauTrade] < before[life.pauTrade]
    life.martaBack = life.martaLostJob
  }
  if (month >= 5) {
    const sector = e[life.pauTrade]
    const established = life.pauTrade === 'wood' ? 50 : 100
    life.pauSecure = life.pauBack || sector.living > established
    if (!life.pauSecure) life.pauDryMonths++
  }
  if (month === 7) life.organised = life.pauDryMonths >= 2 || s.privateGate || s.relationships.delegate === 'Marta'
  if (month === 8) life.testimony = !!s.strike
  if (s.balance < 0 && before.balance >= 0) life.firstDebt ??= month
  s.lives = life
  return neighbourhoodNews(month, before, s, e)
}

function neighbourhoodNews(month, before, s, e) {
  const m = s.lives
  const lines = []
  switch (month) {
    case 1:
      lines.push('Bernat · Direcció del Vapor\n«He signat ' + m.firstCuts + ' acomiadaments. El consell em demana que mantingui almenys 20 M€ de benefici. A la llista hi he reconegut en Pau. Era qui em resolia les incidències.»')
      break
    case 2:
      lines.push('Núria · Consellera de Treball\n' + (s.repairs
        ? 'La Núria baixa al portal amb l’ordre d’obres. En Pau li pregunta si podria entrar a la pròxima promoció.'
        : 'La Núria guarda la carpeta dels baixants. Quan surt, en Pau li ensenya la carta d’acomiadament. «I fins que hi hagi pressupost, què faig?»'))
      break
    case 3:
      lines.push('Marta · Torn de tarda\n' + (m.firstDismissal
        ? 'La Marta em torna la tassa que havia deixat a la taula. «Quan automatitzin el meu torn, vindràs a explicar què us han fet?»'
        : 'La Marta fa una còpia del nostre acord de jornada. «Quan els robots arribin al torn de tarda, els ensenyaré això.»'))
      break
    case 4:
      lines.push('Pau · ' + m.pauCourse + '\n' + (m.firstDismissal
        ? 'En Pau també ha entrat a ' + m.pauCourse + '. ' + (s.trade === m.pauTrade ? 'Compartirem aula. Després competirem pels mateixos clients.' : 'Ens prometem passar-nos els encàrrecs que siguin de l’altre ofici.')
        : 'M’ha demanat que li avanci els diners de les eines. Encara tinc nòmina; ell fa quatre mesos que no en té.'))
      break
    case 5:
      lines.push('Pau · Primer pressupost\n' + (m.pauSecure
        ? 'Ha pogut omplir l’agenda. M’envia una foto de les eines damunt la primera factura.'
        : 'Les eines ja són a casa. La llibreta d’encàrrecs encara és buida. «Per això no calia que em fessin comprar tot el lot.»'))
      break
    case 6: {
      const old = economy(before)
      const change = e.living - old.living
      lines.push('Núria · El recompte del ple\n' + (s.sharing
        ? 'Amb el repartiment, ' + e.pipes.living + ' de ' + s.pipes + ' llauners i ' + e.wood.living + ' de ' + s.wood + ' fusters arriben al mínim. ' +
          (change < 0 ? 'Als tallers amb massa poca feina, repartir les hores deixa fins i tot els veterans per sota del mínim. En total, ' + (-change) + ' persones menys hi arriben.'
            : 'Al barri hi arriben ' + e.living + ' persones; abans, ' + old.living + '.')
        : 'La Núria rep els pressupostos que han quedat sense signar. ' + (m.pauSecure ? 'En Pau ha conservat la clientela.' : 'En Pau li deixa la seva llibreta. «Compti quantes pàgines he omplert.»')))
      break
    }
    case 7:
      lines.push('Pau · La reunió de demà\n' + (m.organised
        ? 'En Pau truca als companys de curs. Vindran a defensar el torn de la Marta. Dues diputades accepten donar suport al conveni.'
        : 'En Pau té una instal·lació a primera hora. No arribarà a la reunió. La Marta demana a la Laia que hi vagi.'))
      break
    case 8:
      lines.push('Marta · El torn de tarda\n' + (m.testimony ? '«He reconegut la teva veu a la plaça. Gràcies per tornar.»' : '«T’he guardat un lloc fins que han plegat les cadires.»') +
        (s.protection ? ' Desa el conveni al costat del contracte.' : ' S’endú la tassa a casa per si demà no la deixen entrar.'))
      break
    case 9:
      lines.push('Marta · ' + (m.martaLostJob ? 'La targeta no obre\nÉs una de les trenta persones acomiadades. Cancel·la la reforma del pis. Al pressupost hi havia el telèfon del taller del barri.' :
        'Un altre dilluns\n' + (s.protection ? 'En Bernat ha hagut de respectar el conveni.' : 'Sense cap llei que l’hi obligui, en Bernat ha mantingut el torn.') + ' La Marta torna a deixar la tassa a la feina.'))
      break
    case 10:
      lines.push('Pau · La llibreta\n' + (m.pauSecure ? 'Hi ha prou comandes de ' + m.pauCourse + ' perquè en Pau pugui viure de l’ofici.' :
        'En Pau ja suma ' + m.pauDryMonths + ' mesos sense prou encàrrecs. Ha apuntat al marge el telèfon de recursos humans.'))
      break
    case 11:
      lines.push('Bernat · La reunió del consell\n' + (s.margin < 20 ? 'El benefici queda per sota dels 20 M€ exigits. El consell convoca una votació sobre el seu càrrec.' :
        'El consell confirma en Bernat al càrrec.') + (m.martaBack ? ' La Marta rep una de les deu ofertes de suport.' : m.pauBack ? ' Una de les deu trucades és per a en Pau.' : ''))
      break
    case 12:
      lines.push('Núria · Balanç del primer any\n' + (e.tension >= 60 ? 'La plaça s’omple de llibretes buides. Els socis de govern amenacen de retirar el suport a la Núria.' :
        'Els socis renoven el pacte. La Núria porta al despatx les llibretes que li van deixar al ple.'))
  }
  if (month <= 12 && s.pay < before.pay) {
    const reason = s.job === 'waiting' || s.job === 'course' ? 'Ara depenc de la prestació.' :
      before.job === 'course' ? 'El diploma no incloïa clients.' : 'Han caigut els encàrrecs del meu ofici.'
    lines.push(reason + ' Passo de ' + before.pay + ' a ' + s.pay + ' € al mes.')
  }
  if (m.firstDebt === month) lines.push('Laia · He esgotat els estalvis. Demano que em deixin pagar el lloguer en dos terminis.')
  if (s.stress >= 75 && before.stress < 75) lines.push('Laia · A les quatre encara estic desperta. Escric «demà no puc» al grup d’amics. No ho envio.')
  return lines.join('\n\n')
}

function epilogues(s, e) {
  const m = s.lives
  const votes = m.votes.filter(v => v.approved).length
  const work = { factory: 'Continuo programant la línia del Vapor.', office: 'He tornat al Vapor, ara a suport tècnic.',
    waiting: 'Continuo a l’atur.', pipes: 'Faig de llaunera.', wood: 'Faig de fustera.' }
  return [
    ['Laia', work[s.job] + ' ' + (s.balance < 0 ? 'Dec ' + (-s.balance) + ' €. Faig comptes abans d’acceptar fins i tot un cafè.' :
      m.firstDebt ? 'He sortit dels números vermells. Encara guardo el missatge que vaig enviar al propietari.' : 'Em queden ' + s.balance + ' € d’estalvis.') +
      (m.difficultMonths ? ' He passat ' + m.difficultMonths + (m.difficultMonths === 1 ? ' mes' : ' mesos') + ' amb l’estrès al límit.' : '')],
    ['Pau', 'El primer mes va perdre la feina a les oficines. Va estudiar ' + m.pauCourse + '. ' +
      (m.pauBack ? 'Ha tornat al Vapor per arreglar les incidències de l’assistent que el va substituir.' :
        m.pauSecure ? 'Ara viu de l’ofici. Ha guardat el primer pressupost al costat de la carta d’acomiadament.' :
          'Encara no pot viure dels encàrrecs. Ha tornat a preguntar a l’escola quan comença el curs següent.') +
      (m.organised ? ' El grup que va reunir per defensar la Marta es continua trobant els dijous.' : '')],
    ['Marta', m.martaLostJob ? (m.martaBack ? 'Va perdre el torn de tarda. Ara atén incidències a les oficines. Ha tornat a demanar pressupost per al pis.' :
      'Va ser una dels trenta acomiadats. La reforma continua aturada. La tassa del vestidor és a la cuina de casa.') :
      (s.protection ? 'El conveni li va salvar la feina.' : 'Va conservar la feina perquè la direcció va optar per reformar el taller.') +
      (m.testimony ? ' Ara acompanya altres equips als plens, com la Laia va fer per ella.' : ' Encara guarda una còpia del contracte a casa.')],
    ['Bernat · Direcció', 'Va signar els primers ' + m.firstCuts + ' acomiadaments. ' +
      (s.margin < 20 ? 'El consell no li renova el contracte: ha quedat per sota dels 20 M€ que li exigien.' :
        'Conserva el càrrec amb un resultat de ' + s.margin + ' M€.') +
      (s.privateGate ? ' Per arribar al despatx passa per la reixa que va fer instal·lar.' : ' Des del despatx sent les eines del taller que va obrir al pati.')],
    ['Núria · Govern', 'Va aconseguir aprovar ' + votes + ' de ' + m.votes.length + ' propostes sotmeses a votació. ' +
      (e.tension >= 60 ? 'Amb la tensió social al ' + e.tension + ' %, perd la majoria i deixa la conselleria.' :
        e.total === e.living ? 'Renova el pacte. Tothom arriba al mínim, però en Pau li demana que no tanqui l’escola.' :
          'Continua al Govern. Al primer ple haurà de respondre per les ' + (e.total - e.living) + ' persones que no arriben al mínim.')]
  ]
}
