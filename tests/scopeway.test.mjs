import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { copyFileSync, mkdirSync, mkdtempSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('../', import.meta.url))
const cli = join(root, 'node_modules/agent-scopeway/bin/scopeway.mjs')

function scopeway(...args) {
  return JSON.parse(execFileSync(process.execPath, [cli, ...args], {
    cwd: root, encoding: 'utf8', timeout: 15000,
  }))
}

test('blueprints match the Python package and studio, excluding built assets', () => {
  const python = 'src/deskbison/agent/actions.py'
  const studio = 'web/src/pages/Operator.tsx'
  const files = [python, studio, 'web/src/index.css', 'src/deskbison/web_dist/index.html']
  const { matches } = scopeway('blueprint', 'match', '--file', files.join(','))
  const byId = Object.fromEntries(matches.map(match => [match.id, match.matchedFiles]))
  assert.deepEqual(byId['python-service'], [python])
  assert.deepEqual(byId['web-ui'], [studio, 'web/src/index.css'])
  for (const { id, companions } of matches) {
    assert.ok(scopeway('blueprint', 'show', id).exampleCode)
    for (const file of companions ?? []) assert.ok(statSync(join(root, file)).isFile())
  }
})

test('the studio contract flags blocking dialogs and accepts inline feedback', t => {
  const dir = mkdtempSync(join(tmpdir(), 'deskbison-scopeway-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  mkdirSync(join(dir, '.scopeway'))
  for (const file of ['config.json', 'ux.json']) {
    copyFileSync(join(root, '.scopeway', file), join(dir, '.scopeway', file))
  }
  const check = () => scopeway('ux', 'check', '--root', dir, '--file', 'Status.tsx')
  writeFileSync(join(dir, 'Status.tsx'), '<p role="status">Run saved</p>')
  const result = check()
  assert.equal(result.contract, '.scopeway/ux.json')
  assert.deepEqual(result.checkedFiles, ['Status.tsx'])
  writeFileSync(join(dir, 'Status.tsx'), 'window.alert("Run saved")')
  assert.throws(check, error => error.status === 1 &&
    JSON.parse(error.stdout).violations.some(item => item.rule === 'browser-alert'))
})
