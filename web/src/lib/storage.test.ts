import { beforeEach, describe, expect, it } from 'vitest'
import { getAuthToken, setAuthToken } from './api'
import { readSession, writeSession } from './storage'

beforeEach(() => { sessionStorage.clear(); localStorage.clear() })

describe('DeskBison tab settings', () => {
  it('moves the previous access token into this tab only and clears both names', () => {
    sessionStorage.setItem('latticekin_api_token', 'old-test-token')
    expect(getAuthToken()).toBe('old-test-token')
    expect(sessionStorage.getItem('latticekin_api_token')).toBeNull()
    expect(sessionStorage.getItem('deskbison_api_token')).toBe('old-test-token')
    expect(localStorage.length).toBe(0)
    sessionStorage.setItem('latticekin_api_token', 'stale-test-token')
    setAuthToken('  ')
    expect(getAuthToken()).toBe('')
    expect(sessionStorage.length).toBe(0)
  })

  it('keeps the current value when both names exist', () => {
    setAuthToken('  new-test-token  ')
    sessionStorage.setItem('latticekin_api_token', 'stale-test-token')
    expect(getAuthToken()).toBe('new-test-token')
    expect(sessionStorage.getItem('latticekin_api_token')).toBeNull()
  })

  it('retains a selected run until the operator disconnects it', () => {
    sessionStorage.setItem('latticekin_agent_run', 'example-run')
    expect(readSession('agent_run')).toBe('example-run')
    expect(sessionStorage.getItem('deskbison_agent_run')).toBe('example-run')
    writeSession('agent_run', null)
    expect(readSession('agent_run')).toBeNull()
  })
})
