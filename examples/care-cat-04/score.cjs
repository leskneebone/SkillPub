// Run with Node 25 and a prepared idn-au/scores-calculator source tree.
// Only the pinned score engine, YAML rules and synthetic local graphs are used.
const { createHash } = require('node:crypto')
const { readFileSync } = require('node:fs')
const { createRequire } = require('node:module')
const { join, resolve } = require('node:path')
const assert = require('node:assert/strict')

if (!process.argv[2]) throw Error('Usage: node score.cjs /path/to/scores-calculator')
const root = resolve(process.argv[2])
const deps = createRequire(join(root, 'js/package.json'))
const { Store, namedNode } = deps('oxigraph')
const { parse } = deps('yaml')

function pinned(path, expected) {
  const file = readFileSync(join(root, path))
  const id = createHash('sha1').update('blob ' + file.length + '\0').update(file).digest('hex')
  assert.equal(id, expected, 'Use scores-calculator 6de1fcb with original LF files for ' + path)
  return file.toString('utf8')
}

const rules = parse(pinned('definitions/care.yaml', 'ce6eb6700e244c47015b1059e7e1edef9fa7ff88'))
pinned('js/src/score.ts', 'c06c40b15cb971215a88c72b20c3c074bae480b8')
globalThis.__APP_VERSION__ = rules.version
globalThis.fetch = async () => { throw Error('Network checks disabled') }
const { ScoreCalculator } = require(join(root, 'js/src/score.ts'))
const input = new Store()
input.load(readFileSync(join(__dirname, 'inputs.trig'), 'utf8'), { format: 'application/trig' })
const ns = 'https://example.org/test/'
const item = ns + 'item'

async function compute(base, variant) {
  const graph = new Store()
  for (const name of [base, variant]) {
    const quads = input.match(null, null, null, namedNode(ns + name))
    assert.equal(quads.length === 0, name === 'withheld', 'Unexpected graph size for ' + name)
    for (const quad of quads) graph.add(quad)
  }
  const engine = new ScoreCalculator({ care: rules })
  // Hold resolution constant. No URL was contacted.
  engine.urlMap[item] = true
  engine.urlMap[ns + 'policy-page'] = true
  const options = { use_default_graph_as_union: true }
  const result = await engine.score(item, 'care', 'json',
    q => graph.query(q, options),
    q => JSON.parse(graph.query(q, { ...options, results_format: 'application/sparql-results+json' })))
  const top = ['c', 'a', 'r', 'e'].map(k => result.scores[k])
  const parts = Object.assign({}, ...top.map(s => s.scores))
  const values = top.map(s => s.value)
  const spatial = parts.r3.requirements.find(r => r.description === 'Spatial geometry has been identified')
  const flags = [spatial.enabled, parts.r3.prerequisites.enabled, parts.e3.prerequisites.enabled]
  assert.equal(spatial.enabled, variant !== 'withheld')
  return [base, variant, ...values, values.reduce((a,b) => a+b, 0),
    ...'care'.split('').flatMap(k => [1,2,3].map(i => parts[k+i].value)), ...flags]
}

async function main() {
  const rows = ['base,variant,C,A,R,E,total,C1,C2,C3,A1,A2,A3,R1,R2,R3,E1,E2,E3,spatial_match,R3_prerequisites,E3_prerequisites']
  for (const base of ['record', 'control']) {
    for (const variant of ['precise', 'regional', 'withheld']) {
      rows.push((await compute(base, variant)).join(','))
    }
  }
  console.log(rows.join('\n'))
}
main().catch(error => { console.error(error); process.exitCode = 1 })
