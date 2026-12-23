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
input.load(readFileSync(join(__dirname, '../care-cat-04/inputs.trig'), 'utf8'), { format: 'application/trig' })
const ns = 'https://example.org/test/'
const item = ns + 'item'

// Use the isolated regional control to vary exactly one assertion.
// No status is retrieved, inferred or attached to a real contributor.
const graph = new Store()
for (const name of ['control', 'regional']) {
  const quads = input.match(null, null, null, namedNode(ns + name))
  assert.ok(quads.length)
  for (const quad of quads) graph.add(quad)
}
const status = graph.match(namedNode(ns + 'p3'), namedNode('https://schema.org/additionalType'),
  namedNode('https://data.idnau.org/pid/vocab/persons-indigenous-status/indigenous'), null)
assert.equal(status.length, 1)

const keys = ['c1','c2','c3','a1','a2','a3','r1','r2','r3','e1','e2','e3']
async function compute(label) {
  assert.equal(graph.match(namedNode(item), namedNode('https://schema.org/author'), null, null).length, 3)
  const engine = new ScoreCalculator({ care: rules })
  engine.urlMap[item] = true
  engine.urlMap[ns + 'policy-page'] = true
  const options = { use_default_graph_as_union: true }
  const result = await engine.score(item, 'care', 'json',
    q => graph.query(q, options),
    q => JSON.parse(graph.query(q, { ...options, results_format: 'application/sparql-results+json' })))
  const top = Object.values(result.scores)
  const parts = Object.assign({}, ...top.map(s => s.scores))
  return [label, top.reduce((sum, s) => sum + s.value, 0), ...keys.map(k => parts[k].value)]
}

async function main() {
  const full = await compute('third-assertion-present')
  graph.delete(status[0])
  const omitted = await compute('third-assertion-absent')
  assert.equal(full[1], 40)
  assert.equal(omitted[1], 26)
  const loss = full.slice(2).map((value, i) => value - omitted[i + 2])
  assert.deepEqual(loss, [0,0,0,0,0,1,1,2,6,0,2,2])
  console.log([['control','total', ...keys], full, omitted].map(row => row.join(',')).join('\n'))
}
main().catch(error => { console.error(error); process.exitCode = 1 })
