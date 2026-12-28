// The save holds only the player's moves. Loading replays them through the game,
// so stored data never becomes state, text or markup.
const saveKey = 'vapor.save'
const savePattern = /^1\|([LDG0-9]{1,512})\|([-0-9.,]{1,120})$/

// Detects a release whose rules lead the same moves to a different outcome.
function fingerprint(s) {
  return [s.turn, s.balance, s.stress, s.margin, s.funds, s.office, s.factory, s.waiting, s.pipes, s.wood].join()
}

function readSave() {
  try {
    const raw = localStorage.getItem(saveKey)
    if (raw === null) return null
    const match = savePattern.exec(raw)
    return match ? { moves: match[1], check: match[2] } : { invalid: true }
  } catch {
    return null
  }
}

function writeSave(moves, s) {
  try {
    if (moves) localStorage.setItem(saveKey, '1|' + moves + '|' + fingerprint(s))
    else localStorage.removeItem(saveKey)
    return true
  } catch {
    // Blocked or full storage must not interrupt the game.
    return false
  }
}
