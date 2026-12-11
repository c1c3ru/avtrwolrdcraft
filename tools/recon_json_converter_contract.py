"""Catalog of the declared PWC.Json wire-shape converters (Color/Color32/Vector2 <-> JSON).

Reads the Cpp2IL declarations only (Assembly-CSharp/PWC/Json/*.cs). A declaration shows field names,
types and offsets; it does not show how ReadJson/WriteJson actually walk the JSON tree (Cpp2IL strips
method bodies here). Override the dump with RECON_DUMP_ROOT.

Scope note for T019 (configs/localização/saves -> "contratos de serialização"): PJColor/PJColor32/PJVector2
are the plain-field JSON wire shape Newtonsoft serializes instead of Unity's native Color/Color32/Vector2
structs (which Newtonsoft can't walk on its own); PJColorJsonConverter/PJVector2JsonConverter are the
converters that bridge one to the other. `used_by` lists every other declared type anywhere in the dump
that references one of these five types by name, so the contract isn't read as dead code.
"""
import argparse
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DUMP = ROOT / 'out/cpp2il/DiffableCs/Assembly-CSharp'
JSON_DIR = 'PWC/Json'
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


def referencing_files(dump, names, exclude_dir):
    """Every .cs file outside exclude_dir whose text mentions one of names as a whole word."""
    pattern = re.compile(r'\b(?:' + '|'.join(re.escape(n) for n in names) + r')\b')
    found = []
    for path in sorted(dump.rglob('*.cs')):
        relative = path.relative_to(dump).as_posix()
        if relative.startswith(exclude_dir + '/'):
            continue
        if pattern.search(path.read_text(encoding='utf-8')):
            found.append(relative)
    return found


def build(dump):
    folder = dump / JSON_DIR
    types = []
    if folder.is_dir():
        for path in sorted(folder.glob('*.cs')):
            types.extend(parse_file(path, JSON_DIR))
    names = [t['name'] for t in types]
    return {
        'schema_version': 1,
        'scope': 'declared types only; no ReadJson/WriteJson tree-walk semantics (Cpp2IL strips method bodies here)',
        'counts': {'types': len(types), 'fields': sum(len(t['fields']) for t in types)},
        'types': types,
        'used_by': referencing_files(dump, names, JSON_DIR),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dump', type=Path, default=Path(os.environ.get('RECON_DUMP_ROOT') or DEFAULT_DUMP))
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/recon/json_converter_contract.json')
    args = parser.parse_args()
    if not args.dump.is_dir():
        raise SystemExit(f'dump not found: {args.dump} (set RECON_DUMP_ROOT)')
    report = build(args.dump)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(report['counts']))
