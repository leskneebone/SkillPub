"""Behavioural tests of mandatory metadata discovery, independent of SHACL."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from rdflib import BNode, Graph, Literal, Namespace, RDF, RDFS, URIRef
from check_package import check_package

S = Namespace('https://schema.org/')
SP = Namespace('https://example.org/skillpub/')
EX = Namespace('https://example.org/skillpub/test/')
ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.package = Path(self.temp.name) / 'example-skill'
        self.package.mkdir()
        self.metadata = self.package / 'metadata.ttl'
        self.entry = self.package / 'SKILL.md'
        Graph().parse(ROOT / 'tests/fixtures/skill-valid.ttl').serialize(self.metadata, format='turtle')
        self.write_entry('[Metadata](metadata.ttl)')

    def write_entry(self, body):
        self.entry.write_text('---\nname: example-skill\ndescription: An example Skill.\n---\n\n' + body + '\n')

    def mutate(self, change):
        graph = Graph().parse(self.metadata)
        change(graph)
        graph.serialize(self.metadata, format='turtle')

    def test_body_link_passes_without_optional_discovery_frontmatter(self):
        self.assertEqual(check_package(self.package), [])

    def test_reference_html_and_fragment_links_pass(self):
        for body in ['[Metadata][rdf]\n\n[rdf]: ./metadata.ttl',
                     '<a href="metadata.ttl">Metadata</a>',
                     '[Metadata](metadata.ttl#skill)']:
            with self.subTest(body=body):
                self.write_entry(body)
                self.assertEqual(check_package(self.package), [])

    def test_hosted_absolute_link_and_autolink_pass_with_document_url(self):
        for body in ['[Metadata](https://host.example/pkg/metadata.ttl)',
                     '<https://host.example/pkg/metadata.ttl>']:
            with self.subTest(body=body):
                self.write_entry(body)
                self.assertEqual(check_package(self.package, document_url='https://host.example/pkg/SKILL.md'), [])

    def test_missing_required_files_fail(self):
        for filename in ['metadata.ttl', 'SKILL.md']:
            with self.subTest(filename=filename):
                path = self.package / filename
                original = path.read_bytes(); path.unlink()
                self.assertTrue(check_package(self.package))
                path.write_bytes(original)

    def test_metadata_in_differently_named_file_is_not_sufficient(self):
        self.metadata.rename(self.package / 'description.ttl')
        self.write_entry('[Metadata](description.ttl)')
        self.assertTrue(check_package(self.package))

    def test_malformed_or_untyped_metadata_fails(self):
        for text in ['not Turtle at all', '@prefix ex: <https://example.org/> . ex:s ex:p ex:o .']:
            with self.subTest(text=text):
                self.metadata.write_text(text)
                self.assertTrue(check_package(self.package))

    def test_blank_node_skill_identity_fails(self):
        def blank_skill(graph):
            blank = BNode()
            for s,p,o in list(graph):
                if s == EX.skill or o == EX.skill:
                    graph.remove((s,p,o)); graph.add((blank if s==EX.skill else s,p,blank if o==EX.skill else o))
        self.mutate(blank_skill)
        self.assertTrue(check_package(self.package))

    def test_missing_or_wrong_skill_encoding_links_fail(self):
        for predicate in [S.encoding, S.about]:
            with self.subTest(predicate=predicate):
                original = self.metadata.read_bytes()
                self.mutate(lambda g: g.remove((EX.skill if predicate==S.encoding else EX['SKILL.md'],predicate,None)))
                self.assertTrue(check_package(self.package))
                self.metadata.write_bytes(original)

    def test_frontmatter_code_images_and_wrong_targets_are_not_discovery_links(self):
        for body in ['No metadata link.', '`[Metadata](metadata.ttl)`',
                     '```markdown\n[Metadata](metadata.ttl)\n```',
                     '![Metadata](metadata.ttl)', '[Metadata](other/metadata.ttl)',
                     '[Metadata](https://unrelated.example/metadata.ttl)']:
            with self.subTest(body=body):
                self.write_entry(body)
                self.assertTrue(check_package(self.package))
        self.entry.write_text('---\nmetadata:\n  semantic-metadata: "[Metadata](metadata.ttl)"\n---\nInstructions only.\n')
        self.assertTrue(check_package(self.package))

    def test_explicit_selection_is_required_for_multiple_skills(self):
        self.mutate(lambda g: g.add((EX.other, RDF.type, SP.Skill)))
        self.assertTrue(check_package(self.package))
        self.assertEqual(check_package(self.package, skill_iri=str(EX.skill)), [])
        self.assertTrue(check_package(self.package, skill_iri=str(EX.missing)))

    def test_media_object_subclass_is_accepted_like_shacl(self):
        def specialise(graph):
            graph.set((EX['SKILL.md'], RDF.type, EX.InstructionFile))
            graph.add((EX.InstructionFile, RDFS.subClassOf, S.MediaObject))
        self.mutate(specialise)
        self.assertEqual(check_package(self.package), [])

    def test_iana_format_passes(self):
        self.mutate(lambda g: g.set((EX['SKILL.md'], S.encodingFormat, URIRef('https://www.iana.org/assignments/media-types/text/markdown'))))
        self.assertEqual(check_package(self.package), [])

    def test_all_published_care_packages_pass(self):
        packages = list((ROOT / 'resources/care-skill').glob('*/SKILL.md'))
        self.assertEqual(len(packages), 4)
        for path in packages:
            with self.subTest(package=path.parent.name):
                self.assertEqual(check_package(path.parent), [])


if __name__ == '__main__':
    unittest.main()
