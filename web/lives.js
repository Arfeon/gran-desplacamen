function perspective(s, role) {
  const m = s.lives
  if (role === 'Direcció') {
    return [
      tr('Soc en Bernat. Vaig demanar a les oficines que ensenyessin l’ofici a l’assistent. «Així podreu plegar a l’hora», vaig dir. Avui em demanen quantes nòmines ens podem estalviar.'),
      tr('Recursos humans em passa una reclamació. La signa en Pau, de comandes. És el primer nom que llegeixo des que vaig signar els ') + m.firstCuts + tr(' acomiadaments.'),
      tr('La Laia m’ensenya el cronòmetre. Abans que acabi, ja he fet la multiplicació. Em sap greu haver-la fet tan de pressa.'),
      m.firstDismissal ? tr('L’escola em demana una carta per a la Laia. A la primera línia hi escric que ha estat imprescindible.') : tr('La Laia continua a la línia. Al consell volen saber quant ens costa cada hora que ara té lliure.'),
      tr('El proveïdor de sempre ens ha abaixat el preu. El taller del barri em demana una paga i senyal per poder comprar la fusta.'),
      tr('Al pressupost no hi consten les hores d’anar a prendre mides. Compres en diu eficiència. Truco per saber qui les paga.'),
      tr('Seguretat em fa signar que responc de qualsevol accident al pati. Veig un home copiant un telèfon del tauler al palmell de la mà.'),
      s.privateGate ? tr('No sento què diuen a l’assemblea. Els hem deixat a l’altra banda de la reixa.') : tr('Al taller que vam obrir avui hi han penjat una pancarta amb el meu nom.'),
      s.protection ? tr('El conveni m’ha tret una decisió de les mans. He dormit millor. No ho diré al consell.') : tr('La Marta, del torn de tarda, em pregunta si pot encarregar les finestres de casa. Sé per què m’ho pregunta.'),
      s.lateCuts ? tr('El taller de finestres ha perdut clients des que vam retallar el torn. Ara depèn de l’encàrrec públic.') : tr('El taller em demana una previsió per a l’any vinent. Jo també espero el resultat del ple.'),
      s.relationships.jointCase ? tr('A l’informe del comitè hi ha una còpia de la promesa que vaig fer a les oficines.') : tr('Fa tres dies que una comanda rebota entre dos departaments. Abans n’hi havia prou de trucar a comandes.'),
      s.rehired ? tr('A suport ja han demanat accés als manuals vells. Els havia fet arxivar jo.') : tr('El consell m’ha felicitat per la prima. Encara hi ha clients que esperen resposta.')
    ][s.turn - 1]
  }
  if (role === 'Govern') {
    return [
      tr('Soc la Núria, consellera de Treball. Tinc 46 escons. En necessito 51. A la ràdio em pregunten pels acomiadaments del Vapor. A l’últim informe encara hi treballen tots.'),
      tr('Al portal em fan tocar la paret humida. Al cotxe, el cap de gabinet em pregunta si ja pot anunciar les obres. Encara em falten cinc vots.'),
      tr('He demanat a en Bernat que esperi la comissió de divendres. Em contesta que el consell es reuneix avui.'),
      tr('L’escola em demana quantes cadires ha de comprar. Els alumnes em demanen quantes feines hi haurà. Només tinc resposta per a la primera pregunta.'),
      tr('Avui preparem la foto dels diplomes. Em demanen si hi sortiran les taules noves del Vapor. Encara no sabem ni qui les farà.'),
      s.relationships.ledger?.yes ? tr('Amb els comptes de la Marta he lligat dos vots. Un soci em demana que no publiqui què cobren els qui ja tenien clients.') : tr('Els veterans també paguen lloguer. El seu portaveu em pregunta si repartiré els deutes igual que les hores.'),
      tr('Territori diu que el pati és privat. Treball diu que el tauler és la seva borsa de feina. Els dos papers duen el meu escut.'),
      m.organised ? tr('El grup d’en Pau ha convençut dues diputades. Em demanen votar avui.') : tr('Demà es decideix el torn de tarda. Un soci em demana una setmana per consultar les bases.'),
      s.protection ? tr('La Marta em pregunta si el conveni protegeix també els qui van marxar abans. Li he hagut de dir que no.') : tr('La Marta m’ha demanat què podem fer encara. He tret l’agenda. M’ha dit que avui no volia una cita.'),
      tr('Dues comunitats, una partida. La de les finestres ja ha avançat els diners. La dels baixants té aigua a l’escala.'),
      s.relationships.jointCase ? tr('He assegut el comitè i en Bernat a la mateixa taula. Ara em pregunten qui pot obligar-lo a signar.') : tr('El comitè vol que garanteixi deu contractes. Els pot signar en Bernat. A mi em toca donar la cara.'),
      tr('Gabinet ha escrit «llocs creats». Ratllo «llocs» i hi poso «jornades». Em pregunten si cal refer tots els cartells.')
    ][s.turn - 1]
  }
  if (role === 'Laia') {
    if (s.turn === 8 && m.organised) return tr('En Pau ja ha convençut dues diputades. Ara em demana que hi posi la cara.')
    if (s.turn === 11 && m.firstDebt) return tr('Des del mes ') + m.firstDebt + tr(' sé què és haver de negociar el lloguer. Per això torno a mirar ofertes del Vapor.')
    if (s.turn === 7 && s.stress >= 75) return tr('Torno a obrir el joc per descansar. Al cap d’un minut ja em sento culpable de no estar estudiant.')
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
      lines.push(tr('Bernat · Direcció del Vapor\n«He signat ') + m.firstCuts + tr(' acomiadaments. El consell em demana que mantingui almenys 20 M€ de benefici. He signat al peu de l’últim full. No he girat el primer.»'))
      break
    case 2:
      lines.push(tr('Núria · Consellera de Treball\n') + (s.repairs
        ? tr('La Núria baixa al portal amb l’ordre d’obres. En Pau li pregunta si podria entrar a la pròxima promoció.')
        : tr('La Núria guarda la carpeta dels baixants. Quan surt, en Pau li ensenya la carta d’acomiadament. «I fins que hi hagi pressupost, què faig?»')))
      break
    case 3:
      lines.push(tr('Laia · La Marta, del torn de tarda\n') + (m.firstDismissal
        ? tr('La Marta em torna la tassa que havia deixat a la taula. «Quan automatitzin el meu torn, vindràs a explicar què us han fet?»')
        : tr('La Marta fa una còpia del nostre acord de jornada. «Quan els robots arribin al torn de tarda, els ensenyaré això.»')))
      break
    case 4:
      lines.push(tr('Laia · En Pau i el curs de ') + tr(m.pauCourse) + '\n' + (m.firstDismissal
        ? tr('En Pau ha entrat a ') + tr(m.pauCourse) + '. ' + (s.trade === m.pauTrade ? tr('Compartirem aula. Després competirem pels mateixos clients.') : tr('Ens prometem passar-nos els encàrrecs que siguin de l’altre ofici.'))
        : tr('M’ha demanat que li avanci els diners de les eines. Encara tinc nòmina; ell fa quatre mesos que no en té.')))
      break
    case 5:
      lines.push(tr('Laia · El primer pressupost d’en Pau\n') + (m.pauSecure
        ? tr('Ha pogut omplir l’agenda. M’envia una foto de les eines damunt la primera factura.')
        : tr('Les eines ja són a casa. La llibreta d’encàrrecs encara és buida. «El primer encàrrec que m’han ofert era per sota del cost del material.»')))
      break
    case 6: {
      const old = economy(before)
      const change = e.living - old.living
      lines.push(tr('Núria · El recompte del ple\n') + (s.sharing
        ? tr('Amb el repartiment, ') + e.pipes.living + tr(' de ') + s.pipes + tr(' llauners i ') + e.wood.living + tr(' de ') + s.wood + tr(' fusters arriben al mínim. ') +
          (change < 0 ? tr('Als tallers amb massa poca feina, repartir les hores deixa fins i tot els veterans per sota del mínim. En total, ') + (-change) + tr(' persones menys hi arriben.')
            : tr('Al barri hi arriben ') + e.living + tr(' persones; abans, ') + old.living + '.')
        : tr('La Núria rep els pressupostos que han quedat sense signar. ') + (m.pauSecure ? tr('En Pau ha conservat la clientela.') : tr('En Pau li deixa la seva llibreta. «Compti quantes pàgines he omplert.»'))))
      break
    }
    case 7:
      lines.push(tr('Pau · La reunió de demà\n') + (m.organised
        ? tr('En Pau truca als companys de curs. Vindran a l’assemblea a defensar el torn de la Marta a la fàbrica. Dues diputades accepten donar suport al conveni.')
        : tr('En Pau té una instal·lació a primera hora. No arribarà a l’assemblea de la fàbrica. La Marta demana a la Laia que hi vagi.')))
      break
    case 8:
      lines.push(tr('Marta → Laia · El torn de tarda\n') + (m.testimony ? tr('«He reconegut la teva veu a la plaça. Gràcies per tornar.»') : tr('«T’he guardat un lloc fins que han plegat les cadires.»')) +
        (s.protection ? tr(' Desa el conveni al costat del contracte.') : tr(' S’endú la tassa a casa per si demà no la deixen entrar.')))
      break
    case 9:
      lines.push('Marta · ' + (m.martaLostJob ? tr('La targeta no obre\nÉs una de les trenta persones acomiadades de la fàbrica. Cancel·la la reforma del pis. Al pressupost hi havia el telèfon del taller del barri.') :
        tr('Un altre dilluns\n') + (s.protection ? tr('En Bernat ha hagut de respectar el conveni.') : tr('Sense cap llei que l’hi obligui, en Bernat ha mantingut el torn.')) + tr(' La Marta conserva la feina a la fàbrica i torna a deixar-hi la tassa.')))
      break
    case 10:
      lines.push(tr('Pau · La llibreta\nVa perdre la feina a les oficines del Vapor. Ara és ') + tr(m.pauTrade === 'wood' ? 'fuster' : 'llauner') + '. ' + (m.pauSecure ? tr('Hi ha prou comandes de ') + tr(m.pauCourse) + tr(' perquè en Pau pugui viure de l’ofici.') :
        tr('En Pau ja suma ') + m.pauDryMonths + tr(' mesos sense prou encàrrecs. Ha apuntat al marge el telèfon de recursos humans.')))
      break
    case 11:
      lines.push(tr('Bernat · La reunió del consell\n') + (s.margin < 20 ? tr('El benefici queda per sota dels 20 M€ exigits. El consell convoca una votació sobre el seu càrrec.') :
        tr('El consell confirma en Bernat al càrrec.')) + (m.martaBack ? tr(' La Marta rep una de les deu ofertes de suport a les oficines.') : m.pauBack ? tr(' Una de les deu places de suport a les oficines és per a en Pau.') : ''))
      break
    case 12:
      lines.push(tr('Núria · Balanç del primer any\n') + (e.tension >= 60 ? tr('La plaça s’omple de llibretes buides. Els socis de govern amenacen de retirar el suport a la Núria.') :
        tr('Els socis renoven el pacte. La Núria porta al despatx les llibretes que li van deixar al ple.')))
  }
  if (month <= 12 && s.pay < before.pay) {
    const reason = s.job === 'waiting' || s.job === 'course' ? tr('Ara depenc de la prestació.') :
      before.job === 'course' ? tr('El diploma no incloïa clients.') : tr('Han caigut els encàrrecs del meu ofici.')
    lines.push('Laia · ' + reason + tr(' Passo de ') + before.pay + tr(' a ') + s.pay + tr(' € al mes.'))
  }
  if (m.firstDebt === month) lines.push(tr('Laia · He esgotat els estalvis. Demano que em deixin pagar el lloguer en dos terminis.'))
  if (s.stress >= 75 && before.stress < 75) lines.push(tr('Laia · A les quatre encara estic desperta. Escric «demà no puc» al grup d’amics. No ho envio.'))
  return lines.join('\n\n')
}

function closingVoice(s, role, e) {
  if (role === 'Direcció') {
    const verdict = s.margin < 20 ? tr('A les nou he de tornar la targeta. La meva.') :
      tr('M’han renovat. A la reunió ja m’han preguntat si l’any vinent podríem funcionar amb menys caps de departament.')
    return 'Bernat · ' + (s.rehired ? tr('A suport han recuperat una comanda que donàvem per perduda. Al resum del consell només hi surten les deu nòmines.') :
      tr('A la carpeta de dividends encara hi ha el pressupost dels deu llocs de suport que no vaig obrir.')) + '\n\n' + verdict
  }
  if (role === 'Govern') {
    const lost = s.lives.votes.filter(v => !v.approved).length
    const lastVote = s.lives.votes.at(-1)?.month
    const silence = s.funds < 5 && lastVote && lastVote < 35
      ? tr(' L’última votació va ser el mes ') + lastVote + tr('. Després van continuar arribant peticions. Al balanç no hi surten.') : ''
    return 'Núria · ' + (lost ? tr('He deixat ') + lost + tr(' propostes rebutjades damunt la taula. A la carpeta hi ha les dates dels plens. Al dors, a llapis, els dies que vencien les factures.') :
      tr('He repassat les actes. Fins i tot les obres aprovades tenen dues dates: quan ens les van demanar i quan vam poder votar-les.')) + silence +
      (e.tension >= 60 ? tr('\n\nDemà vindran a buscar les claus del despatx. No sé a qui he de passar les trucades del barri.') :
        tr('\n\nEl pacte aguanta. Dilluns tornaré al bloc. Aquest cop hi vaig sense el fotògraf.'))
  }
  return tr('Laia · En dos anys he passat ') + s.lostTime + tr(' vespres buscant ingressos o mirant cursos. ') +
    (s.nights ? tr('En tota la partida n’he reservat ') + s.nights + tr(' per al nostre joc.') : tr('No he tornat a tocar el nostre joc.')) +
    (s.keptSaturday ? tr('\n\nDissabte en Pau m’espera al revolt. Aquest cop no anem a treballar.') :
      tr('\n\nSurto a cobrir el torn de dissabte. Al revolt em paro a contestar la foto d’en Pau. Ja faig tard.')) +
    tr('\n\nNo em fa por haver d’aprendre coses noves. Em fa por passar-me la vida aprenent a sobreviure sense tenir temps de viure.')
}

function epilogues(s, e) {
  const m = s.lives
  const votes = m.votes.filter(v => v.approved).length
  const work = { factory: tr('Continuo programant la línia del Vapor.'), office: tr('He tornat al Vapor, ara a suport tècnic.'),
    waiting: tr('Continuo a l’atur.'), pipes: tr('Faig de llaunera.'), wood: tr('Faig de fustera.') }
  return [
    ['Laia', work[s.job] + ' ' + (s.balance < 0 ? tr('Dec ') + (-s.balance) + tr(' €. Faig comptes abans d’acceptar fins i tot un cafè.') :
      m.firstDebt ? tr('He sortit dels números vermells. Encara guardo el missatge que vaig enviar al propietari.') : tr('Em queden ') + s.balance + tr(' € d’estalvis.')) +
      (m.difficultMonths ? tr(' He passat ') + m.difficultMonths + (m.difficultMonths === 1 ? tr(' mes') : tr(' mesos')) + tr(' amb l’estrès al límit.') : '')],
    ['Pau', tr('El primer mes va perdre la feina a les oficines. Va estudiar ') + tr(m.pauCourse) + '. ' +
      (m.pauBack ? tr('Ha tornat al Vapor per arreglar les incidències de l’assistent que el va substituir.') :
        m.pauSecure ? tr('Ara viu de l’ofici. Ha guardat el primer pressupost al costat de la carta d’acomiadament.') :
          tr('Encara no pot viure dels encàrrecs. Ha tornat a preguntar a l’escola quan comença el curs següent.')) +
      (m.organised ? tr(' El grup que va reunir per defensar la Marta es continua trobant els dijous.') : '')],
    ['Marta', m.martaLostJob ? (m.martaBack ? tr('Va perdre el torn de tarda. Ara atén incidències a les oficines. Ha tornat a demanar pressupost per al pis.') :
      tr('Va ser una dels trenta acomiadats. La reforma continua aturada. La tassa del vestidor és a la cuina de casa.')) :
      (s.protection ? tr('El conveni li va salvar la feina.') : tr('Va conservar la feina perquè la direcció va optar per reformar el taller.')) +
      (m.testimony ? tr(' Ara acompanya altres equips als plens, i explica què li va costar parlar el primer dia.') : tr(' Encara guarda una còpia del contracte a casa.'))],
    [tr('Bernat · Direcció'), tr('Va signar els primers ') + m.firstCuts + tr(' acomiadaments. ') +
      (s.margin < 20 ? tr('El consell no li renova el contracte: ha quedat per sota dels 20 M€ que li exigien.') :
        tr('Conserva el càrrec amb un resultat de ') + s.margin + tr(' M€.')) +
      (s.margin < 20 ? (s.privateGate ? tr(' L’últim dia, seguretat li obre la reixa que va fer instal·lar.') : tr(' Quan surt amb la capsa, encara se senten les eines del pati.')) :
        s.privateGate ? tr(' Per arribar al despatx passa per la reixa que va fer instal·lar.') : tr(' Des del despatx sent les eines del taller que va obrir al pati.'))],
    [tr('Núria · Govern'), tr('Va aconseguir aprovar ') + votes + tr(' de ') + m.votes.length + tr(' propostes sotmeses a votació. ') +
      (e.tension >= 60 ? tr('Amb la tensió social al ') + e.tension + tr(' %, perd la majoria i deixa la conselleria.') :
        e.total === e.living ? tr('Renova el pacte. Tothom arriba al mínim, però en Pau li demana que no tanqui l’escola.') :
          tr('Continua al Govern. Al primer ple haurà de respondre per les ') + (e.total - e.living) + tr(' persones que no arriben al mínim.'))]
  ]
}
