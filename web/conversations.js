const speakers = { Laia: 'Laia', Direcció: 'Bernat', Govern: 'Núria' }

// Each reply belongs to the person who gave it, even after switching viewpoint.
function conversation(s, role) {
  const month = s.turn - 1
  const me = speakers[role]
  const ties = s.relationships
  const first = ties.minutes
  const second = ties.ledger
  if (month === 2) {
    const files = 'A l’acta de la formació diu que l’assistent ens trauria feina repetitiva. No diu res de les nòmines.'
    const meeting = {
      Laia: {
        title: 'Un àudio al replà',
        question: (s.petition ? 'Ja he entregat les signatures. Et volia preguntar una cosa sense ningú al davant.' : 'Ahir vaig sentir el curs des del replà. No vaig picar.') +
          ' ' + files + ' Demà ho llegiré al comitè. Vindràs? Si et complica la feina, digues-m’ho.',
        answers: [
          ['Hi aniré. Però no parlis per mi.', 'Fet. I dissabte, si vols, acabem les bicicletes.'],
          ['Encara he d’entrar per aquella porta. Em fa por.', 'Ho entenc. Parlaré amb la Marta, la del torn de tarda.']
        ]
      },
      Bernat: {
        title: 'Reclamació de l’equip de comandes',
        question: 'Soc en Pau. Vaig formar l’assistent. ' + (s.lives.firstCuts === 40 ? 'Dels quaranta que hem sortit, tres encara rebem consultes del Vapor.' : 'Vau recol·locar vint persones. Vull saber com vau triar els noms.') +
          ' ' + files + ' Ho defensareu davant del comitè?',
        answers: [
          ['Hi seré. Porteu l’acta sencera.', 'També hi portaré els correus que ens arriben fora de contracte.'],
          ['Que ho tramiti personal. No hi intervindré.', 'Doncs ho presentaré amb la Marta, del torn de tarda. En demanaré còpia segellada.']
        ]
      },
      Núria: {
        title: 'Al registre de la conselleria',
        question: 'Consellera, soc en Pau, el veí dels baixants. ' + (s.repairs ? 'Gràcies per l’obra. Avui vinc per un altre motiu.' : 'Les obres poden esperar. La reunió del comitè és demà.') +
          ' Treballava a comandes del Vapor. ' + files + ' Hi vindreu a escoltar què ens van prometre?',
        answers: [
          ['Hi aniré com a observadora. No puc prometre readmissions.', 'Em basta que en quedi constància. Ja he demanat torn de paraula.'],
          ['Si hi vaig, semblarà que ja hem pres partit.', 'Entesos. Hi aniré amb la Marta, del torn de tarda. Aquí té el número de registre.']
        ]
      }
    }
    return { key: 'minutes', from: 'Pau', to: me, ...meeting[me] }
  }
  if (month === 5) {
    const memory = first.by === me
      ? first.yes ? 'En Pau diu que vas ser a la reunió del comitè.' : 'En Pau em va demanar que l’acompanyés perquè no hi vas venir.'
      : first.yes ? 'He llegit l’acta de la reunió d’en Pau amb ' + first.by + '.' : 'Vaig acompanyar en Pau al comitè.'
    const request = {
      Laia: 'Soc la Marta, del torn de tarda. Em deixes comparar els teus ingressos amb els d’en Pau? Sense noms, però incloent-hi les setmanes dolentes.',
      Bernat: 'Parlo pel torn de tarda. Em deixaràs contrastar les factures dels tallers amb les comandes del Vapor, encara que el consell s’enfadi?',
      Núria: 'Porto les xifres del torn de tarda. Llegiràs al ple el que cobren de debò els graduats, encara que et faci quedar malament?'
    }
    return {
      key: 'ledger', from: 'Marta', to: me, title: 'El revers del diploma',
      question: memory + ' ' + (s.lives.pauSecure ? 'A en Pau li ha anat bé. L’escola vol fer servir la seva foto per anunciar el curs.' :
        'A la foto de l’escola en Pau somriu. A la llibreta no hi té prou comandes.') + ' ' + request[me],
      answers: [
        [{
          Laia: 'Sí. Compta també els dies que no cobro.',
          Bernat: 'Obriré els llibres de compres al comitè.',
          Núria: 'Llegiré les xifres al ple, també les dels mesos dolents.'
        }[me], 'Portaré els comptes sense noms. Els diputats ens han donat cinc minuts.'],
        [{ Laia: 'Al barri tothom sabria qui soc.', Bernat: 'No puc exposar els preus dels proveïdors.', Núria: 'No les defensaré sense un informe oficial.' }[me],
          'Demanaré al torn de tarda que reculli testimonis. No tindran els mateixos números, però tindran veu.']
      ]
    }
  }
  if (month === 9) {
    const trust = second.by === me
      ? second.yes ? 'La Marta m’ha ensenyat els comptes que vas acceptar fer públics.' : 'Quan la Marta et va demanar les xifres li vas dir que no.'
      : second.yes ? 'Tinc la llibreta que va preparar la Marta.' : 'Només tinc els testimonis del torn de tarda.'
    const situation = s.lateCuts ? 'Han acomiadat la Marta de la fàbrica. Ara és ella qui necessita que algú li obri la porta.' :
      'La Marta ha conservat la feina a la fàbrica i vol que els que van marxar tinguin una segona oportunitat.'
    const ask = {
      Laia: 'Els errors de l’assistent ens donen arguments per recuperar deu llocs de suport a les oficines. Si el Vapor ens rep, defensaràs una convocatòria oberta encara que acabem competint per la mateixa plaça?',
      Bernat: 'L’assistent que em va substituir acumula errors. Acceptaràs revisar-los amb nosaltres i parlar de recuperar deu llocs a les oficines abans de repartir els diners?',
      Núria: 'L’assistent que em va substituir acumula errors. Convocaràs el Vapor i el comitè per parlar de recuperar deu llocs a les oficines abans que reparteixin dividends?'
    }
    return {
      key: 'hearing', from: 'Pau', to: me, title: { Laia: 'A la porta de casa', Bernat: 'Sol·licitud de reunió', Núria: 'Una taula de negociació' }[me],
      question: trust + ' ' + situation + ' ' + ask[me],
      answers: [
        [{ Laia: 'Sí. Si obren places, jo també m’hi presentaré.', Bernat: 'Revisarem les incidències abans de tancar els comptes.', Núria: 'Convocaré les dues parts. No tinc el vot del consell.' }[me],
          'Portaré tres comandes que l’assistent encara no ha resolt. Les conec de memòria.'],
        ['No m’hi comprometo.', 'Entesos. Publicarem les incidències al tauler del bloc. Ja no esperarem que ens truquin.']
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

const namedPerson = { Laia: 'la Laia', Bernat: 'en Bernat', Núria: 'la Núria' }

// Laia hears the news from someone she knows. The other viewpoints read it as an outside account.
function initiative(month, s, role) {
  const ties = s.relationships
  const course = s.lives.pauCourse
  const tell = (toLaia, account) => role === 'Laia' ? toLaia : account
  if (month === 3 && ties.minutes) {
    const { by, yes } = ties.minutes
    ties.delegate = yes ? by : 'Marta'
    if (!yes) return tell(
      'Marta · «Soc del torn de tarda de la fàbrica. Com que ningú més hi podia anar, acompanyaré jo en Pau al comitè d’empresa. Des d’avui preparem junts les reunions.»',
      'La Marta, del torn de tarda de la fàbrica, acompanya en Pau al comitè d’empresa. Des d’avui preparen junts les reunions.')
    if (by === 'Laia') return tell(
      'Pau · «Gràcies per acompanyar-me al comitè d’empresa. Ja consta en acta: ens van prometre que l’assistent només ens trauria feina repetitiva.»',
      'En Pau i la Laia van al comitè d’empresa. Fan constar en acta que el Vapor va prometre que l’assistent només trauria feina repetitiva.')
    return by === 'Bernat' ? tell(
      'Pau · «En Bernat ha vingut al comitè d’empresa. Li he fet llegir en veu alta el que ens va prometre: que l’assistent només ens trauria feina repetitiva. Ja consta en acta.»',
      'Al comitè d’empresa, en Pau fa llegir a en Bernat la promesa que l’assistent només trauria feina repetitiva. Demana que consti en acta.') : tell(
      'Pau · «La Núria ha vingut al comitè d’empresa i ha pres nota del que ens va prometre el Vapor. La Marta, de la fàbrica, vol que en guardi una còpia segellada.»',
      'La Núria escolta al comitè d’empresa què va prometre el Vapor als treballadors. La Marta, de la fàbrica, demana a en Pau que en guardi una còpia segellada.')
  }
  if (month === 4 && ties.minutes) {
    const { by, yes } = ties.minutes
    if (by !== 'Laia') return yes ? tell(
      'Pau · «M’han agafat a ' + course + '. He deixat a secretaria una còpia de l’acta del comitè. Que sàpiguen d’on venim.»',
      'En Pau entra a ' + course + '. Deixa a secretaria una còpia de l’acta del comitè.') : tell(
      'Pau · «M’han agafat a ' + course + '. La Marta farà córrer el telèfon de l’escola entre els del torn de tarda.»',
      'En Pau entra a ' + course + '. La Marta passa el telèfon de l’escola als companys del torn de tarda.')
    return yes ? tell(
      'Pau · «T’ho dic abans que surti la llista: m’han agafat a ' + course + '. Gràcies per haver vingut al comitè.»',
      'En Pau entra a ' + course + '. La primera a saber-ho és la Laia, que el va acompanyar al comitè.') : tell(
      'Marta · «En Pau ha entrat a ' + course + '. No sabia com dir-t’ho. Des que no el vas acompanyar al comitè, li costa parlar amb tu.»',
      'En Pau entra a ' + course + ' i ho explica a la Marta. A la Laia, que no el va acompanyar al comitè, encara no sap com dir-li-ho.')
  }
  if (month === 6 && ties.ledger) {
    const { by, yes } = ties.ledger
    if (!yes) return tell(
      'Marta · «No he pogut portar al ple què cobren de debò els graduats. Al torn de tarda hem començat a recollir testimonis pel nostre compte.»',
      'La Marta no pot portar al ple què cobren de debò els graduats. Els companys del torn de tarda comencen a recollir testimonis.')
    const outcome = s.sharing ? 'Demà es reparteixen els primers encàrrecs.' : 'No n’hi ha hagut prou per repartir els encàrrecs.'
    const source = { Laia: 'Gràcies per deixar-me els teus comptes.', Bernat: 'En Bernat ens ha obert els llibres de compres.', Núria: 'La Núria ha llegit les nostres xifres al ple.' }[by]
    return tell(
      'Marta · «' + source + ' Dues diputades ens han donat suport. ' + outcome + '»',
      'Al ple es llegeix què cobren de debò els graduats, amb els comptes que ha recollit la Marta. Dues diputades li donen suport. ' + outcome)
  }
  if (month === 7 && ties.ledger) {
    ties.alliance = s.lives.organised || ties.ledger.yes
    if (!ties.alliance) return tell(
      'Marta · «En Pau i jo no ens posem d’acord sobre si cal fer públics els comptes. Portaré a la Núria els testimonis del meu torn.»',
      'La Marta i en Pau no es posen d’acord sobre si cal fer públics els comptes. Ella proposa portar a la Núria els testimonis del torn de tarda.')
    return s.lives.organised ? tell(
      'Pau · «A mi ja em van acomiadar. Demà explicaré a l’assemblea què va passar a les oficines perquè a la Marta no li passi el mateix.»',
      'En Pau, acomiadat de les oficines, es compromet a explicar el seu cas a l’assemblea per defensar els llocs de la fàbrica.') : tell(
      'Pau · «Demà no arribaré a l’assemblea de la fàbrica. He deixat la meva llibreta de comptes a la Marta perquè la llegeixi per mi.»',
      'En Pau no arribarà a l’assemblea de la fàbrica. Deixa la seva llibreta de comptes a la Marta perquè la llegeixi per ell.')
  }
  if (month === 8 && ties.ledger) {
    ties.martaTrustsLaia = !!s.strike || (ties.ledger.by === 'Laia' && ties.ledger.yes)
    return ties.martaTrustsLaia ? tell(
      'Marta · «T’he deixat una còpia de les actes del comitè. Si em fan fora de la fàbrica, vull que les tinguis tu.»',
      'La Marta deixa a la Laia una còpia de les actes del comitè, per si la fan fora de la fàbrica.') : tell(
      'Pau · «La Marta m’ha demanat que li guardi les actes del comitè, per si la fan fora de la fàbrica. A tu encara no sap com demanar-t’ho.»',
      'La Marta demana a en Pau que li guardi les actes del comitè, per si la fan fora de la fàbrica.')
  }
  if (month === 10 && ties.hearing) {
    ties.jointCase = ties.hearing.yes && (ties.ledger.yes || ties.alliance)
    const marta = s.lives.martaLostJob ? 'acomiadada de la fàbrica' : 'de la fàbrica'
    if (ties.jointCase) return tell(
      'Pau · «Ja no treballo al Vapor, però encara conec les comandes. Amb la Marta, ' + marta + ', hem demostrat que l’assistent s’equivoca. La Núria ha convocat en Bernat perquè proposi com recuperar deu llocs de suport a les oficines.»',
      'En Pau portava les comandes del Vapor abans que l’acomiadessin. Amb la Marta, ' + marta + ', demostra que l’assistent que el va substituir s’equivoca. La Núria demana a en Bernat una proposta per recuperar deu llocs de suport a les oficines.')
    return ties.hearing.yes ? tell(
      'Pau · «En Bernat ens ha escoltat a la Marta i a mi per separat. Sense un informe conjunt dels errors de l’assistent, el consell no es compromet a recuperar cap lloc a les oficines.»',
      'En Bernat escolta en Pau i la Marta per separat. Sense un informe conjunt dels errors de l’assistent, el consell no es compromet a recuperar cap lloc a les oficines.') : tell(
      'Pau · «He penjat a l’escala les comandes que l’assistent del Vapor no ha sabut resoldre. Avui tres veïns hi han afegit reclamacions.»',
      'En Pau penja a l’escala del bloc les comandes que l’assistent del Vapor no ha sabut resoldre. Tres veïns hi afegeixen reclamacions.')
  }
  if (month === 11 && ties.hearing) {
    ties.boardTrust = !!s.rehired
    if (s.rehired) return tell(
      'Pau · «En Bernat m’ho ha confirmat: recuperen deu llocs de suport a les oficines. Aquesta vegada el comitè podrà revisar la llista.»',
      'En Bernat autoritza deu llocs de suport a les oficines i ho comunica a en Pau. Aquesta vegada el comitè podrà revisar la llista.')
    return ties.jointCase ? tell(
      'Pau · «En Bernat tenia les proves dels errors de l’assistent. Tot i això, el consell paga dividends i no recupera cap lloc a les oficines. La Núria li ha dit que, a partir d’ara, tot per escrit.»',
      'Tot i les proves dels errors de l’assistent, el consell paga dividends i no recupera cap lloc a les oficines. La Núria exigeix a en Bernat que, a partir d’ara, tot sigui per escrit.') : tell(
      'Pau · «El consell del Vapor paga dividends i no recupera cap lloc a les oficines. En Bernat no anirà ni a la roda de premsa.»',
      'El consell del Vapor paga dividends i no recupera cap lloc a les oficines. En Bernat avisa la Núria que no anirà a la roda de premsa.')
  }
  if (month === 12 && ties.hearing) {
    const { by, yes } = ties.hearing
    const person = namedPerson[by]
    if (!yes && by !== 'Laia') return tell(
      'Marta · «Vam demanar una reunió a ' + person + ' i no s’hi va comprometre. En Pau i jo continuarem reclamant per escrit. He guardat els justificants.»',
      'La Marta i en Pau no van aconseguir que ' + person + ' es comprometés a una reunió. Continuaran reclamant per escrit.')
    if (!yes) return tell(
      'Pau · «Al final vam fer la reunió al replà. Encara hi ha una cadira lliure, si algun dia vols venir.»',
      'En Pau fa la reunió al replà del bloc. Guarda una cadira lliure per a la Laia.')
    if (s.rehired) return tell(
      'Pau · «Deu persones tornaran a entrar a les oficines del Vapor. ' + (by === 'Laia' ? 'Tu em vas dir que sí quan tot just ho demanàvem.' : 'Quan ho vam demanar a ' + person + ', em va dir que sí.') + ' Encara en guardo la resposta.»',
      'Deu persones tornaran a entrar a les oficines del Vapor. En Pau encara guarda la resposta de ' + person + ', que li va donar suport.')
    if (by === 'Bernat') return tell(
      'Pau · «En Bernat em va dir que ens escoltaria. No sabia que els diners dels deu llocs ja eren per als dividends.»',
      'En Pau retreu a en Bernat que els escoltés quan els diners dels deu llocs ja eren per als dividends.')
    return tell(
      'Pau · «No hem recuperat els llocs de les oficines, però aquest cop no he hagut de parlar sol. ' + (by === 'Laia' ? 'Gràcies.»' : 'La Núria ens hi va ajudar.»'),
      'No es recuperen els llocs de les oficines. En Pau agraeix a ' + person + ' que aquest cop no hagi hagut de parlar sol.')
  }
  return ''
}

function lastWords(s) {
  const r = s.relationships
  if (!r.hearing) return []
  const laia = [r.hearing, r.minutes].find(reply => reply.by === 'Laia')
  return [
    laia ? laia.yes ? 'En Pau encara em reserva una cadira a les reunions.' : 'En Pau i jo encara ens saludem al replà. Ja no em demana que l’acompanyi.' :
      r.martaTrustsLaia ? 'La Marta encara em confia les actes del torn.' :
        s.job === 'factory' ? 'Al canvi de torn encara miro qui falta abans de posar la línia en marxa.' :
          'Les notícies de la fàbrica m’arriben a través dels antics companys.',
    r.alliance ? 'Amb la Marta han convertit les trobades del comitè en un consultori per als veïns.' : 'Amb la Marta encara discrepen sobre si cal publicar els comptes.',
    r.martaTrustsLaia ? 'Quan té un dubte, la primera trucada és per a la Laia.' : 'En Pau encara li guarda el dossier.',
    r.boardTrust ? 'Ha acceptat que el comitè revisi les contractacions.' : 'Ara els veïns envien les reclamacions directament al consell.',
    r.jointCase ? r.boardTrust ? (s.margin < 20 || economy(s).tension >= 60 ? 'El número directe que va aconseguir per al comitè ja no connecta els dos despatxos.' : 'Conserva el telèfon directe d’en Bernat.') : 'No ha tornat a parlar amb en Bernat sense testimonis.' :
      'La pròxima reunió amb els treballadors la farà al barri, sense la direcció.'
  ]
}
