"""Catalog of the declared PWC.RemoteConfig contract (the remote-fetched config payload and its UI).

Reads the Cpp2IL declarations only (Assembly-CSharp/PWC/RemoteConfig/*.cs). A declaration shows field names,
types and offsets; it does not show how a value is produced, parsed or defaulted (Cpp2IL strips method bodies
here). Override the dump with RECON_DUMP_ROOT.

Scope note for T019 (configs/localização/saves): every field under `ConfigData` (and anything it nests, e.g.
`ZoneBuildingItem`, `PackCurrencyRefundable`) is a value the client receives from `PWCRemoteConfigManager`'s
cloud response (`CloudResponse`), not a local default. In particular `PackCurrencyRefundable.price` and any
price-like field here must never be read as the item's real/original price from a local catalog.
"""
import argparse
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DUMP = ROOT / 'out/cpp2il/DiffableCs/Assembly-CSharp'
REMOTE_CONFIG_DIR = 'PWC/RemoteConfig'
REMOTE_SOURCED_TYPES = ('ConfigData', 'ZoneBuildingItem', 'PackCurrencyRefundable', 'CloudResponse')
TYPE = re.compile(r'^(\t*)(?:\[[^\]]*\]\s*)*(?:public|private|protected|internal)(?: (?:abstract|sealed|static|readonly|partial))* '
                  r'(class|struct|interface|enum) ([\w`<>]+)(?: : ([^{]+))?$')
FIELD = re.compile(r'^(\t*)(?:public|private|protected|internal)((?: (?:static|readonly|const|volatile))*) '
                   r'([^;(]+?) ([\w<>`$.]+)(?: = [^;]+)?; //Field offset: (0x[0-9A-Fa-f]+)')


def parse_file(path, namespace_dir):
    types, stack = [], []
    for line in path.read_text(encoding='utf-8').splitlines():
        match = TYPE.match(line)
        if match:
            depth = len(match.group(1))
            while stack and stack[-1][0] >= depth:
                stack.pop()
            entry = {'name': match.group(3), 'kind': match.group(2), 'bases': (match.group(4) or '').strip(),
                     'file': f'{namespace_dir}/{path.name}', 'fields': []}
            types.append(entry)
            stack.append((depth, entry))
            continue
        field = FIELD.match(line)
        if field and stack and 'static' not in field.group(2) and 'const' not in field.group(2):
            depth = len(field.group(1))
            owner = [entry for d, entry in stack if d == depth - 1]
            if owner:
                owner[-1]['fields'].append({'name': field.group(4), 'type': field.group(3).strip(), 'offset': field.group(5)})
    return types


def build(dump):
    folder = dump / REMOTE_CONFIG_DIR
    types = []
    if folder.is_dir():
        for path in sorted(folder.glob('*.cs')):
            types.extend(parse_file(path, REMOTE_CONFIG_DIR))
    by_name = {t['name']: t for t in types}
    remote_sourced = [name for name in REMOTE_SOURCED_TYPES if name in by_name]
    return {
        'schema_version': 1,
        'scope': 'declared types only; no fetch/parse/default semantics (Cpp2IL strips method bodies here)',
        'remote_sourced_note': 'every field below marked remote_sourced comes from the cloud response, '
                                'never from a local default or the static store catalog',
        'counts': {'types': len(types), 'fields': sum(len(t['fields']) for t in types)},
        'remote_sourced_types': remote_sourced,
        'types': types,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dump', type=Path, default=Path(os.environ.get('RECON_DUMP_ROOT') or DEFAULT_DUMP))
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/recon/remote_config_contract.json')
    args = parser.parse_args()
    if not args.dump.is_dir():
        raise SystemExit(f'dump not found: {args.dump} (set RECON_DUMP_ROOT)')
    report = build(args.dump)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(report['counts']))
