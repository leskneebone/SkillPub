# SkillPub validator checks

`../validator.ttl` is a draft SHACL Core and SHACL-SPARQL validator for the RDF-checkable parts of the local SkillPub specification. It uses the temporary SkillPub namespace already present in `ontology.ttl`. No profile IRI registration, profile inheritance or organisational adoption is asserted. Publication-metadata testing against ValPub does not make SkillPub a profile of ValPub.

## Validate Skill metadata

From the repository root:

```sh
kurra shacl validate tests/fixtures/skill-valid.ttl --shacl validator.ttl
```

Provide the Skill metadata and its linked agent, encoding and step descriptions in the data graph. By default the validator checks every `skillpub:Skill` in that graph. The `SkillInput` guard rejects a graph with no explicitly typed Skill, including an empty graph. Explicit `rdf:type skillpub:Skill` is required; merely using Schema.org HowTo or PROV Plan is insufficient. There is no external ontology import or preprocessing requirement. A SHACL-SPARQL-capable engine is required.

All shapes are open: additional properties, additional types and unrelated descriptions are permitted. Guidance descriptors are checked only when a typed profile links a descriptor that identifies a supplied Skill with `schema:about` or points to one of its instruction encodings. A missing artefact cannot identify a Skill implicitly, so a descriptor with no artefact needs its `schema:about` link to be recognised as Skill guidance. Editorial review remains necessary where that connection is not expressed.

The fixture is illustrative RDF, not a complete instruction package or a claim of publication. It deliberately has no corresponding executable Skill.

## Mandatory metadata discovery (2.2.04)

Run the package-level check as well as RDF validation:

```sh
python tests/check_package.py resources/care-skill/care-authority-to-control
kurra shacl validate resources/care-skill/care-authority-to-control/metadata.ttl --shacl validator.ttl
```

The package checker requires `metadata.ttl` and `SKILL.md`, parses the Turtle, checks an explicitly identified Skill and its Markdown encoding/backlink, and requires a real link from the Markdown body to the packaged metadata. It recognises inline, reference, autolink and HTML links, excluding code examples and image destinations. `metadata.semantic-metadata` is optional and does not replace the required body link. The checker does not validate YAML or the remaining Agent Skills format rules; compare any frontmatter Skill IRI with the RDF identity separately.

For absolute hosted links, supply `--document-url https://host/package/SKILL.md` so the checker can resolve them against the package's published location without fetching anything. Use `--skill-iri IRI` when the graph contains several Skills. Failures are mandatory package errors, not SHACL warnings; RDF validation alone cannot detect a missing file or link. No discovery triple or new predicate is required in the RDF.

## Behavioural tests

Use an environment containing the versions in `tests/requirements.txt`:

```sh
python -m unittest discover -s tests -v
```

The tests cover both accepted Markdown formats, the single-name rule, multilingual and plain descriptions, all five date datatypes, named human/organisation/software contributors, optional-value errors, empty and untyped input, missing mandatory fields, encoding backlinks, conditional step validation, duplicate positions and conditional profile guidance. SHACL-SHACL checks the shapes graph's well-formedness. Requirement citations are checked against the local HTML anchors.

For recommendations, version and status constraints use `sh:Warning` because their complete wording is SHOULD. Language, licence and repository omissions are warnings, while their malformed supplied values violate the explicit SHALL clauses. Optional contributors, citations, additional types and steps are constrained when supplied. No minimum hardware, operating-system or model disclosure is imposed.

Under [2.3.01](../specification.html#2.3.01), a Skill contributor typed only as `schema:SoftwareApplication` triggers one `sh:Warning`. Adding `prov:SoftwareAgent` satisfies the recommendation. Using only `prov:SoftwareAgent` violates the mandatory Schema.org type requirement. Software linked only through `prov:used` is outside this check. Review the role of the software before changing its attribution.

Inspect report severities rather than the CLI exit code alone. The raw SHACL report can be non-conformant when it contains only warnings; accepting that report under a publication policy is a separate decision. The tests inspect the raw report with pySHACL and do not infer compliance from an exit code or a formatted CLI summary.

## Coverage and boundaries

| Requirements | Implemented RDF checks | Separate assessment still needed |
| --- | --- | --- |
| 2.1.01–2.1.07 | Skill IRI and explicit typing; name; descriptions; dates; creator/publisher classes and linked agent names | Description adequacy, factual dates and publisher authority |
| 2.1.08–2.1.12 | Recommended version/status; recommended language/licence/repository presence; supplied-value forms | Version identity, full language-tag validity, licence scope, live repository access |
| 2.2.01 | Encoding IRI, MediaObject typing, reciprocal Skill link and a single media-type string or format IRI | Whether the artefact actually encodes the instructions; format registration |
| 2.2.02 | At least one encoding with `"text/markdown"` or the specified IANA IRI | The real `SKILL.md` filename and its contents/existence |
| 2.2.03 | No graph-only claim of Agent Skills format conformance | Markdown/YAML and directory-name agreement |
| 2.2.04 | Existing Skill IRI, Markdown encoding and backlink checks also cite this requirement | `check_package.py` checks mandatory files, Turtle and the Markdown-to-metadata link; separately compare any frontmatter Skill IRI |
| 2.2.05 | No graph-only claim of supporting-file conformance | Local supporting-file paths |
| 2.3.01 | Contributor IRIs, types and names, with a warning for missing software agent typing | Attribution accuracy and whether the software acted as an agent |
| 2.3.02–2.3.03 | At least one origin property and valid source, citation and history-note values | Whether evidence supports the instructions |
| 2.3.04–2.3.05 | No fixed RDF pattern imposed for these recommendations | Completeness of development provenance; actual revision immutability and recoverability |
| 2.4.01–2.4.02 | Additional-type IRI form; conditional HowToStep names/text; positive integer positions and per-Skill uniqueness | Meaning of additional classes and agreement with the instructions |
| 2.4.03 | Conditional guidance descriptor type, artefact and guidance role | Whether a profile publisher authorised adoption |

The language-tag pattern checks RFC 5646 grammatical forms, including private-use and grandfathered tags. It is not a registry-backed BCP 47 validator; registered-subtag validity and duplicate variant/extension checks require a separate language-tag checker. A pattern pass alone does not establish full compliance with 2.1.10.

`schema:additionalType` values are checked as IRIs; their intended class semantics require review of the defining vocabulary rather than compulsory live fetching.

Shapes have stable descriptive IRIs and separately maintained `schema:citation` values such as `"specification.html#2.1.02"^^xsd:anyURI`. These are relative URL literals for tools to resolve against the validator document location, not RDF IRI references automatically resolved by the Turtle parser. Preserve a released validator with its corresponding specification revision.

## ValPub publication-metadata check

On 7 December 2026 the persistent URL `https://linked.data.gov.au/def/valpub/validator` redirected to `https://agldwg.github.io/valpub-profile/validators/validator.ttl`, which returned HTTP 404. The official deployed file at `https://agldwg.github.io/valpub-profile/validator.shacl.ttl` was reachable and matched the source at [commit c60ca52](https://github.com/AGLDWG/valpub-profile/blob/c60ca52e064b96cebabcea616c1e1a36251a7b75/validator.shacl.ttl).

The source snapshot SHA-256 is `455266624239c9382e50fa7ffd622a190ad65f113f885fbacfd25999158c69ac`. The unmodified snapshot is used for the check; no ValPub rules are disabled or edited. Run:

```sh
python tests/check_valpub.py --report /tmp/skillpub-valpub-report.ttl
```

That command downloads the pinned snapshot and verifies its checksum. To use an already downloaded copy without network access:

```sh
python tests/check_valpub.py --valpub /path/to/valpub-validator.ttl --report /tmp/skillpub-valpub-report.ttl
```

The check also removes the validator's mandatory name in an in-memory negative control and verifies that ValPub rejects it. `validation-evidence.json` records the checked file hash and result.

The current ValPub implementation limits `rdf:type` to one value on an `owl:Ontology`. Accordingly this validator's publication resource is typed only `owl:Ontology`, not additionally `sh:ShapesGraph`. It is still a SHACL shapes graph; SHACL does not require an explicit `sh:ShapesGraph` triple. All named node shapes, property shapes and SPARQL constraints are additionally typed `owl:NamedIndividual`, so ValPub's current element-metadata rules actually check their publication descriptions. Each has a name, description, defining ontology, provenance and example pointer.

A ValPub metadata pass and a SHACL-SHACL syntax pass establish different things. Neither certifies the Skill's semantic quality, full package conformance, procedural adherence or official profile adoption.
