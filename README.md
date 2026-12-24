# SkillPub
SkillPub Profile for managing agent skill publication, management and reuse

## Draft specification and validator

Read [specification.html](https://leskneebone.github.io/SkillPub/specification.html) for the proposed publication requirements and use [validator.ttl](validator.ttl) to check their RDF constraints. [Validation instructions and coverage](tests/README.md) explain the behavioural tests, ValPub metadata check, and file, retrieval and editorial checks that remain separate.

```sh
kurra shacl validate tests/fixtures/skill-valid.ttl --shacl validator.ttl
```

## Draft CARE Skills

The [CARE Skill collection](resources/care-skill/README.md) contains four principle-level Skills for assessing a specified Indigenous data operation, with RDF metadata and a proposed IDN-CP guidance-resource arrangement.

The [CARE-CAT-05 worked example](examples/care-cat-05/README.md) tests whether an AI assistant should fill a gap in contributor metadata. It compares four proposals, including a public score derived from restricted inputs, and records what each Skill found.

## Reusable supporting resources

Several Skills may need the same vocabulary, governance pattern, procedure or test. A future SkillPub revision could distinguish resources needed to perform a task from optional guidance and examples. For each dependency, identify its purpose, IRI, applicable version and access conditions. Record the exact revision actually used in the assessment, especially where a policy, vocabulary or calculator changes. A reference to restricted evidence can itself be sensitive.

The CARE collection gives us several candidates to explore.

| Resource | Possible use across Skills |
| --- | --- |
| [Draft Data Disclosure Treatments vocabulary](https://github.com/idn-au/indigenous-data-catalogue/blob/d8ea4061c0e04c69a73265f82beaec33a00bf01f/resources/reference/vocabs/drafts/data-disclosure-treatments.ttl) | Describe how information was withheld, generalised, obfuscated, embargoed or withdrawn. |
| [Agents Governance Profile](https://github.com/idn-au/agents-governance-profile) and proposed patterns for assertions about Agents | Distinguish a contribution, a declaration, its provenance and permission to disclose it in a particular context. |
| Proposed community-maintained RDF collection of software agent identities | Help publishers select and reuse agent IRIs. Each entry could explain the choice, distinguish the agent from similarly named models and link to verified identifiers in Wikidata, DBpedia or developer-maintained sources. |
| [ODRL policies](https://www.w3.org/TR/odrl-model/) | Describe permissions, prohibitions and duties for a particular party, release and audience. |
| Disclosure risk assessment procedures | Check what a join, missing field, public explanation or score comparison could reveal. |
| Synthetic behavioural tests such as [CARE-CAT-04](examples/care-cat-04/README.md) and [CARE-CAT-05](examples/care-cat-05/README.md) | Test changed instructions against stable evidence without exposing protected material. |
| Evidence and decision record templates | Keep an assessment, an authorised decision and evidence of implementation distinct. |

These are design candidates. The four Skills remain independently usable. The DDT terms and extensions to Agent governance are experimental, and no vocabulary or policy document alone establishes authority for an operation.

## Licence

SkillPub’s original specification, ontology and documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), except where otherwise indicated. See [LICENSE](LICENSE). Retain the attribution and licence notices for third-party material. Independently published Skills retain their own licences.
