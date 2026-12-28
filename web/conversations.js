const speakers = { Laia: 'Laia', Direcció: 'Bernat', Govern: 'Núria' }

// Each reply belongs to the person who gave it, even after switching viewpoint.
function conversation(s, role) {
  const month = s.turn - 1
  const me = speakers[role]
  const ties = s.relationships
  const first = ties.minutes
  const second = ties.ledger
  if (month === 2) {
    const files = tr('A l’acta de la formació diu que l’assistent ens trauria feina repetitiva. No diu res de les nòmines.')
    const meeting = {
      Laia: {
        title: tr('Un àudio al replà'),
        question: (s.petition ? tr('Ja he entregat les signatures. Et volia preguntar una cosa sense ningú al davant.') : tr('Ahir vaig sentir el curs des del replà. No vaig picar.')) +
          ' ' + files + tr(' Demà ho llegiré al comitè. Vindràs? Si et complica la feina, digues-m’ho.'),
        answers: [
          [tr('Hi aniré. Però no parlis per mi.'), tr('Fet. I dissabte, si vols, acabem les bicicletes.')],
          [tr('Encara he d’entrar per aquella porta. Em fa por.'), tr('Ho entenc. Parlaré amb la Marta, la del torn de tarda.')]
        ]
      },
      Bernat: {
        title: tr('Reclamació de l’equip de comandes'),
        question: tr('Soc en Pau. Vaig formar l’assistent. ') + (s.lives.firstCuts === 40 ? tr('Dels quaranta que hem sortit, tres encara rebem consultes del Vapor.') : tr('Vau recol·locar vint persones. Vull saber com vau triar els noms.')) +
          ' ' + files + tr(' Ho defensareu davant del comitè?'),
        answers: [
          [tr('Hi seré. Porteu l’acta sencera.'), tr('També hi portaré els correus que ens arriben fora de contracte.')],
          [tr('Que ho tramiti personal. No hi intervindré.'), tr('Doncs ho presentaré amb la Marta, del torn de tarda. En demanaré còpia segellada.')]
        ]
      },
      Núria: {
        title: tr('Al registre de la conselleria'),
        question: tr('Consellera, soc en Pau, el veí dels baixants. ') + (s.repairs ? tr('Gràcies per l’obra. Avui vinc per un altre motiu.') : tr('Les obres poden esperar. La reunió del comitè és demà.')) +
          tr(' Treballava a comandes del Vapor. ') + files + tr(' Hi vindreu a escoltar què ens van prometre?'),
        answers: [
          [tr('Hi aniré com a observadora. No puc prometre readmissions.'), tr('Em basta que en quedi constància. Ja he demanat torn de paraula.')],
          [tr('Si hi vaig, semblarà que ja hem pres partit.'), tr('Entesos. Hi aniré amb la Marta, del torn de tarda. Aquí té el número de registre.')]
        ]
      }
    }
    return { key: 'minutes', from: 'Pau', to: me, ...meeting[me] }
  }
  if (month === 5) {
    const memory = first.by === me
      ? first.yes ? tr('En Pau diu que vas ser a la reunió del comitè.') : tr('En Pau em va demanar que l’acompanyés perquè no hi vas venir.')
      : first.yes ? tr('He llegit l’acta de la reunió d’en Pau amb ') + first.by + '.' : tr('Vaig acompanyar en Pau al comitè.')
    const request = {
      Laia: tr('Soc la Marta, del torn de tarda. Em deixes comparar els teus ingressos amb els d’en Pau? Sense noms, però incloent-hi les setmanes dolentes.'),
      Bernat: tr('Parlo pel torn de tarda. Em deixaràs contrastar les factures dels tallers amb les comandes del Vapor, encara que el consell s’enfadi?'),
      Núria: tr('Porto les xifres del torn de tarda. Llegiràs al ple el que cobren de debò els graduats, encara que et faci quedar malament?')
    }
    return {
      key: 'ledger', from: 'Marta', to: me, title: tr('El revers del diploma'),
      question: memory + ' ' + (s.lives.pauSecure ? tr('A en Pau li ha anat bé. L’escola vol fer servir la seva foto per anunciar el curs.') :
        tr('A la foto de l’escola en Pau somriu. A la llibreta no hi té prou comandes.')) + ' ' + request[me],
      answers: [
        [{
          Laia: tr('Sí. Compta també els dies que no cobro.'),
          Bernat: tr('Obriré els llibres de compres al comitè.'),
          Núria: tr('Llegiré les xifres al ple, també les dels mesos dolents.')
        }[me], tr('Portaré els comptes sense noms. Els diputats ens han donat cinc minuts.')],
        [{ Laia: tr('Al barri tothom sabria qui soc.'), Bernat: tr('No puc exposar els preus dels proveïdors.'), Núria: tr('No les defensaré sense un informe oficial.') }[me],
          tr('Demanaré al torn de tarda que reculli testimonis. No tindran els mateixos números, però tindran veu.')]
      ]
    }
  }
  if (month === 9) {
    const trust = second.by === me
      ? second.yes ? tr('La Marta m’ha ensenyat els comptes que vas acceptar fer públics.') : tr('Quan la Marta et va demanar les xifres li vas dir que no.')
      : second.yes ? tr('Tinc la llibreta que va preparar la Marta.') : tr('Només tinc els testimonis del torn de tarda.')
    const situation = s.lateCuts ? tr('Han acomiadat la Marta de la fàbrica. Ara és ella qui necessita que algú li obri la porta.') :
      tr('La Marta ha conservat la feina a la fàbrica i vol que els que van marxar tinguin una segona oportunitat.')
    const ask = {
      Laia: tr('Els errors de l’assistent ens donen arguments per recuperar deu llocs de suport a les oficines. Si el Vapor ens rep, defensaràs una convocatòria oberta encara que acabem competint per la mateixa plaça?'),
      Bernat: tr('L’assistent que em va substituir acumula errors. Acceptaràs revisar-los amb nosaltres i parlar de recuperar deu llocs a les oficines abans de repartir els diners?'),
      Núria: tr('L’assistent que em va substituir acumula errors. Convocaràs el Vapor i el comitè per parlar de recuperar deu llocs a les oficines abans que reparteixin dividends?')
    }
    return {
      key: 'hearing', from: 'Pau', to: me, title: { Laia: tr('A la porta de casa'), Bernat: tr('Sol·licitud de reunió'), Núria: tr('Una taula de negociació') }[me],
      question: trust + ' ' + situation + ' ' + ask[me],
      answers: [
        [{ Laia: tr('Sí. Si obren places, jo també m’hi presentaré.'), Bernat: tr('Revisarem les incidències abans de tancar els comptes.'), Núria: tr('Convocaré les dues parts. No tinc el vot del consell.') }[me],
          tr('Portaré tres comandes que l’assistent encara no ha resolt. Les conec de memòria.')],
        [tr('No m’hi comprometo.'), tr('Entesos. Publicarem les incidències al tauler del bloc. Ja no esperarem que ens truquin.')]
      ]
    }
  }
  return null
}

function answerConversation(s, talk, index) {
  const [reply, response] = talk.answers[index]
  const record = { by: talk.to, yes: index === 0 }
  const relationships = { ...s.relationships, [talk.key]: record }
  const history = [...s.history]
  history[history.length - 1] += '\n\n' + talk.title + '\n' + talk.from + ': ' + talk.question +
    '\n' + talk.to + ': ' + reply + '\n' + talk.from + ': ' + response
  return { ...s, relationships, history }
}

const namedPerson = { Laia: tr('la Laia'), Bernat: tr('en Bernat'), Núria: tr('la Núria') }

// Laia hears the news from someone she knows. The other viewpoints read it as an outside account.
function initiative(month, s, role) {
  const ties = s.relationships
  const course = tr(s.lives.pauCourse)
  const tell = (toLaia, account) => role === 'Laia' ? toLaia : account
  if (month === 3 && ties.minutes) {
    const { by, yes } = ties.minutes
    ties.delegate = yes ? by : 'Marta'
    if (!yes) return tell(
      tr('Marta · «Soc del torn de tarda de la fàbrica. Com que ningú més hi podia anar, acompanyaré jo en Pau al comitè d’empresa. Des d’avui preparem junts les reunions.»'),
      tr('La Marta, del torn de tarda de la fàbrica, acompanya en Pau al comitè d’empresa. Des d’avui preparen junts les reunions.'))
    if (by === 'Laia') return tell(
      tr('Pau · «Gràcies per acompanyar-me al comitè d’empresa. Ja consta en acta: ens van prometre que l’assistent només ens trauria feina repetitiva.»'),
      tr('En Pau i la Laia van al comitè d’empresa. Fan constar en acta que el Vapor va prometre que l’assistent només trauria feina repetitiva.'))
    return by === 'Bernat' ? tell(
      tr('Pau · «En Bernat ha vingut al comitè d’empresa. Li he fet llegir en veu alta el que ens va prometre: que l’assistent només ens trauria feina repetitiva. Ja consta en acta.»'),
      tr('Al comitè d’empresa, en Pau fa llegir a en Bernat la promesa que l’assistent només trauria feina repetitiva. Demana que consti en acta.')) : tell(
      tr('Pau · «La Núria ha vingut al comitè d’empresa i ha pres nota del que ens va prometre el Vapor. La Marta, de la fàbrica, vol que en guardi una còpia segellada.»'),
      tr('La Núria escolta al comitè d’empresa què va prometre el Vapor als treballadors. La Marta, de la fàbrica, demana a en Pau que en guardi una còpia segellada.'))
  }
  if (month === 4 && ties.minutes) {
    const { by, yes } = ties.minutes
    if (by !== 'Laia') return yes ? tell(
      tr('Pau · «M’han agafat a ') + course + tr('. He deixat a secretaria una còpia de l’acta del comitè. Que sàpiguen d’on venim.»'),
      tr('En Pau entra a ') + course + tr('. Deixa a secretaria una còpia de l’acta del comitè.')) : tell(
      tr('Pau · «M’han agafat a ') + course + tr('. La Marta farà córrer el telèfon de l’escola entre els del torn de tarda.»'),
      tr('En Pau entra a ') + course + tr('. La Marta passa el telèfon de l’escola als companys del torn de tarda.'))
    return yes ? tell(
      tr('Pau · «T’ho dic abans que surti la llista: m’han agafat a ') + course + tr('. Gràcies per haver vingut al comitè.»'),
      tr('En Pau entra a ') + course + tr('. La primera a saber-ho és la Laia, que el va acompanyar al comitè.')) : tell(
      tr('Marta · «En Pau ha entrat a ') + course + tr('. No sabia com dir-t’ho. Des que no el vas acompanyar al comitè, li costa parlar amb tu.»'),
      tr('En Pau entra a ') + course + tr(' i ho explica a la Marta. A la Laia, que no el va acompanyar al comitè, encara no sap com dir-li-ho.'))
  }
  if (month === 6 && ties.ledger) {
    const { by, yes } = ties.ledger
    if (!yes) return tell(
      tr('Marta · «No he pogut portar al ple què cobren de debò els graduats. Al torn de tarda hem començat a recollir testimonis pel nostre compte.»'),
      tr('La Marta no pot portar al ple què cobren de debò els graduats. Els companys del torn de tarda comencen a recollir testimonis.'))
    const outcome = s.sharing ? tr('Demà es reparteixen els primers encàrrecs.') : tr('No n’hi ha hagut prou per repartir els encàrrecs.')
    const source = { Laia: tr('Gràcies per deixar-me els teus comptes.'), Bernat: tr('En Bernat ens ha obert els llibres de compres.'), Núria: tr('La Núria ha llegit les nostres xifres al ple.') }[by]
    return tell(
      tr('Marta · «') + source + tr(' Dues diputades ens han donat suport. ') + outcome + tr('»'),
      tr('Al ple es llegeix què cobren de debò els graduats, amb els comptes que ha recollit la Marta. Dues diputades li donen suport. ') + outcome)
  }
  if (month === 7 && ties.ledger) {
    ties.alliance = s.lives.organised || ties.ledger.yes
    if (!ties.alliance) return tell(
      tr('Marta · «En Pau i jo no ens posem d’acord sobre si cal fer públics els comptes. Portaré a la Núria els testimonis del meu torn.»'),
      tr('La Marta i en Pau no es posen d’acord sobre si cal fer públics els comptes. Ella proposa portar a la Núria els testimonis del torn de tarda.'))
    return s.lives.organised ? tell(
      tr('Pau · «A mi ja em van acomiadar. Demà explicaré a l’assemblea què va passar a les oficines perquè a la Marta no li passi el mateix.»'),
      tr('En Pau, acomiadat de les oficines, es compromet a explicar el seu cas a l’assemblea per defensar els llocs de la fàbrica.')) : tell(
      tr('Pau · «Demà no arribaré a l’assemblea de la fàbrica. He deixat la meva llibreta de comptes a la Marta perquè la llegeixi per mi.»'),
      tr('En Pau no arribarà a l’assemblea de la fàbrica. Deixa la seva llibreta de comptes a la Marta perquè la llegeixi per ell.'))
  }
  if (month === 8 && ties.ledger) {
    ties.martaTrustsLaia = !!s.strike || (ties.ledger.by === 'Laia' && ties.ledger.yes)
    return ties.martaTrustsLaia ? tell(
      tr('Marta · «T’he deixat una còpia de les actes del comitè. Si em fan fora de la fàbrica, vull que les tinguis tu.»'),
      tr('La Marta deixa a la Laia una còpia de les actes del comitè, per si la fan fora de la fàbrica.')) : tell(
      tr('Pau · «La Marta m’ha demanat que li guardi les actes del comitè, per si la fan fora de la fàbrica. A tu encara no sap com demanar-t’ho.»'),
      tr('La Marta demana a en Pau que li guardi les actes del comitè, per si la fan fora de la fàbrica.'))
  }
  if (month === 10 && ties.hearing) {
    ties.jointCase = ties.hearing.yes && (ties.ledger.yes || ties.alliance)
    const marta = s.lives.martaLostJob ? tr('acomiadada de la fàbrica') : tr('de la fàbrica')
    if (ties.jointCase) return tell(
      tr('Pau · «Ja no treballo al Vapor, però encara conec les comandes. Amb la Marta, ') + marta + tr(', hem demostrat que l’assistent s’equivoca. La Núria ha convocat en Bernat perquè proposi com recuperar deu llocs de suport a les oficines.»'),
      tr('En Pau portava les comandes del Vapor abans que l’acomiadessin. Amb la Marta, ') + marta + tr(', demostra que l’assistent que el va substituir s’equivoca. La Núria demana a en Bernat una proposta per recuperar deu llocs de suport a les oficines.'))
    return ties.hearing.yes ? tell(
      tr('Pau · «En Bernat ens ha escoltat a la Marta i a mi per separat. Sense un informe conjunt dels errors de l’assistent, el consell no es compromet a recuperar cap lloc a les oficines.»'),
      tr('En Bernat escolta en Pau i la Marta per separat. Sense un informe conjunt dels errors de l’assistent, el consell no es compromet a recuperar cap lloc a les oficines.')) : tell(
      tr('Pau · «He penjat a l’escala les comandes que l’assistent del Vapor no ha sabut resoldre. Avui tres veïns hi han afegit reclamacions.»'),
      tr('En Pau penja a l’escala del bloc les comandes que l’assistent del Vapor no ha sabut resoldre. Tres veïns hi afegeixen reclamacions.'))
  }
  if (month === 11 && ties.hearing) {
    ties.boardTrust = !!s.rehired
    if (s.rehired) return tell(
      tr('Pau · «En Bernat m’ho ha confirmat: recuperen deu llocs de suport a les oficines. Aquesta vegada el comitè podrà revisar la llista.»'),
      tr('En Bernat autoritza deu llocs de suport a les oficines i ho comunica a en Pau. Aquesta vegada el comitè podrà revisar la llista.'))
    return ties.jointCase ? tell(
      tr('Pau · «En Bernat tenia les proves dels errors de l’assistent. Tot i això, el consell paga dividends i no recupera cap lloc a les oficines. La Núria li ha dit que, a partir d’ara, tot per escrit.»'),
      tr('Tot i les proves dels errors de l’assistent, el consell paga dividends i no recupera cap lloc a les oficines. La Núria exigeix a en Bernat que, a partir d’ara, tot sigui per escrit.')) : tell(
      tr('Pau · «El consell del Vapor paga dividends i no recupera cap lloc a les oficines. En Bernat no anirà ni a la roda de premsa.»'),
      tr('El consell del Vapor paga dividends i no recupera cap lloc a les oficines. En Bernat avisa la Núria que no anirà a la roda de premsa.'))
  }
  if (month === 12 && ties.hearing) {
    const { by, yes } = ties.hearing
    const person = namedPerson[by]
    if (!yes && by !== 'Laia') return tell(
      tr('Marta · «Vam demanar una reunió a ') + person + tr(' i no s’hi va comprometre. En Pau i jo continuarem reclamant per escrit. He guardat els justificants.»'),
      tr('La Marta i en Pau no van aconseguir que ') + person + tr(' es comprometés a una reunió. Continuaran reclamant per escrit.'))
    if (!yes) return tell(
      tr('Pau · «Al final vam fer la reunió al replà. Encara hi ha una cadira lliure, si algun dia vols venir.»'),
      tr('En Pau fa la reunió al replà del bloc. Guarda una cadira lliure per a la Laia.'))
    if (s.rehired) return tell(
      tr('Pau · «Deu persones tornaran a entrar a les oficines del Vapor. ') + (by === 'Laia' ? tr('Tu em vas dir que sí quan tot just ho demanàvem.') : tr('Quan ho vam demanar a ') + person + tr(', em va dir que sí.')) + tr(' Encara en guardo la resposta.»'),
      tr('Deu persones tornaran a entrar a les oficines del Vapor. En Pau encara guarda la resposta de ') + person + tr(', que li va donar suport.'))
    if (by === 'Bernat') return tell(
      tr('Pau · «En Bernat em va dir que ens escoltaria. No sabia que els diners dels deu llocs ja eren per als dividends.»'),
      tr('En Pau retreu a en Bernat que els escoltés quan els diners dels deu llocs ja eren per als dividends.'))
    return tell(
      tr('Pau · «No hem recuperat els llocs de les oficines, però aquest cop no he hagut de parlar sol. ') + (by === 'Laia' ? tr('Gràcies.»') : tr('La Núria ens hi va ajudar.»')),
      tr('No es recuperen els llocs de les oficines. En Pau agraeix a ') + person + tr(' que aquest cop no hagi hagut de parlar sol.'))
  }
  return ''
}

function lastWords(s) {
  const r = s.relationships
  if (!r.hearing) return []
  const laia = [r.hearing, r.minutes].find(reply => reply.by === 'Laia')
  return [
    laia ? laia.yes ? tr('En Pau encara em reserva una cadira a les reunions.') : tr('En Pau i jo encara ens saludem al replà. Ja no em demana que l’acompanyi.') :
      r.martaTrustsLaia ? tr('La Marta encara em confia les actes del torn.') :
        s.job === 'factory' ? tr('Al canvi de torn encara miro qui falta abans de posar la línia en marxa.') :
          tr('Les notícies de la fàbrica m’arriben a través dels antics companys.'),
    r.alliance ? tr('Amb la Marta han convertit les trobades del comitè en un consultori per als veïns.') : tr('Amb la Marta encara discrepen sobre si cal publicar els comptes.'),
    r.martaTrustsLaia ? tr('Quan té un dubte, la primera trucada és per a la Laia.') : tr('En Pau encara li guarda el dossier.'),
    r.boardTrust ? tr('Ha acceptat que el comitè revisi les contractacions.') : tr('Ara els veïns envien les reclamacions directament al consell.'),
    r.jointCase ? r.boardTrust ? (s.margin < 20 || economy(s).tension >= 60 ? tr('El número directe que va aconseguir per al comitè ja no connecta els dos despatxos.') : tr('Conserva el telèfon directe d’en Bernat.')) : tr('No ha tornat a parlar amb en Bernat sense testimonis.') :
      tr('La pròxima reunió amb els treballadors la farà al barri, sense la direcció.')
  ]
}
