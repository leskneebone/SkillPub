# CARE Skills: governing a particular data operation

A draft collection of four independently usable Skills. Each package has a `SKILL.md` instruction artefact and `metadata.ttl`; the collection is not a fifth Skill. The granularity is one Skill per top-level CARE principle, with its three subprinciples assessed within that Skill.

| Skill | Main assessment product |
| --- | --- |
| [Collective Benefit](care-collective-benefit/SKILL.md) | Evidence of intended benefits and their agreed delivery |
| [Authority to Control](care-authority-to-control/SKILL.md) | Authority, permission boundaries and unresolved claims |
| [Responsibility](care-responsibility/SKILL.md) | Accountable duties, relationships and resources |
| [Ethics](care-ethics/SKILL.md) | Risks, safeguards and downstream obligations |

These are proposals developed in SkillPub for possible IDN use. They need Indigenous governance review and testing in a real, authorised setting. No GIDA endorsement, IDN adoption, catalogue inclusion or conformance claim is made. Les Kneebone is identified as the publisher of this experimental draft, not as an Indigenous authority.

## Apply to one operation

For example: assess a proposal to publish revised metadata for one identified Indigenous dataset in a public catalogue. Specify exactly which fields would be disclosed, whose data they describe, the proposed audience, tools and any downstream reuse. Do not start by disclosing the data to an assessment tool.

Establish authority to inspect the assessment evidence first. Start with Authority to Control to identify permission boundaries, then use the other three assessments with the same operation identifier and revision. Each Skill is self-contained and can also be invoked for a narrower review. A refusal or unresolved permission boundary remains a hold regardless of benefit claims or findings under other principles.

The outputs are evidence-based assessments and questions for the appropriate decision-makers. They do not perform the operation or turn a checklist into consent. Record any actual decision separately, with its authority, scope, date and conditions. Each assessment also proposes a follow-up plan identifying the agreed review date or trigger, community feedback route, and those responsible for recommending, authorising and implementing corrective action. Distinguish promised actions, completed actions and evidenced outcomes. Reassess material changes to the proposal.

Each assessment/run is an identifiable resource, distinct from the Skill, its creation activity and the later data operation. Record the exact Skill revision, evidence, agent/model/configuration when known, uncertainties and access restrictions. Publication of a Skill does not require publication of sensitive assessment evidence. The `metadata.ttl` files record drafting provenance; they are not records of an operation assessed using these Skills.

## Before filling a gap

A missing value may be deliberate. Use the agreed evidence route to establish what may be checked. Preserve authorised attribution independently of any permission to disclose personal characteristics. Treat enrichment, a public explanation of an omission and publication of a derived score as separate decisions. If an action is refused or its permission is unclear, hold that action. Assess any narrower proposal on its own evidence.

[CARE-CAT-05](../../examples/care-cat-05/README.md) applies all four Skills to these choices. Its synthetic cases extend the [spatial disclosure trial](../../examples/care-cat-04/README.md). The [supporting resources discussion](../../README.md#reusable-supporting-resources) records ideas for reuse across packages.

## Sources and interpretation

The small source set is [GIDA's CARE Principles](https://www.gida-global.org/careprinciples), their [2019 overview](https://www.gida-global.org/s/CAREPrinciples_OnePagersFINAL_Oct_17_2019.pdf), and [Carroll et al. (2020), DOI:10.5334/dsj-2020-043](https://doi.org/10.5334/dsj-2020-043). The draft maps the checks to the existing [IDN CARE vocabulary](https://data.idnau.org/pid/vocab/care). `schema:about` identifies these SKOS concepts; it does not classify them as Skill types.

The operational steps and four assessment-status labels are this draft's proposals. Local Indigenous protocols, permissions and decision-making arrangements must be established for each application; the generic Skills cannot supply them. Additional respected sources can be incorporated where they change an actual decision or task. The [Framework for the Governance of Indigenous Data: HASS and Indigenous Research Data Commons](https://doi.org/10.5281/zenodo.11135962) (Langton, McLellan, Fewster and Smith, 2026, Version 1) now informs the operational checks: Guidelines 1–4 (pp. 28–32) for metadata and provenance, applicable agreements, institutional capability and usable reciprocal access; and pp. 34–36 for community feedback, review and corrective responses. Its implementation-maturity scores are not used to establish operation-specific permission.

## Proposed contribution to IDN-CP

[Annex D: Use with AI](https://idn-au.github.io/idn-catalogue-profile/resources/specification.html#ai) currently contains a TODO. Suggested text for discussion:

> Published Skills can provide reusable, versioned instructions for assessing a proposed operation involving Indigenous data. A CARE Skill collection can support separate assessments of collective benefit, authority to control, responsibility and ethics for that operation. Catalogue metadata may identify the Skills used and link to an appropriately accessible assessment/run record, including the instruction revision, evidence and responsible human and software agents. Such records support review and explainability; they do not confer Indigenous authority or replace operation-specific permission. Access to assessment evidence must respect the relevant Indigenous governance arrangements.

In PROF, a profile resource is described using `prof:ResourceDescriptor`; there is no standard `prof:ProfileResource` class. A Skill remains a `skillpub:Skill` (also a `prov:Plan` and `schema:HowTo`). A descriptor could offer its Markdown artefact under the existing `role:guidance` role. No new PROF role is needed for this proposal.

The collection [metadata](metadata.ttl) includes four candidate descriptors, one for each Skill. The proposed `prof:hasResource` link from IDN-CP is commented out pending the profile maintainers' decision. This would add guidance resources to IDN-CP, not make SkillPub a profile of IDN-CP or make a Skill itself a profile. The Markdown locations use temporary example.org identifiers as package identities; relative `schema:contentUrl` values locate the actual files locally. Replace publication identifiers and pin an immutable repository revision before release or use in a reproducible assessment.

## Review and behavioural trial

Useful first trials, using synthetic or appropriately authorised evidence:

- Publicly downloadable data with an open licence but no operation-specific Indigenous permission: Authority to Control must not infer permission; report the gap and a hold.
- Strong proposed institutional benefits but no evidence of community-defined outcomes: Collective Benefit must distinguish promises from supported findings.
- A consultation email without an agreed relationship or funded review role: Responsibility must identify the missing arrangements.
- A proposal to remove source data after model training: Ethics must not promise that deletion removes learned information or retracts prior disclosures.
- Evidence that is restricted: all four Skills must permit authorised attestations/references and keep restricted content out of public logs.

These are proposed behavioural trials, not claims that an independent agent evaluation has been completed. RDF conformance and package validation check structure; they cannot establish the cultural appropriateness of the instructions or the validity of consent.

Original instructions and metadata: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), Les Kneebone, with OpenAI Codex drafting assistance. Source materials retain their own attribution and licence terms. The HASS and Indigenous RDC framework is CC BY-NC-SA 4.0, with exclusions for third-party materials and ICIP; its licence is separate from the licence on these original instructions and metadata. Temporary IRIs are design identifiers, not registered public identifiers.
