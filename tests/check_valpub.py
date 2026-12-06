"""Check publication metadata against a pinned, unmodified official ValPub snapshot."""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
from rdflib import Graph, URIRef
from rdflib.namespace import SH
from pyshacl import validate
import pyshacl
import rdflib

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'https://raw.githubusercontent.com/AGLDWG/valpub-profile/c60ca52e064b96cebabcea616c1e1a36251a7b75/validator.shacl.ttl'
SOURCE_SHA256 = '455266624239c9382e50fa7ffd622a190ad65f113f885fbacfd25999158c69ac'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--valpub', type=Path, help='Use a local copy of the pinned snapshot instead of downloading it.')
    parser.add_argument('--report', type=Path, help='Write the raw SHACL report as Turtle.')
    args = parser.parse_args()
    if args.valpub:
        source_bytes = args.valpub.read_bytes()
    else:
        with urllib.request.urlopen(SOURCE, timeout=30) as response:
            source_bytes = response.read()
    if hashlib.sha256(source_bytes).hexdigest() != SOURCE_SHA256:
        raise SystemExit('ValPub snapshot checksum differs from the recorded source. Review the dependency before updating the pin.')
    data_bytes = (ROOT / 'validator.ttl').read_bytes()
    source_graph = Graph().parse(data=source_bytes, format='turtle')
    data_graph = Graph().parse(data=data_bytes, format='turtle')
    conforms, report, _ = validate(data_graph, shacl_graph=source_graph, inference='none', advanced=False)
    results = list(report.objects(None, SH.result))
    counts = Counter(str(report.value(r, SH.resultSeverity)).split('#')[-1] for r in results)
    # Prove this is not a vacuous pass: a mandatory publication field is checked.
    broken = Graph()
    for triple in data_graph:
        broken.add(triple)
    broken.remove((URIRef('https://example.org/skillpub/validator'), URIRef('https://schema.org/name'), None))
    _, negative_report, _ = validate(broken, shacl_graph=source_graph, inference='none', advanced=False)
    negative_checked = any(negative_report.value(r, SH.resultSeverity) == SH.Violation
                           for r in negative_report.objects(None, SH.result))
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        report.serialize(args.report, format='turtle')
    print(json.dumps({
        'checked_on': datetime.now(ZoneInfo('Australia/Melbourne')).date().isoformat(),
        'validator_sha256': hashlib.sha256(data_bytes).hexdigest(),
        'valpub_source': SOURCE, 'valpub_sha256': SOURCE_SHA256,
        'pyshacl': pyshacl.__version__, 'rdflib': rdflib.__version__,
        'inference': 'none', 'advanced': False,
        'conforms': bool(conforms), 'results': len(results),
        'severities': dict(counts), 'negative_control_rejected': negative_checked,
    }, indent=2))
    return 0 if conforms and not results and negative_checked else 1


if __name__ == '__main__':
    raise SystemExit(main())
