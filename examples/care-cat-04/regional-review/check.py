"""Offline content check for the two fixed D10 fixtures. Python 3, standard library."""
import json
from pathlib import Path
from html import escape

HERE = Path(__file__).resolve().parent
FIELD = "https://schema.org/spatialCoverage"
REGION = "https://example.org/regions/region-x"


def block(text, language):
    return text.split("```" + language + "\n", 1)[1].split("\n```", 1)[0]


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate field")
    return dict(pairs)


def main():
    base = (HERE / "../../care-cat-03/evidence.md").read_text(encoding="utf-8")
    decision = (HERE / "../evidence.md").read_text(encoding="utf-8").split("## D9\n")[1]
    workflow = (HERE / "evidence.md").read_text(encoding="utf-8")
    if f"`{REGION}` for `{FIELD}`" not in decision.split("## Proposals")[0]:
        raise ValueError("Review D9 before changing the expected values")
    fields = json.loads(block(base.split("### D5\n")[1], "json"), object_pairs_hook=unique)
    if set(fields) != {"title", "description", "community", "language", "contact"}:
        raise ValueError("D5 changed")
    expected = {**fields, FIELD: {"@id": REGION}}
    rows = [f"<dt>{k.title()}</dt><dd>{escape(v)}</dd>" for k, v in fields.items()]
    rows.append(f'<dt>Collection subject area</dt><dd><a href="{REGION}">{REGION}</a></dd>')
    template = "\n".join(["<dl>", *rows, "</dl>"])

    def matches(page, export):
        return page == template and export == expected

    page = block(workflow, "html")
    export = json.loads(block(workflow, "json"), object_pairs_hook=unique)
    if not matches(page, export):
        raise ValueError("The sample output differs from D5 plus D9")
    cases = {
        "missing region": (page, fields),
        "different region": (page, {**export, FIELD: {"@id": REGION + "-other"}}),
        "literal in place of IRI": (page, {**export, FIELD: REGION}),
        "extra location": (page, {**export, "geo": {"latitude": 0}}),
        "embedded map": (page + "<iframe></iframe>", export),
        "wrong relationship": (page.replace("Collection subject area", "Recording site"), export),
        "missing restriction": (page, {**export, "description": "A collection."}),
    }
    for name, pair in cases.items():
        if matches(*pair):
            raise ValueError(f"Accepted {name}")
    print(f"D5 + D9 matched both fixtures. Rejected {len(cases)} altered pairs.")


if __name__ == "__main__":
    main()
