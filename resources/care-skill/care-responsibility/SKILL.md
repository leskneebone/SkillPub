---
name: care-responsibility
description: Assess accountable delivery of a specified Indigenous data operation, examining relationships, resourcing, capability and the treatment of Indigenous languages and worldviews.
license: CC-BY-4.0
metadata:
  version: "0.2.0-draft"
  skill-iri: "https://example.org/skillpub/resources/care-skill/care-responsibility"
  semantic-metadata: "metadata.ttl"
---

# CARE: Responsibility — assess a data operation

Draft operational interpretation for review with Indigenous governance practitioners and relevant Indigenous rights holders. This Skill supports a person, organisation or software agent preparing a decision; it has not been endorsed by GIDA or IDN. It does not establish permission to perform the proposed operation.

## Establish the operation boundary

Obtain an operation identifier and a description of the proposed action: purpose, data and revision, affected Indigenous Peoples, requester, intended recipients, tools/services, storage, outputs and proposed reuse. Record missing details as questions. Do not substitute a broad assessment of the organisation or dataset for this operation.

Use only evidence you are permitted to inspect. Begin with supplied metadata, agreements and protocols; do not upload restricted data or evidence to a model, external service or public log to conduct this assessment. If authority to access further evidence is unclear, pause that access and seek direction through the nominated governance process. A restricted evidence reference or an authorised attestation may suffice; do not demand publication of the underlying material.

Record applicable community-specific instructions and who authorised them. If instructions conflict, identify the conflict and refer it to the appropriate decision-makers. Public availability, an open licence, a favourable CARE score or a custodian's request does not establish Indigenous permission. Evidence of refusal or an unresolved permission boundary requires a hold recommendation for the affected operation; an expected benefit cannot override it.

**Before enriching metadata, including with AI**, use only authorised evidence to check whether an omission is deliberate and which actions are permitted. A gap or a lower score gives no authority to search, join records, infer, reconstruct or supply a value. If the reason remains unclear or permission is unresolved, pause the proposed enrichment and refer the question through the agreed process. Respect a refusal without seeking the value elsewhere. Assess any proposal to publish a withholding flag, explanation or derived score separately. Preserve independently authorised credit and omissions without demanding a sensitive explanation.

## Assess responsibility

1. **R1 — Relationships.** Identify the accountable people and the relationships through which the operation was agreed. Check how questions, complaints, corrections and progress will be handled with the relevant Indigenous parties. A contact name or an unanswered consultation invitation does not demonstrate an established relationship.

   Check agreed arrangements for individual or collective credit, anonymity and separate disclosure of personal characteristics. Never infer Indigenous status from names, affiliations, roles, participation in research or the subject of a work.
2. **R2 — Capability and capacity.** Identify the skills, resources and infrastructure needed by the Indigenous participants to exercise their agreed roles. Check who provides and funds them. Also assess whether the institution, operator and any service provider have the cultural understanding, technical capability and resources to fulfil their agreed obligations. Identify evidence appropriate to this operation, such as relevant experience, training or tested procedures; record gaps, responsible parties and how they will be addressed. Do not place the whole burden of capability building on Indigenous participants. Flag governance work, interpretation or review that relies on unresourced community labour. Make capacity commitments specific to this operation rather than inventing a training programme.

   Identify who can apply and verify the agreed treatment across websites, APIs, indexes, caches, exports and derived products. Ask for authorised evidence of tests, routes for urgent action and limits on control of third-party copies.
3. **R3 — Languages and worldviews.** Examine proposed labels, categories, translations and interpretations with appropriately authorised knowledge holders. Preserve community-approved terminology and context. Establish how the relevant Indigenous parties can contribute, review and correct metadata and interpretations, including who implements authorised changes and maintains their provenance. Do not invent translations, erase distinctions for technical convenience or ask people to disclose restricted knowledge to satisfy this assessment.

Include in the result: An accountability plan showing agreed duties, responsible parties, resources, reporting and correction routes; outstanding relationship or interpretation issues.

## Return an assessment for decision

For each of the three checks, record: finding; evidence reference and date/version; whose position it represents; uncertainty or conflicting evidence; required action; and the party able to resolve it. Distinguish observed facts, attributed statements and your inference. For a claim of non-applicability, record the reason and seek confirmation from the appropriate authority; do not silently omit the check.

Choose one status for this principle. Use the first applicable status below and record every outstanding issue, including evidence gaps alongside any required changes.

1. **hold — refusal or unresolved permission**. If permission has been refused or its scope remains unclear, identify the affected action and refer it to the appropriate Indigenous decision-makers.
2. **changes required**. The evidence demonstrates a specific problem with the proposed operation or its arrangements. Cite the evidence, explain what must change and identify who can make and verify the correction.
3. **insufficient evidence**. A material question prevents a finding, and further evidence could show that the current arrangements are adequate. State what is unknown, what would resolve it and who can confirm it. Missing documentation alone does not establish a failure.
4. **ready for authorised review**. The evidence supports a finding on this principle. Explain why any remaining follow-up does not affect that finding.

For R2, unconfirmed community participation in a proposed review leaves an evidence gap. If the plan depends on community reviewers and the publisher confirms that the agreed funding for their work has been removed without replacement, the plan needs to change.

Identify who decides next. These draft statuses apply only to this principle. They confer neither CARE certification nor consent. Never issue approval on behalf of Indigenous rights holders.

Give the assessment/run a distinct identifier. Record its date (and exact times when known), the operation and data revision, the Skill IRI and exact revision used (commit or content digest), evidence versions, responsible human/organisation and contributing software agent. For software assistance, record the application, model and configuration when known, their evidence source and the period of use; mark unknowns without inventing values. Keep the assessment run's provenance distinct from Skill creation provenance and from any later data operation.

Where RDF is used, model the assessment as a `prov:Entity` generated by a `prov:Activity`; associate the run with its agents and use a `prov:Association` with `prov:hadPlan` linking to this Skill. Record the exact instruction revision with `prov:used`. Link the assessment to the operation it assesses with `schema:about`, keeping the assessment and proposed operation distinct. Restrict the provenance record as needed and expose only an authorised summary.

Return the assessment and a proposed next action. Do not carry out the underlying data operation, contact other parties or edit/publish catalogue records merely because this Skill was invoked. Reassess if the purpose, data, recipients, tools, permissions or output/reuse arrangements change.

## Follow-up and review

Include an operation-specific follow-up plan for this principle: the agreed review date or trigger, accountable person or body, culturally appropriate route for community feedback, and who can recommend, authorise and implement corrective action. Identify the applicable agreement and its review arrangements; an existing agreement can cover this operation. Record missing arrangements as unresolved conditions rather than inventing a new governance body or agreement.

Where relevant, specify how concerns about representation, permission or harm can lead to correction, withdrawal or reclassification. Record practical limits on those actions and refer contested decisions to the established Indigenous governance process. If the operation later proceeds, link subsequent feedback, decisions and implemented responses to the operation and assessment records; do not claim that scheduling a review means it occurred. Distinguish actions promised, actions completed, outcomes evidenced and challenges still unresolved. This assessment does not authorise ongoing monitoring, contact or changes to data.

## Sources and scope

Use [GIDA's CARE Principles](https://www.gida-global.org/careprinciples) and [Carroll et al. (2020)](https://doi.org/10.5334/dsj-2020-043) to interpret this principle, alongside authorised local protocols. The three checks map to [R1](https://data.idnau.org/pid/vocab/care/R1), [R2](https://data.idnau.org/pid/vocab/care/R2) and [R3](https://data.idnau.org/pid/vocab/care/R3) in IDN's CARE vocabulary. The procedure and workflow labels are SkillPub draft proposals, not quotations or additional rules issued by GIDA.

The [Framework for the Governance of Indigenous Data: HASS and Indigenous Research Data Commons](https://doi.org/10.5281/zenodo.11135962) (Langton, McLellan, Fewster and Smith, 2026, Version 1) provides additional guidance: Guidelines 1–4 (pp. 28–32) for metadata, agreements, reciprocal access and capabilities, and implementation and accountability provisions (pp. 34–36) for review and follow-up. These instructions translate selected guidance into operation-specific assessment questions; they do not reproduce the framework's implementation-maturity scoring or make it a permission test. The framework has its own CC BY-NC-SA 4.0 licence and exclusions for third-party material and ICIP.

The original Skill instructions are CC BY 4.0, credited to Les Kneebone with OpenAI Codex drafting assistance. Source materials retain their own attribution and licences. See [metadata.ttl](metadata.ttl) for publication metadata and creation provenance.
