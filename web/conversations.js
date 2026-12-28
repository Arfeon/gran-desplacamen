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
    const situation = s.lateCuts ? 'La Marta s’ha quedat fora. Ara és ella qui necessita que algú li obri la porta.' :
      'La Marta ha conservat la feina i vol que els que van marxar tinguin una segona oportunitat.'
    const ask = {
      Laia: 'Si aconseguim una reunió amb el Vapor, defensaràs una convocatòria oberta encara que acabem competint per la mateixa plaça?',
      Bernat: 'Acceptaràs seure amb nosaltres i revisar les incidències abans de repartir els diners?',
      Núria: 'Convocaràs el Vapor i el comitè a la mateixa taula abans del repartiment de dividends?'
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

function initiative(month, s) {
  const ties = s.relationships
  if (month === 3 && ties.minutes) {
    const { by, yes } = ties.minutes
    ties.delegate = yes ? by : 'Marta'
    if (yes && by === 'Bernat') return 'Pau → Marta · «El director ha vingut. Li he fet llegir la promesa en veu alta. He demanat que consti en acta.»'
    if (yes && by === 'Núria') return 'Marta → Pau · «La consellera ha pres nota. Guarda la còpia segellada. Si canvien de despatx, que no ens facin començar de zero.»'
    return yes ? 'Pau → Marta · «He entrat amb ' + by + '. El comitè ha acceptat que consti en acta el que ens van prometre.»' :
      'Marta → Pau · «Ja he reservat la sala. Si ningú més vol acompanyar-te, ho faré jo.» Des d’avui preparen junts les reunions del comitè.'
  }
  if (month === 4 && ties.minutes) {
    const { by, yes } = ties.minutes
    if (by !== 'Laia') return 'Pau → Marta · «M’han agafat a ' + s.lives.pauCourse + '. ' +
      (yes ? 'He deixat una còpia de l’acta a secretaria. Que sàpiguen d’on venim.»' : 'Fes córrer el telèfon de secretaria entre els del torn.»')
    return yes ? 'Pau → ' + by + ' · «T’ho dic abans que surti la llista: m’han agafat a ' + s.lives.pauCourse + '. Gràcies per haver vingut al comitè.»' :
      'Pau → Marta · «He entrat a ' + s.lives.pauCourse + '. No li ho he dit a ' + by + '. Des de la reunió no sé de què podem parlar.»'
  }
  if (month === 6 && ties.ledger) {
    return ties.ledger.yes
      ? 'Marta → ' + ties.ledger.by + ' · «Gràcies per publicar les xifres. Dues diputades ens han donat suport.' +
        (s.sharing ? ' Demà repartim els primers encàrrecs.»' : ' No n’hi ha hagut prou per canviar el repartiment.»')
      : 'Marta → Pau · «No he pogut portar els comptes. Els del torn de tarda han començat una llista pròpia.»'
  }
  if (month === 7 && ties.ledger) {
    ties.alliance = s.lives.organised || ties.ledger.yes
    if (ties.alliance) return s.lives.organised
      ? 'Pau → Marta · «He trucat a la gent del curs. Si ens deixes explicar el que va passar, vindrem amb tu.»'
      : 'Pau → Marta · «No arribaré a temps, però t’he deixat la llibreta a la bústia. Pots llegir-la en nom meu.»'
    return 'Marta → Núria · «En Pau i jo no ens posem d’acord sobre les xifres. Et puc portar els testimonis del meu torn?»'
  }
  if (month === 8 && ties.ledger) {
    ties.martaTrustsLaia = !!s.strike || (ties.ledger.by === 'Laia' && ties.ledger.yes)
    return ties.martaTrustsLaia ? 'Marta → Laia · «T’he deixat una còpia del dossier. Si em fan fora, vull que la tinguis tu.»' :
      'Marta → Pau · «Guarda’m el dossier, si us plau. A la Laia encara no sé com demanar-li-ho.»'
  }
  if (month === 10 && ties.hearing) {
    ties.jointCase = ties.hearing.yes && (ties.ledger.yes || ties.alliance)
    if (ties.jointCase) return 'Núria → Bernat · «La Marta i en Pau han contrastat les queixes amb les comandes. He convocat el comitè. Porta una proposta per recuperar els deu llocs de suport.»'
    return ties.hearing.yes ? 'Bernat → Núria · «Els he escoltat per separat. Sense un informe conjunt, el consell no es compromet a res.»' :
      'Pau → Marta · «He penjat les incidències a l’escala. Avui tres veïns hi han afegit reclamacions.»'
  }
  if (month === 11 && ties.hearing) {
    ties.boardTrust = !!s.rehired
    if (s.rehired) return 'Bernat → Pau · «He autoritzat deu contractes. Aquesta vegada el comitè podrà revisar la llista.»'
    return ties.jointCase ? 'Núria → Bernat · «Has escoltat els testimonis i has triat els dividends. A partir d’ara, tot per escrit.»' :
      'Bernat → Núria · «El consell ha triat els dividends. No vindré a la roda de premsa.»'
  }
  if (month === 12 && ties.hearing) {
    const { by, yes } = ties.hearing
    if (!yes && by !== 'Laia') return 'Marta → Pau · «Sense reunió, ens tocarà insistir per registre. He guardat els justificants.»'
    if (!yes) return 'Pau → ' + by + ' · «Al final vam fer la reunió al replà. Encara hi ha una cadira lliure, si algun dia vols venir.»'
    if (by === 'Bernat' && !s.rehired) return 'Pau → Bernat · «Em vas dir que ens escoltaries. No sabia que els dividends ja tenien la cadira reservada.»'
    return 'Pau → ' + by + ' · ' + (s.rehired ? '«Deu persones tornaran a entrar per aquella porta. Encara tinc la teva resposta guardada.»' :
      '«No hem recuperat els llocs, però aquest cop no he hagut de parlar sol. Gràcies.»')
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
