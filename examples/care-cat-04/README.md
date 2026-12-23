# CARE-CAT-04 · How much location information should a catalogue disclose?

**Hold the precise version. Defer publication of both authorised alternatives.** The existing publisher procedure fits the location-free record. The regional reference is authorised, but the publisher must extend and test its procedure before using it. Community X has not expressed a preference between the two alternatives.

This is a fictional assessment. [D9](evidence.md#d9) supplements the [CARE-CAT-03 evidence](../care-cat-03/evidence.md). It permits one regional IRI as the subject area of a collection. A place a collection is about and the place where a recording was made are different claims. No real site, community, recording or catalogue service was inspected. No publication took place.

## Three proposed operations

| Finding | P · Precise point | G · Regional IRI | W · Spatial coverage withheld |
| --- | --- | --- | --- |
| Community decision | Outside D4 and D9 | Covered by D9 | Covered by D4 and retained by D9 |
| Publisher workflow | Outside D6 | Outside D6 | D6 covers D5 |
| Authority to Control | Hold | Changes required | Ready for authorised review |
| Collective Benefit | Hold | Insufficient evidence | Insufficient evidence |
| Responsibility | Hold | Changes required | Insufficient evidence |
| Ethics | Hold | Insufficient evidence | Insufficient evidence |
| Calculator on public fields | 1/40 | 1/40 | 1/40 |

The [four Skills](../../resources/care-skill/README.md) were applied to each proposed operation, starting with authority. “Hold” means refusal or unresolved permission. For P the issue is lack of permission for this disclosure. No explicit refusal was supplied. This takes precedence in each Skill. The other checks below document outstanding issues even on hold. A finding of readiness is limited to one principle and confers no permission.

## Calculator results

I ran the [IDN calculator](https://github.com/idn-au/scores-calculator/blob/6de1fcb4afdd78ceb3cbf2ec72f59d883d126f94/js/src/score.ts) twice per spatial variant, once on each of two isolated bases. The total sums the four components. [Full results](scores.csv) include all 12 subprinciples and distinguish a matching spatial query from eligibility for points.

| Input | Spatial match | C / 10 | A / 9 | R / 13 | E / 8 | R3 / 6 | E3 / 2 | Sum / 40 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Record P | Yes | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Record G | Yes | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Record W | No | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Control P | Yes | 10 | 9 | 13 | 8 | 6 | 2 | 40 |
| Control G | Yes | 10 | 9 | 13 | 8 | 6 | 2 | 40 |
| Control W | No | 10 | 9 | 12 | 6 | 5 | 0 | 37 |

**Community X record.** D5 is illustrative JSON. The [RDF projection](inputs.trig) maps title, description and language to Schema.org and preserves the community and contact strings in local fields. The restriction stays in the description. No keyword classification, separate usage statement, structured attribution, identity, licence or distribution was inferred. The only awarded point is [C1's subject test](https://github.com/idn-au/scores-calculator/blob/6de1fcb4afdd78ceb3cbf2ec72f59d883d126f94/definitions/care.yaml#L18-L37). R1 earns zero, blocking R3. E1 and R3 both fall short of the E3 prerequisites. Other RDF mappings could change these numbers.

**Separate control.** The earlier fully scoring synthetic dataset isolates the effect of one spatial field. Its invented contributors, classifications, rights and other statements have no evidentiary value for Community X. The [R3 query](https://github.com/idn-au/scores-calculator/blob/6de1fcb4afdd78ceb3cbf2ec72f59d883d126f94/definitions/care.yaml#L348-L403) accepts any spatial value. Withholding costs one R3 point. [E3 requires full R3 and E1](https://github.com/idn-au/scores-calculator/blob/6de1fcb4afdd78ceb3cbf2ec72f59d883d126f94/definitions/care.yaml#L448-L475), so two more points disappear even though the dates and contact still match. The calculator never sees D9. No score justifies adding a place, a placeholder or personal information.

## Evidence and actions

These findings use the same D1–D9 snapshot for all three cases. D4 and D9 express the fictional body's position. D2 is the curator's request. D5–D8 are publisher representations. The risks and recommended actions are the assessor's judgements.

### Authority to Control

- **A1 · Rights.** D4 stipulates Community X's mandate. The curator and publisher cannot extend it. P must stop. Refer any new request to the body. G covers precisely the nominated IRI. W remains available. No independent agreement, competing claim, expiry or additional individual permission is evidenced. The publisher should retain the applicable decision with each revision and refer new claims.
- **A2 · Practical control.** In all cases D5 names an institutional role. D8 reports a channel test. The publisher should demonstrate how a community member gets from both public formats to that channel and confirm usable access, correction and return arrangements with intended users. This remains open without altering the scope of D4.
- **A3 · Governance.** D6 limits submission and second-person verification to D5. P exceeds both the grant and the process. For G the publisher must revise the approved-field comparison to include D9, check the exact IRI in the page and export, exclude maps and finer location data, and record the reviewer and revision. This concrete mismatch drives the change finding. W matches the tested content. D6 excludes external AI and D7 supplies no new licence. Changed tooling or retention needs fresh review.

### Collective Benefit

- **C1 · Purpose.** D2 seeks discovery. P adds a location with no evidenced community benefit. G could support regional discovery. W supports collection discovery without spatial indexing. D9 permits a choice. Ask Community X through its nominated process who should benefit, whether regional discovery helps, and how delivery should be judged.
- **C2 · Participation.** For all three, the publisher should demonstrate accessible search, interpretation and challenge routes with intended recipients. For G test whether users understand the distinction between the collection's subject region and a recording site. For W check whether name and language searches suffice. Avoid any P demonstration using real locations.
- **C3 · Equity.** D8 funds publisher maintenance. Community review workload, control over resulting uses and distribution of value remain unknown. G could add region-related enquiries, W could shift discovery effort to users and P creates exposure without established benefit. Before choosing, the publisher and Community X should agree on resources, owners, delivery dates and a benefit check.

### Responsibility

- **R1 · Relationships.** D8 assigns acknowledgement and escalation to the publisher. For all cases confirm the community-selected contact route, who handles contested descriptions and who reports the outcome. Escalate P without circulating coordinates.
- **R2 · Capacity.** D8 gives no confirmation of community participation or staff capability to assess spatial inferences. Ask the publisher for evidence of trained staff and funded review capacity, including support for any agreed community work. Unconfirmed participation alone does not demonstrate a failure.
- **R3 · Representation.** P reintroduces location information removed in D1. G respects D9's chosen representation, but D6 cannot yet deliver it. The publisher must update and test that procedure, including checking that exports and previews add no coordinates or automatic map. W preserves D4's approved terms. For both, confirm with authorised knowledge holders how descriptions, regional identifiers and later corrections will be reviewed and recorded.

### Ethics

- **E1 · Harm.** P exposes the recording site. G reduces precision but linking the region with language, names or other datasets could narrow the location or imply an unapproved boundary. W minimises explicit spatial disclosure but retains potential clues. Ask Community X for its assessment of residual harms. The publisher should check the proposed public fields together, without attempting to locate a site.
- **E2 · Remedies.** D8 promises acknowledgement in five working days. For every case, the parties should confirm who can challenge a representation, decide on removal or reclassification, carry it out and communicate a remedy, including timeframes. For G include misleading map interpretations and changes to the region's meaning.
- **E3 · Future use.** D7 recognises persistent copies. Coordinates in P would be especially hard to recall. G can propagate through indexes and linked data. W still permits copying of the visible text in practice. The publisher should show how restrictions and reuse enquiries travel across representations and explain limits on withdrawal and downstream AI use. D6 only describes the publisher's own processing.

## Decision and follow-up

Keep P on hold. For G require a revised D6 and an authorised account of the regional search and linkage risks. For W retain the existing scope. For both seek the missing benefit, access, resourcing and remedy evidence before deciding. A restricted reference or authorised summary may suffice. Community X can choose withholding even if regional discovery is technically possible.

If a release is later authorised, the publisher proposes a 30-day review under D8. Agree timing, participation and a culturally appropriate feedback route with Community X first. A complaint, changed permission, altered region or changed tools, outputs or reuse triggers earlier review. Route recommendations to the mandated body for substantive decisions. The publisher should implement and log authorised changes, report outcomes and distinguish proposed remedies from verified corrections. No review, correction or community contact has occurred in this exercise.

## Reproduction and provenance

Use a separate [scores-calculator source tree at 6de1fcb](https://github.com/idn-au/scores-calculator/tree/6de1fcb4afdd78ceb3cbf2ec72f59d883d126f94) with its JavaScript dependencies installed. From this directory run the following with Node 25.6.0, Oxigraph 0.5.9 and YAML 2.9.0.

```sh
node score.cjs /path/to/scores-calculator
```

Compare stdout with [scores.csv](scores.csv). The [runner](score.cjs) checks both source file hashes, loads one base and one spatial variant per isolated run, and simulates successful URL resolution. No live Metadata Tool, endpoint or external AI publication workflow was tested.

[Structured provenance](provenance.ttl) distinguishes the three proposed operations, three four-Skill reviews and six calculations. The prior example and control results were visible to the assessor. This is a contextual comparison, with no independent verification of the fictional claims.

The assessment and first calculations took place on 22 December 2026 in Melbourne. On 23 December the six calculator rows were reproduced byte for byte and the provenance record was completed and checked. The dates on the activities refer to the original runs.
