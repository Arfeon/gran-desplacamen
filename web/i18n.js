// The game keeps Catalan internally: language only changes what is shown,
// so a saved game replays identically in every language.
const languageNames = { ca: 'Català', es: 'Castellano', en: 'English' }
const languageKey = 'vapor.language'

// Address and storage are outside input: anything but a known code is ignored.
function readLanguage() {
  const known = code => Object.hasOwn(languageNames, code ?? '') && code
  const asked = known(new URLSearchParams(location.search).get('lang'))
  try {
    if (asked) localStorage.setItem(languageKey, asked)
    return asked || known(localStorage.getItem(languageKey)) || 'ca'
  } catch {
    return asked || 'ca'
  }
}

const language = readLanguage()

function tr(text, use) {
  if (language === 'ca') return text
  const key = use ? text + '|' + use : text
  const versions = Object.hasOwn(translations, key) ? translations[key] : null
  return versions ? versions[language === 'es' ? 0 : 1] : text
}

function translatePage() {
  document.documentElement.lang = language
  const whole = text => tr(text.replace(/\s+/g, ' ').trim())
  document.title = whole(document.title)
  const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT)
  while (texts.nextNode()) {
    const node = texts.currentNode
    const [, before, text, after] = /^(\s*)([^]*?)(\s*)$/.exec(node.data)
    if (text) node.data = before + whole(text) + after
  }
  for (const name of ['aria-label', 'alt', 'title', 'content']) {
    for (const node of document.querySelectorAll('body [' + name + '], meta[name="description"][' + name + ']')) {
      node.setAttribute(name, whole(node.getAttribute(name)))
    }
  }
}

if (language !== 'ca') translatePage()

const languageSelect = document.getElementById('language')
languageSelect.value = language
languageSelect.onchange = () => location.assign('?lang=' + languageSelect.value)
