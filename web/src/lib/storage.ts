// Keep only one copy of each tab-scoped setting. Clearing a setting must
// never allow a previous token or a disconnected job ID to return.
export function readSession(key: string): string | null {
  const current = 'deskbison_' + key
  const previous = 'latticekin_' + key
  const legacy = sessionStorage.getItem(previous)
  const value = sessionStorage.getItem(current) ?? legacy
  if (legacy !== null && value !== null) {
    sessionStorage.setItem(current, value)
    sessionStorage.removeItem(previous)
  }
  return value
}

export function writeSession(key: string, value: string | null): void {
  if (value) sessionStorage.setItem('deskbison_' + key, value)
  else sessionStorage.removeItem('deskbison_' + key)
  sessionStorage.removeItem('latticekin_' + key)
}
