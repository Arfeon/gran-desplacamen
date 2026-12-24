const speakers = { Laia: 'Laia', Direcció: 'Bernat', Govern: 'Núria' }

// Each reply belongs to the person who gave it, even after switching viewpoint.
function conversation(s, role) {
  const month = s.turn - 1
  const me = speakers[role]
  const ties = s.relationships
  const first = ties.minutes
  const second = ties.ledger
  if (month === 2) {
    const opening = {
      Laia: s.petition ? 'Gràcies per baixar amb mi a recollir signatures. Ara em falta una altra cosa.' :
        'Ahir vaig picar a casa teva. Sentia el vídeo del curs des del replà. Vaig baixar sol.',
      Bernat: s.lives.firstCuts === 40 ? 'Quaranta targetes desactivades en un matí. També la meva. I avui em demanes que et torni el portàtil.' :
        'Vas trobar lloc per a vint companys. Encara no sé per què jo era a l’altra llista.',
      Núria: s.repairs ? 'Has aconseguit diners per als baixants. Ara et demano que m’escoltis sense càmeres.' :
        'He tornat al bloc amb totes les signatures i sense diners per a les obres.'
    }
    return {
      key: 'minutes', from: 'Pau', to: me, title: 'Un àudio al replà',
      question: opening[me] + ' Tinc les actes de quan vam ensenyar l’ofici a l’assistent. Hi diu que ens trauria feina repetitiva, no la nòmina. Vindràs amb mi a llegir-les al comitè?',
      answers: [
        ['Sí. Hi anirem plegats.', 'Portaré dues còpies. Em pensava que hauria de tornar a entrar sol.'],
        ['No vull que hi surti el meu nom.', 'D’acord. No t’hi posaré. Trucaré a la Marta, que encara té les claus de la sala.']
      ]
    }
  }
  if (month === 5) {
    const memory = first.by === me
      ? first.yes ? 'En Pau diu que vas seure al seu costat quan va llegir les actes.' : 'En Pau em va demanar que l’acompanyés perquè tu no volies signar.'
      : first.yes ? 'He llegit l’acta que van portar en Pau i ' + first.by + '.' : 'Vaig acompanyar en Pau al comitè.'
    const request = {
      Laia: 'Em deixes comparar els teus ingressos amb els d’en Pau? Sense noms, però incloent-hi les setmanes dolentes.',
      Bernat: 'Em deixaràs contrastar les factures dels tallers amb les comandes del Vapor, encara que el consell s’enfadi?',
      Núria: 'Llegiràs al ple el que cobren de debò els graduats, encara que et faci quedar malament?'
    }
    return {
      key: 'ledger', from: 'Marta', to: me, title: 'El revers del diploma',
      question: memory + ' ' + (s.lives.pauSecure ? 'A en Pau li ha anat bé. L’escola vol fer servir la seva foto per anunciar el curs.' :
        'A la foto de l’escola en Pau somriu. A la llibreta no hi té prou comandes.') + ' ' + request[me],
      answers: [
        ['Sí. Comptem també els dies sense feina.', 'Passa per la nau a les sis. En Pau portarà la llibreta.'],
        ['Prefereixo no fer-ho públic.', 'No faré servir les teves dades. Demanaré al torn de tarda que reculli altres testimonis.']
      ]
    }
  }
  if (month === 9) {
    const trust = second.by === me
      ? second.yes ? 'La Marta em va ensenyar els comptes que li vas ajudar a reunir.' : 'Quan la Marta et va demanar les xifres li vas dir que no.'
      : second.yes ? 'Tinc la llibreta que la Marta va portar al ple.' : 'Només tinc els testimonis del torn de tarda.'
    const situation = s.lateCuts ? 'La Marta s’ha quedat fora. Ara és ella qui necessita que algú li obri la porta.' :
      'La Marta ha conservat la feina i vol que els que van marxar tinguin una segona oportunitat.'
    const ask = {
      Laia: 'Si aconseguim una reunió amb el Vapor, defensaràs una convocatòria oberta encara que hi competeixis amb mi?',
      Bernat: 'Acceptaràs seure amb nosaltres i revisar les incidències abans de repartir els diners?',
      Núria: 'Convocaràs el Vapor i el comitè a la mateixa taula abans del repartiment de dividends?'
    }
    return {
      key: 'hearing', from: 'Pau', to: me, title: 'La porta de servei',
      question: trust + ' ' + situation + ' ' + ask[me],
      answers: [
        ['Sí. Vull que us escoltin.', 'Demà al matí hi haurà una cadira per a tu. Aquest cop en som més.'],
        ['No hi puc prendre partit.', 'Entesos. Publicarem les incidències al tauler del bloc. Ja no esperarem que ens truquin.']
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
    return yes ? 'Pau → Marta · «He entrat amb ' + by + '. El comitè ha acceptat que consti en acta el que ens van prometre.»' :
      'Marta → Pau · «Ja he reservat la sala. Si ningú més vol acompanyar-te, ho faré jo.» Des d’avui preparen junts les reunions del comitè.'
  }
  if (month === 4 && ties.minutes) {
    const { by, yes } = ties.minutes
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
      r.martaTrustsLaia ? 'La Marta encara em confia les actes del torn.' : 'Les notícies de la fàbrica m’arriben a través d’en Pau.',
    r.alliance ? 'Amb la Marta han convertit les trobades del comitè en un consultori per als veïns.' : 'Amb la Marta encara discrepen sobre si cal publicar els comptes.',
    r.martaTrustsLaia ? 'Quan té un dubte, la primera trucada és per a la Laia.' : 'En Pau encara li guarda el dossier.',
    r.boardTrust ? 'Ha acceptat que el comitè revisi les contractacions.' : 'Ara els veïns envien les reclamacions directament al consell.',
    r.jointCase ? r.boardTrust ? 'Conserva el telèfon directe d’en Bernat.' : 'No ha tornat a parlar amb en Bernat sense testimonis.' :
      'La pròxima reunió amb els treballadors la farà al barri, sense la direcció.'
  ]
}
