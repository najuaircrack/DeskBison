import { spawnSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { join } from 'node:path'

const env = process.env.VIRTUAL_ENV || '.venv'
const local = join(env, process.platform === 'win32' ? 'Scripts/python.exe' : 'bin/python')
const python = existsSync(local) ? local : 'python'
const result = spawnSync(python, ['scripts/check.py'], { stdio: 'inherit' })
if (result.error) {
  console.error(result.error.message)
  console.error('Activate the Python environment described in CONTRIBUTING.md.')
}
process.exitCode = result.status ?? 1
