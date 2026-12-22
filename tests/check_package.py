"""Check the package-level metadata-discovery requirements of SkillPub 2.2.04.

Run alongside validator.ttl, not as a claim of complete package conformance.
No network requests are made. Original SkillPub code: CC BY 4.0; see LICENSE.
"""
from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urldefrag, urljoin

from markdown_it import MarkdownIt
from rdflib import Graph, Literal, Namespace, RDF, RDFS, URIRef, XSD

S = Namespace('https://schema.org/')
SP = Namespace('https://example.org/skillpub/')
MARKDOWN_IRI = URIRef('https://www.iana.org/assignments/media-types/text/markdown')


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            href = dict(attrs).get('href')
            if href is not None:
                self.hrefs.append(href)


def check_package(package, *, skill_iri=None, document_url=None):
    """Return mandatory 2.2.04 failures for one local package.

    Select an explicit IRI when several Skill descriptions share the file.
    document_url is the public SKILL.md URL, used only to resolve links.
    YAML and other Agent Skills format rules remain separate checks.
    """
    package = Path(package).resolve()
    metadata = package / 'metadata.ttl'
    entrypoint = package / 'SKILL.md'
    errors = [f'2.2.04: required file is missing: {p.name}'
              for p in (metadata, entrypoint) if not p.is_file()]
    if errors:
        return errors
    try:
        graph = Graph().parse(metadata, format='turtle')
    except Exception as error:
        return [f'2.2.04: metadata.ttl is not readable Turtle: {error}']
    skills = set(graph.subjects(RDF.type, SP.Skill))
    selected = URIRef(skill_iri) if skill_iri else None
    if selected is not None and selected not in skills:
        errors.append('2.2.04: the selected Skill IRI is not explicitly typed skillpub:Skill.')
    elif selected is None and len(skills) != 1:
        errors.append('2.2.04: metadata must identify a selected Skill; use --skill-iri if it describes several Skills.')
    else:
        selected = selected if selected is not None else next(iter(skills))
        if not isinstance(selected, URIRef):
            errors.append('2.2.04: the Skill must be identified by an IRI, not a blank node.')
        encodings = list(graph.objects(selected, S.encoding))
        if not any(
            isinstance(encoding, URIRef)
            and any(S.MediaObject in graph.transitive_objects(cls, RDFS.subClassOf)
                    for cls in graph.objects(encoding, RDF.type))
            and (encoding, S.about, selected) in graph
            and any(value == MARKDOWN_IRI or value == Literal('text/markdown')
                    or value == Literal('text/markdown', datatype=XSD.string)
                    for value in graph.objects(encoding, S.encodingFormat))
            for encoding in encodings
        ):
            errors.append('2.2.04: the selected Skill must link to a Markdown encoding describing that same Skill.')
    try:
        text = entrypoint.read_text(encoding='utf-8')
    except (OSError, UnicodeError) as error:
        return errors + [f'2.2.04: cannot read SKILL.md: {error}']
    # Frontmatter discovery strings are additional metadata, not body links.
    body = re.sub(r'\A---[ \t]*\r?\n.*?^---[ \t]*(?:\r?\n|$)', '', text,
                  count=1, flags=re.DOTALL | re.MULTILINE)
    parser = Links()
    parser.feed(MarkdownIt('commonmark', {'html': True}).render(body))
    base = document_url or entrypoint.as_uri()
    expected = urldefrag(urljoin(base, 'metadata.ttl'))[0]
    if not any(urldefrag(urljoin(base, href))[0] == expected for href in parser.hrefs):
        errors.append('2.2.04: SKILL.md must link to its packaged metadata.ttl; use --document-url for absolute hosted links.')
    return errors


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('package', type=Path)
    parser.add_argument('--skill-iri', help='Select the Skill described by this package.')
    parser.add_argument('--document-url', help='Published URL of SKILL.md for resolving hosted links.')
    args = parser.parse_args()
    errors = check_package(args.package, skill_iri=args.skill_iri, document_url=args.document_url)
    for error in errors:
        print(error)
    if not errors:
        print('2.2.04 metadata discovery: passed (other package requirements are not assessed).')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
