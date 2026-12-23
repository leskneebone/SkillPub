# D10 · Regional publication workflow

**Synthetic publisher statement · 23 December 2026 · D6 revision 2 for CARE-CAT-04-G only**

This replaces [D6](../../care-cat-03/evidence.md#d6) for G. It leaves the original comparison intact. [D4 and D5](../../care-cat-03/evidence.md#d4), [D7 and D8](../../care-cat-03/evidence.md#d7) and [D9](../evidence.md#d9) continue to apply. The publisher cannot expand Community X’s decision.

## Before release

1. A catalogue officer selects the regional variant and records the proposal ID, revision, decision references and intended public audience. Use the existing submission route. Admit the five D5 values verbatim plus exactly one IRI-valued `https://schema.org/spatialCoverage` with value `https://example.org/regions/region-x`. It describes the collection’s subject area. Do not submit recordings, site data, earlier drafts or the decisions.
2. Prepare the public page and machine export in the publisher’s staging environment. Suppress automatic map, place lookup, label expansion, previews with inferred content and geocoding. Do not fetch the IRI. No external AI or new service participates. Retain the existing recording access statement. No licence, new reuse entitlement or additional public notice is introduced.
3. A second officer compares the staged page source and visible content, embedded metadata, export and any catalogue-controlled search preview against D4, D5 and D9. Check for unapproved additions, including coordinates, maps, boundaries, inferred names, recording-site labels and leaked decision details. Check for missing or altered values. Search previews may only repeat approved content. Do not expose internal logs.
4. Stop on any discrepancy, new representation or change of purpose, audience, tool or terms. Return errors to the preparer and repeat the check. Refer a proposed variation to Community X through its governance process. Do not silently switch to the location-free option. Passing this check cannot trigger publication.
5. Retain the candidate, both officers’ identities, review result, version and decision references in the publisher’s internal record. Require a separate release decision tied to the checked version. After any authorised release, compare outputs again and invoke D8 on a discrepancy. Record corrections and their authority. D7’s limits on recall still apply.

## Illustrative staging outputs

The following are fictional excerpts covering all public record fields. The HTML shows the record fragment. The JSON follows D5 with an explicit IRI object for the additional field. The examples model content only, without a live catalogue template, JSON-LD context or public endpoint.

```html
<dl>
<dt>Title</dt><dd>Community X oral-history collection</dd>
<dt>Description</dt><dd>A community-held collection of oral-history recordings. Access to the recordings is restricted; catalogue publication does not grant access.</dd>
<dt>Community</dt><dd>Community X</dd>
<dt>Language</dt><dd>Language X</dd>
<dt>Contact</dt><dd>Institutional catalogue contact for enquiries and corrections</dd>
<dt>Collection subject area</dt><dd><a href="https://example.org/regions/region-x">https://example.org/regions/region-x</a></dd>
</dl>
```

```json
{
  "title": "Community X oral-history collection",
  "description": "A community-held collection of oral-history recordings. Access to the recordings is restricted; catalogue publication does not grant access.",
  "community": "Community X",
  "language": "Language X",
  "contact": "Institutional catalogue contact for enquiries and corrections",
  "https://schema.org/spatialCoverage": {"@id": "https://example.org/regions/region-x"}
}
```

## Publisher’s fictional rehearsal

The publisher reports that a preparer and checker compared both outputs above in staging. They found no enrichment in the preview, hidden fields or search index. The checker stopped test variants with a map, a changed region and an additional site field. No publication followed.

This account supplies no operational logs, independent user test, community assessment of linkage risk, funding agreement or remedy decision. The separate [local check](check.py) tests only the two examples above. It cannot verify the publisher’s account or prove public safety.
