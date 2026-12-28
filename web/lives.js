function perspective(s, role) {
  const m = s.lives
  if (role === 'Direcció') {
    return [
      'Soc en Bernat. Vaig demanar a les oficines que ensenyessin l’ofici a l’assistent. «Així podreu plegar a l’hora», vaig dir. Avui em demanen quantes nòmines ens podem estalviar.',
      'Recursos humans em passa una reclamació. La signa en Pau, de comandes. És el primer nom que llegeixo des que vaig signar els ' + m.firstCuts + ' acomiadaments.',
      'La Laia m’ensenya el cronòmetre. Abans que acabi, ja he fet la multiplicació. Em sap greu haver-la fet tan de pressa.',
      m.firstDismissal ? 'L’escola em demana una carta per a la Laia. A la primera línia hi escric que ha estat imprescindible.' : 'La Laia continua a la línia. Al consell volen saber quant ens costa cada hora que ara té lliure.',
      'El proveïdor de sempre ens ha abaixat el preu. El taller del barri em demana una paga i senyal per poder comprar la fusta.',
      'Al pressupost no hi consten les hores d’anar a prendre mides. Compres en diu eficiència. Truco per saber qui les paga.',
      'Seguretat em fa signar que responc de qualsevol accident al pati. Veig un home copiant un telèfon del tauler al palmell de la mà.',
      s.privateGate ? 'No sento què diuen a l’assemblea. Els hem deixat a l’altra banda de la reixa.' : 'Al taller que vam obrir avui hi han penjat una pancarta amb el meu nom.',
      s.protection ? 'El conveni m’ha tret una decisió de les mans. He dormit millor. No ho diré al consell.' : 'La Marta, del torn de tarda, em pregunta si pot encarregar les finestres de casa. Sé per què m’ho pregunta.',
      s.lateCuts ? 'El taller de finestres ha perdut clients des que vam retallar el torn. Ara depèn de l’encàrrec públic.' : 'El taller em demana una previsió per a l’any vinent. Jo també espero el resultat del ple.',
      s.relationships.jointCase ? 'A l’informe del comitè hi ha una còpia de la promesa que vaig fer a les oficines.' : 'Fa tres dies que una comanda rebota entre dos departaments. Abans n’hi havia prou de trucar a comandes.',
      s.rehired ? 'A suport ja han demanat accés als manuals vells. Els havia fet arxivar jo.' : 'El consell m’ha felicitat per la prima. Encara hi ha clients que esperen resposta.'
    ][s.turn - 1]
  }
  if (role === 'Govern') {
    return [
      'Soc la Núria, consellera de Treball. Tinc 46 escons. En necessito 51. A la ràdio em pregunten pels acomiadaments del Vapor. A l’últim informe encara hi treballen tots.',
      'Al portal em fan tocar la paret humida. Al cotxe, el cap de gabinet em pregunta si ja pot anunciar les obres. Encara em falten cinc vots.',
      'He demanat a en Bernat que esperi la comissió de divendres. Em contesta que el consell es reuneix avui.',
      'L’escola em demana quantes cadires ha de comprar. Els alumnes em demanen quantes feines hi haurà. Només tinc resposta per a la primera pregunta.',
      'Avui preparem la foto dels diplomes. Em demanen si hi sortiran les taules noves del Vapor. Encara no sabem ni qui les farà.',
      s.relationships.ledger?.yes ? 'Amb els comptes de la Marta he lligat dos vots. Un soci em demana que no publiqui què cobren els qui ja tenien clients.' : 'Els veterans també paguen lloguer. El seu portaveu em pregunta si repartiré els deutes igual que les hores.',
      'Territori diu que el pati és privat. Treball diu que el tauler és la seva borsa de feina. Els dos papers duen el meu escut.',
      m.organised ? 'El grup d’en Pau ha convençut dues diputades. Em demanen votar avui.' : 'Demà es decideix el torn de tarda. Un soci em demana una setmana per consultar les bases.',
      s.protection ? 'La Marta em pregunta si el conveni protegeix també els qui van marxar abans. Li he hagut de dir que no.' : 'La Marta m’ha demanat què podem fer encara. He tret l’agenda. M’ha dit que avui no volia una cita.',
      'Dues comunitats, una partida. La de les finestres ja ha avançat els diners. La dels baixants té aigua a l’escala.',
      s.relationships.jointCase ? 'He assegut el comitè i en Bernat a la mateixa taula. Ara em pregunten qui pot obligar-lo a signar.' : 'El comitè vol que garanteixi deu contractes. Els pot signar en Bernat. A mi em toca donar la cara.',
      'Gabinet ha escrit «llocs creats». Ratllo «llocs» i hi poso «jornades». Em pregunten si cal refer tots els cartells.'
    ][s.turn - 1]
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
      lines.push('Bernat · Direcció del Vapor\n«He signat ' + m.firstCuts + ' acomiadaments. El consell em demana que mantingui almenys 20 M€ de benefici. He signat al peu de l’últim full. No he girat el primer.»')
      break
    case 2:
      lines.push('Núria · Consellera de Treball\n' + (s.repairs
        ? 'La Núria baixa al portal amb l’ordre d’obres. En Pau li pregunta si podria entrar a la pròxima promoció.'
        : 'La Núria guarda la carpeta dels baixants. Quan surt, en Pau li ensenya la carta d’acomiadament. «I fins que hi hagi pressupost, què faig?»'))
      break
    case 3:
      lines.push('Laia · La Marta, del torn de tarda\n' + (m.firstDismissal
        ? 'La Marta em torna la tassa que havia deixat a la taula. «Quan automatitzin el meu torn, vindràs a explicar què us han fet?»'
        : 'La Marta fa una còpia del nostre acord de jornada. «Quan els robots arribin al torn de tarda, els ensenyaré això.»'))
      break
    case 4:
      lines.push('Laia · En Pau i el curs de ' + m.pauCourse + '\n' + (m.firstDismissal
        ? 'En Pau ha entrat a ' + m.pauCourse + '. ' + (s.trade === m.pauTrade ? 'Compartirem aula. Després competirem pels mateixos clients.' : 'Ens prometem passar-nos els encàrrecs que siguin de l’altre ofici.')
        : 'M’ha demanat que li avanci els diners de les eines. Encara tinc nòmina; ell fa quatre mesos que no en té.'))
      break
    case 5:
      lines.push('Laia · El primer pressupost d’en Pau\n' + (m.pauSecure
        ? 'Ha pogut omplir l’agenda. M’envia una foto de les eines damunt la primera factura.'
        : 'Les eines ja són a casa. La llibreta d’encàrrecs encara és buida. «El primer encàrrec que m’han ofert era per sota del cost del material.»'))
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
        ? 'En Pau truca als companys de curs. Vindran a l’assemblea a defensar el torn de la Marta a la fàbrica. Dues diputades accepten donar suport al conveni.'
        : 'En Pau té una instal·lació a primera hora. No arribarà a l’assemblea de la fàbrica. La Marta demana a la Laia que hi vagi.'))
      break
    case 8:
      lines.push('Marta → Laia · El torn de tarda\n' + (m.testimony ? '«He reconegut la teva veu a la plaça. Gràcies per tornar.»' : '«T’he guardat un lloc fins que han plegat les cadires.»') +
        (s.protection ? ' Desa el conveni al costat del contracte.' : ' S’endú la tassa a casa per si demà no la deixen entrar.'))
      break
    case 9:
      lines.push('Marta · ' + (m.martaLostJob ? 'La targeta no obre\nÉs una de les trenta persones acomiadades de la fàbrica. Cancel·la la reforma del pis. Al pressupost hi havia el telèfon del taller del barri.' :
        'Un altre dilluns\n' + (s.protection ? 'En Bernat ha hagut de respectar el conveni.' : 'Sense cap llei que l’hi obligui, en Bernat ha mantingut el torn.') + ' La Marta conserva la feina a la fàbrica i torna a deixar-hi la tassa.'))
      break
    case 10:
      lines.push('Pau · La llibreta\nVa perdre la feina a les oficines del Vapor. Ara és ' + (m.pauTrade === 'wood' ? 'fuster' : 'llauner') + '. ' + (m.pauSecure ? 'Hi ha prou comandes de ' + m.pauCourse + ' perquè en Pau pugui viure de l’ofici.' :
        'En Pau ja suma ' + m.pauDryMonths + ' mesos sense prou encàrrecs. Ha apuntat al marge el telèfon de recursos humans.'))
      break
    case 11:
      lines.push('Bernat · La reunió del consell\n' + (s.margin < 20 ? 'El benefici queda per sota dels 20 M€ exigits. El consell convoca una votació sobre el seu càrrec.' :
        'El consell confirma en Bernat al càrrec.') + (m.martaBack ? ' La Marta rep una de les deu ofertes de suport a les oficines.' : m.pauBack ? ' Una de les deu places de suport a les oficines és per a en Pau.' : ''))
      break
    case 12:
      lines.push('Núria · Balanç del primer any\n' + (e.tension >= 60 ? 'La plaça s’omple de llibretes buides. Els socis de govern amenacen de retirar el suport a la Núria.' :
        'Els socis renoven el pacte. La Núria porta al despatx les llibretes que li van deixar al ple.'))
  }
  if (month <= 12 && s.pay < before.pay) {
    const reason = s.job === 'waiting' || s.job === 'course' ? 'Ara depenc de la prestació.' :
      before.job === 'course' ? 'El diploma no incloïa clients.' : 'Han caigut els encàrrecs del meu ofici.'
    lines.push('Laia · ' + reason + ' Passo de ' + before.pay + ' a ' + s.pay + ' € al mes.')
  }
  if (m.firstDebt === month) lines.push('Laia · He esgotat els estalvis. Demano que em deixin pagar el lloguer en dos terminis.')
  if (s.stress >= 75 && before.stress < 75) lines.push('Laia · A les quatre encara estic desperta. Escric «demà no puc» al grup d’amics. No ho envio.')
  return lines.join('\n\n')
}

function closingVoice(s, role, e) {
  if (role === 'Direcció') {
    const verdict = s.margin < 20 ? 'A les nou he de tornar la targeta. La meva.' :
      'M’han renovat. A la reunió ja m’han preguntat si l’any vinent podríem funcionar amb menys caps de departament.'
    return 'Bernat · ' + (s.rehired ? 'A suport han recuperat una comanda que donàvem per perduda. Al resum del consell només hi surten les deu nòmines.' :
      'A la carpeta de dividends encara hi ha el pressupost dels deu llocs de suport que no vaig obrir.') + '\n\n' + verdict
  }
  if (role === 'Govern') {
    const lost = s.lives.votes.filter(v => !v.approved).length
    const lastVote = s.lives.votes.at(-1)?.month
    const silence = s.funds < 5 && lastVote && lastVote < 35
      ? ' L’última votació va ser el mes ' + lastVote + '. Després van continuar arribant peticions. Al balanç no hi surten.' : ''
    return 'Núria · ' + (lost ? 'He deixat ' + lost + ' propostes rebutjades damunt la taula. A la carpeta hi ha les dates dels plens. Al dors, a llapis, els dies que vencien les factures.' :
      'He repassat les actes. Fins i tot les obres aprovades tenen dues dates: quan ens les van demanar i quan vam poder votar-les.') + silence +
      (e.tension >= 60 ? '\n\nDemà vindran a buscar les claus del despatx. No sé a qui he de passar les trucades del barri.' :
        '\n\nEl pacte aguanta. Dilluns tornaré al bloc. Aquest cop hi vaig sense el fotògraf.')
  }
  return 'Laia · En dos anys he passat ' + s.lostTime + ' vespres buscant ingressos o mirant cursos. ' +
    (s.nights ? 'En tota la partida n’he reservat ' + s.nights + ' per al nostre joc.' : 'No he tornat a tocar el nostre joc.') +
    (s.keptSaturday ? '\n\nDissabte en Pau m’espera al revolt. Aquest cop no anem a treballar.' :
      '\n\nSurto a cobrir el torn de dissabte. Al revolt em paro a contestar la foto d’en Pau. Ja faig tard.') +
    '\n\nNo em fa por haver d’aprendre coses noves. Em fa por passar-me la vida aprenent a sobreviure sense tenir temps de viure.'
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
      (m.testimony ? ' Ara acompanya altres equips als plens, i explica què li va costar parlar el primer dia.' : ' Encara guarda una còpia del contracte a casa.')],
    ['Bernat · Direcció', 'Va signar els primers ' + m.firstCuts + ' acomiadaments. ' +
      (s.margin < 20 ? 'El consell no li renova el contracte: ha quedat per sota dels 20 M€ que li exigien.' :
        'Conserva el càrrec amb un resultat de ' + s.margin + ' M€.') +
      (s.margin < 20 ? (s.privateGate ? ' L’últim dia, seguretat li obre la reixa que va fer instal·lar.' : ' Quan surt amb la capsa, encara se senten les eines del pati.') :
        s.privateGate ? ' Per arribar al despatx passa per la reixa que va fer instal·lar.' : ' Des del despatx sent les eines del taller que va obrir al pati.')],
    ['Núria · Govern', 'Va aconseguir aprovar ' + votes + ' de ' + m.votes.length + ' propostes sotmeses a votació. ' +
      (e.tension >= 60 ? 'Amb la tensió social al ' + e.tension + ' %, perd la majoria i deixa la conselleria.' :
        e.total === e.living ? 'Renova el pacte. Tothom arriba al mínim, però en Pau li demana que no tanqui l’escola.' :
          'Continua al Govern. Al primer ple haurà de respondre per les ' + (e.total - e.living) + ' persones que no arriben al mínim.')]
  ]
}
