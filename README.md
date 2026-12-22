# SkillPub
SkillPub Profile for managing agent skill publication, management and reuse

## Draft specification and validator

Read [specification.html]([specification.html](https://leskneebone.github.io/SkillPub/specification.html)) for the proposed publication requirements and use [validator.ttl](validator.ttl) to check their RDF constraints. [Validation instructions and coverage](tests/README.md) explain the behavioural tests, ValPub metadata check, and file, retrieval and editorial checks that remain separate.

```sh
kurra shacl validate tests/fixtures/skill-valid.ttl --shacl validator.ttl
```

## Draft CARE Skills

The [CARE Skill collection](resources/care-skill/README.md) contains four principle-level Skills for assessing a specified Indigenous data operation, with RDF metadata and a proposed IDN-CP guidance-resource arrangement.

## Licence

SkillPub’s original specification, ontology and documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), except where otherwise indicated. See [LICENSE](LICENSE). Retain the attribution and licence notices for third-party material. Independently published Skills retain their own licences.
