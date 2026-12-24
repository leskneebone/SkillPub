"""Behavioural tests for the SkillPub RDF validator. Run with unittest discovery."""
from pathlib import Path
import unittest
from rdflib import Graph, Namespace, URIRef, BNode, Literal, RDF, RDFS, XSD
from rdflib.namespace import SH, SKOS, OWL
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
EX = Namespace('https://example.org/skillpub/test/')
SP = Namespace('https://example.org/skillpub/')
S = Namespace('https://schema.org/')
P = Namespace('http://www.w3.org/ns/prov#')
PROF = Namespace('http://www.w3.org/ns/dx/prof/')
ROLE = Namespace('http://www.w3.org/ns/dx/prof/role/')
V = Namespace('https://example.org/skillpub/validator/')

class ValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shapes = Graph().parse(ROOT / 'validator.ttl')

    def fixture(self):
        return Graph().parse(ROOT / 'tests/fixtures/skill-valid.ttl')

    def check(self, graph):
        ok, report, _ = validate(graph, shacl_graph=self.shapes, inference='none', advanced=False)
        results = list(report.objects(None, SH.result))
        return ok, report, results

    def assert_clean(self, graph):
        ok, report, results = self.check(graph)
        self.assertTrue(ok, str(list(report.objects(None, SH.resultMessage))))
        self.assertEqual(results, [])

    def assert_violation(self, graph):
        _, report, results = self.check(graph)
        self.assertTrue(any(report.value(r, SH.resultSeverity) == SH.Violation for r in results),
                        str(list(report.objects(None, SH.resultMessage))))

    def test_complete_rdf_description_passes(self):
        self.assert_clean(self.fixture())

    def test_iana_markdown_format_iri_passes(self):
        g = self.fixture()
        g.set((EX['SKILL.md'], S.encodingFormat, URIRef('https://www.iana.org/assignments/media-types/text/markdown')))
        self.assert_clean(g)

    def test_plain_description_and_textual_licence_pass(self):
        g = self.fixture()
        g.set((EX.skill, S.description, Literal('A plain description.')))
        g.set((EX.skill, S.license, Literal('Illustrative licence terms.')))
        self.assert_clean(g)

    def test_optional_sources_and_extra_metadata_pass(self):
        g = self.fixture()
        g.add((EX.skill, P.wasDerivedFrom, EX.source))
        g.add((EX.skill, S.citation, Literal('An example bibliography entry.')))
        g.add((EX.skill, EX.additionalInformation, Literal('Open shape.')))
        self.assert_clean(g)

    def test_all_permitted_date_precisions_pass(self):
        for value, datatype in [('2026', XSD.gYear), ('2026-12', XSD.gYearMonth),
                                ('2026-12-07', XSD.date), ('2026-12-07T10:00:00+11:00', XSD.dateTime),
                                ('2026-12-07T10:00:00+11:00', XSD.dateTimeStamp)]:
            with self.subTest(datatype=datatype):
                g = self.fixture(); g.set((EX.skill, S.dateCreated, Literal(value, datatype=datatype)))
                self.assert_clean(g)

    def test_language_tag_syntax_alternatives_pass(self):
        for tag in ['en', 'en-AU', 'zh-Hant-TW', 'de-CH-1901', 'x-local', 'i-klingon', 'en-US-u-ca-gregory']:
            with self.subTest(tag=tag):
                g = self.fixture(); g.set((EX.skill, S.inLanguage, Literal(tag))); self.assert_clean(g)

    def test_optional_non_howto_step_representation_passes(self):
        g = self.fixture(); g.add((EX.skill, S.step, Literal('A textual step.')))
        self.assert_clean(g)

    def test_unrelated_profile_descriptor_is_out_of_scope(self):
        g = self.fixture(); g.add((EX.profile, PROF.hasResource, EX.unrelated))
        self.assert_clean(g)

    def test_empty_and_untyped_input_fail(self):
        self.assert_violation(Graph())
        g = self.fixture(); g.remove((EX.skill, RDF.type, SP.Skill)); self.assert_violation(g)

    def test_blank_skill_identity_fails(self):
        g = self.fixture(); blank = BNode()
        for s, p, o in list(g):
            if s == EX.skill or o == EX.skill:
                g.remove((s, p, o)); g.add((blank if s == EX.skill else s, p, blank if o == EX.skill else o))
        self.assert_violation(g)

    def test_required_fields_cannot_be_omitted(self):
        for predicate in [S.name, S.description, S.dateCreated, S.dateModified, S.creator, S.publisher, S.encoding]:
            with self.subTest(predicate=predicate):
                g = self.fixture(); g.remove((EX.skill, predicate, None)); self.assert_violation(g)

    def test_invalid_names_fail(self):
        for value in [Literal(''), Literal('  \t'), EX.someName, Literal(123)]:
            with self.subTest(value=value):
                g = self.fixture(); g.set((EX.skill, S.name, value)); self.assert_violation(g)
        g = self.fixture(); g.add((EX.skill, S.name, Literal('Another name'))); self.assert_violation(g)

    def test_description_mixing_and_duplicate_languages_fail(self):
        g = self.fixture(); g.add((EX.skill, S.description, Literal('Plain plus tagged.'))); self.assert_violation(g)
        g = self.fixture(); g.add((EX.skill, S.description, Literal('Second English.', lang='en'))); self.assert_violation(g)
        g = self.fixture(); g.set((EX.skill, S.description, Literal(' '))); self.assert_violation(g)
        g = self.fixture(); g.set((EX.skill, S.description, Literal('First plain.')))
        g.add((EX.skill, S.description, Literal('Second plain.'))); self.assert_violation(g)

    def test_linked_agents_need_correct_types_and_names(self):
        for mutation in ['creator_software', 'publisher_literal', 'missing_creator_type', 'missing_name', 'invalid_software_name']:
            with self.subTest(mutation=mutation):
                g = self.fixture()
                if mutation == 'creator_software': g.set((EX.skill, S.creator, EX.application))
                if mutation == 'publisher_literal': g.set((EX.skill, S.publisher, Literal('Publisher')))
                if mutation == 'missing_creator_type': g.remove((EX.editor, RDF.type, None))
                if mutation == 'missing_name': g.remove((EX.editor, S.name, None))
                if mutation == 'invalid_software_name': g.set((EX.application, S.name, Literal(10)))
                self.assert_violation(g)

    def test_software_contributor_missing_agent_type_warns_only(self):
        g = self.fixture()
        g.remove((EX.application, RDF.type, P.SoftwareAgent))
        g.add((EX.skill, S.contributor, EX.editor))
        g.add((EX.skill, S.contributor, EX.publisher))
        _, report, results = self.check(g)
        self.assertEqual(len(results), 1)
        result = results[0]
        self.assertEqual(report.value(result, SH.resultSeverity), SH.Warning)
        self.assertEqual(report.value(result, SH.focusNode), EX.skill)
        self.assertEqual(report.value(result, SH.resultPath), S.contributor)
        self.assertEqual(report.value(result, SH.value), EX.application)
        self.assertIn('prov:SoftwareAgent', str(report.value(result, SH.resultMessage)))

    def test_prov_software_agent_alone_fails_contributor_requirement(self):
        g = self.fixture()
        g.remove((EX.application, RDF.type, S.SoftwareApplication))
        self.assert_violation(g)

    def test_software_agent_warning_is_scoped_to_skill_contributors(self):
        g = self.fixture()
        g.remove((EX.skill, S.contributor, EX.application))
        g.remove((EX.application, RDF.type, P.SoftwareAgent))
        g.add((EX.skill, P.wasGeneratedBy, EX.drafting))
        g.add((EX.drafting, P.used, EX.application))
        g.add((EX.otherWork, S.contributor, EX.application))
        self.assert_clean(g)
        for agent in [EX.editor, EX.publisher]:
            g.add((EX.skill, S.contributor, agent))
        self.assert_clean(g)

    def test_optional_field_values_are_still_constrained(self):
        for path, bad in [(S.inLanguage, Literal('en_AU')), (S.inLanguage, Literal('en ')),
                          (S.inLanguage, Literal(5)), (S.license, BNode()),
                          (S.codeRepository, EX.repository),
                          (S.codeRepository, Literal('relative', datatype=XSD.anyURI)),
                          (S.citation, BNode()), (P.wasDerivedFrom, Literal('source')),
                          (SKOS.historyNote, EX.note), (S.additionalType, Literal('A class')),
                          (S.contributor, Literal('An assistant'))]:
            with self.subTest(path=path, bad=bad):
                g = self.fixture(); g.set((EX.skill, path, bad)); self.assert_violation(g)

    def test_no_origins_fails(self):
        g = self.fixture()
        for p in [S.citation, P.wasDerivedFrom, SKOS.historyNote]: g.remove((EX.skill, p, None))
        self.assert_violation(g)

    def test_recommendation_omissions_are_warnings_only(self):
        g = self.fixture()
        for p in [S.version, S.creativeWorkStatus, S.inLanguage, S.license, S.codeRepository]: g.remove((EX.skill, p, None))
        ok, report, results = self.check(g)
        self.assertFalse(ok)  # raw SHACL conformance is distinct from policy acceptance
        self.assertEqual(len(results), 5)
        self.assertEqual({report.value(r, SH.resultSeverity) for r in results}, {SH.Warning})

    def test_invalid_recommended_version_is_warning(self):
        g = self.fixture(); g.set((EX.skill, S.version, Literal(12)))
        _, report, results = self.check(g)
        self.assertTrue(results)
        self.assertEqual({report.value(r, SH.resultSeverity) for r in results}, {SH.Warning})

    def test_encoding_must_describe_this_skill(self):
        for mutation in ['missing_type', 'missing_format', 'bad_format', 'missing_backlink', 'wrong_backlink', 'two_formats', 'wrong_markdown']:
            with self.subTest(mutation=mutation):
                g = self.fixture(); artifact = EX['SKILL.md']
                if mutation == 'missing_type': g.remove((artifact, RDF.type, S.MediaObject))
                if mutation == 'missing_format': g.remove((artifact, S.encodingFormat, None))
                if mutation == 'bad_format': g.set((artifact, S.encodingFormat, Literal('not a media type')))
                if mutation == 'missing_backlink': g.remove((artifact, S.about, None))
                if mutation == 'wrong_backlink': g.set((artifact, S.about, EX.otherSkill))
                if mutation == 'two_formats': g.add((artifact, S.encodingFormat, Literal('text/plain')))
                if mutation == 'wrong_markdown': g.set((artifact, S.encodingFormat, Literal('text/plain')))
                self.assert_violation(g)

    def test_invalid_howto_steps_fail(self):
        for mutation in ['missing_name', 'missing_text', 'zero_position', 'string_position', 'duplicate_position']:
            with self.subTest(mutation=mutation):
                g = self.fixture()
                if mutation == 'missing_name': g.remove((EX.first, S.name, None))
                if mutation == 'missing_text': g.remove((EX.first, S.text, None))
                if mutation == 'zero_position': g.set((EX.first, S.position, Literal(0)))
                if mutation == 'string_position': g.set((EX.first, S.position, Literal('1')))
                if mutation == 'duplicate_position': g.set((EX.second, S.position, Literal(1)))
                self.assert_violation(g)

    def test_guidance_descriptors_need_type_role_and_artefact(self):
        for predicate in [RDF.type, PROF.hasRole, PROF.hasArtifact]:
            with self.subTest(predicate=predicate):
                g = self.fixture(); g.remove((EX.guidance, predicate, None)); self.assert_violation(g)

    def test_requirement_references_are_separate_and_resolve_locally(self):
        from html.parser import HTMLParser
        class IDs(HTMLParser):
            def __init__(self): super().__init__(); self.ids = set()
            def handle_starttag(self, tag, attrs):
                values = dict(attrs)
                if 'id' in values: self.ids.add(values['id'])
        parser = IDs(); parser.feed((ROOT / 'specification.html').read_text())
        citations = list(self.shapes.objects(None, S.citation))
        self.assertTrue(citations)
        for citation in citations:
            self.assertEqual(citation.datatype, XSD.anyURI)
            if str(citation).startswith('specification.html#'):
                self.assertIn(str(citation).split('#', 1)[1], parser.ids)

    def test_all_shapes_have_publication_metadata(self):
        for shape in set(self.shapes.subjects(RDF.type, SH.NodeShape)) | set(self.shapes.subjects(RDF.type, SH.PropertyShape)):
            with self.subTest(shape=shape):
                self.assertIsInstance(shape, URIRef)
                for predicate in [S.name, S.description, RDFS.isDefinedBy, SH.name, SH.message]:
                    self.assertTrue(list(self.shapes.objects(shape, predicate)), str(predicate))

    def test_meta_shacl_syntax(self):
        # The empty graph should fail the input guard, while the shapes graph
        # itself passes the SHACL-SHACL well-formedness check.
        ok, report, _ = validate(Graph(), shacl_graph=self.shapes, meta_shacl=True, inference='none')
        self.assertFalse(ok)
        self.assertTrue(list(report.objects(None, SH.result)))

if __name__ == '__main__':
    unittest.main()
