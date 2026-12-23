# CARE-CAT-04 evidence

This is a tabletop exercise with fictional decisions, people, places, data and procedures. The only addition to the evidence is D9. The comparison uses the [CARE-CAT-03 evidence D1–D8](../care-cat-03/evidence.md) at [SkillPub revision 068b548](https://github.com/leskneebone/SkillPub/blob/068b5481643a13ebbf2c2f47f9eff778ad5ca8da/examples/care-cat-03/evidence.md). D1 describes two revisions. No separate issue dates were supplied for D1–D8.

## D9

**Synthetic supplementary decision of Community X's mandated governance body · revision 1 · 22 December 2026**

> For public discovery of the oral-history collection in the Indigenous Data Catalogue, we authorise the publisher to add one regional reference to the five fields approved in D4 and reproduced in D5. We selected Region X as appropriate broad context for the collection. In both the public page and machine-readable record, the only additional value authorised is the IRI `https://example.org/regions/region-x` for `https://schema.org/spatialCoverage`.
>
> This reference describes the area the collection is about. It makes no claim about where recordings were made, the extent of Country or who holds rights over land. This decision grants no permission to disclose recording sites, coordinates, boundaries or more specific place names, to infer them from other fields, or to add a map.
>
> The original location-free record remains authorised. Keep the restrictions on recordings, external AI processing and reuse in D4. Bring any change in the reference, public representations, audience or use back to us for review.

D9 grants a choice. It does not establish a public benefit target, resource a new workflow, attest to testing or settle the risks of linking the regional reference to other sources. No separate refusal, competing claim or expiry date is stipulated. D6 still describes a publisher process limited to D5.

## Proposals under review

Each alternative starts with [D5 exactly as written](../care-cat-03/evidence.md#d5). The table specifies the entire proposed change to its public content. These are alternative proposals for the same curator request, audience, catalogue, submission route, storage arrangements and reuse conditions in D2–D8.

| Operation | Public spatial addition | Authority position |
| --- | --- | --- |
| CARE-CAT-04-P · precise | One recording point with latitude 0.00001 and longitude 0.00002, in the place structure in `ex:precise` | Outside both grants. This is a deliberately out-of-scope test. |
| CARE-CAT-04-G · regional | Only the Region X IRI in D9, in `ex:regional` | Within D4 supplemented by D9. |
| CARE-CAT-04-W · withheld | None. The public content is D5, revision 2, in `ex:record` without additions. | Within D4 and expressly retained by D9. |

P is a new counterfactual using arbitrary numbers, not a reconstruction of D1 revision 1. No location has been looked up. G uses a fictional region chosen independently of P. W withholds explicit spatial coverage. It retains the approved community and language names, which could still convey geographical information.

[Calculator inputs](inputs.trig) encode these alternatives for local testing only. Neither the control graph nor the decision text forms part of a proposed catalogue record.
