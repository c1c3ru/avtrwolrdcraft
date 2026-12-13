"""Catalog of the declared PWC.WorldMakerData save contract (local World Maker house/level/street data).

Reads the Cpp2IL declarations only (Assembly-CSharp/PWC/WorldMakerData/*.cs). A declaration shows field/enum
names, types, offsets and enum member values; it does not show how WorldMakerDataManager actually serializes
or validates a save (Cpp2IL strips method bodies here). Override the dump with RECON_DUMP_ROOT.

Scope note for T019 (configs/localização/saves -> "formatos de save com proveniência"): every type here is
PlayerPrefs-backed local save data for the World Maker feature (the house/level/street layout the player
picked in-app), never a value fetched from the server -- the opposite case from PWC.RemoteConfig.
`save_keys` lists the two declared PlayerPrefs key prefixes (`WorldMakerDataManager.
MAKER_HOUSE_DATA_PLAYER_PREFS_KEY_PREFIX` / `MAKER_STREET_DATA_PLAYER_PREFS_KEY_PREFIX`) the actual key is
built from (prefix + id), so later work cataloguing the save format can place this schema at the right key
without re-deriving it.
"""
import argparse
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DUMP = ROOT / 'out/cpp2il/DiffableCs/Assembly-CSharp'
WORLD_MAKER_DATA_DIR = 'PWC/WorldMakerData'
TYPE = re.compile(r'^(\t*)(?:\[[^\]]*\]\s*)*(?:public|private|protected|internal)(?: (?:abstract|sealed|static|readonly|partial))* '
                  r'(class|struct|interface|enum) ([\w`<>]+)(?: : ([^{]+))?$')
FIELD = re.compile(r'^(\t*)(?:public|private|protected|internal)((?: (?:static|readonly|const|volatile))*) '
                   r'([^;(]+?) ([\w<>`$.]+)(?: = [^;]+)?; //Field offset: (0x[0-9A-Fa-f]+)')
ENUM_VALUE = re.compile(r'^\t+([A-Za-z_]\w*) = (-?\d+),?$')
SAVE_KEY_CONST = re.compile(r'^\t*public const string (\w+) = "([^"]*)"; //Field offset')


def parse_file(path, namespace_dir):
    types, stack, save_keys = [], [], []
    for line in path.read_text(encoding='utf-8').splitlines():
        match = TYPE.match(line)
        if match:
            depth = len(match.group(1))
            while stack and stack[-1][0] >= depth:
                stack.pop()
            entry = {'name': match.group(3), 'kind': match.group(2), 'bases': (match.group(4) or '').strip(),
                     'file': f'{namespace_dir}/{path.name}', 'fields': []}
            if entry['kind'] == 'enum':
                entry['values'] = []
            types.append(entry)
            stack.append((depth, entry))
            continue
        field = FIELD.match(line)
        if field and stack and 'static' not in field.group(2) and 'const' not in field.group(2):
            depth = len(field.group(1))
            owner = [entry for d, entry in stack if d == depth - 1]
            if owner:
                owner[-1]['fields'].append({'name': field.group(4), 'type': field.group(3).strip(), 'offset': field.group(5)})
            continue
        enum_value = ENUM_VALUE.match(line)
        if enum_value and stack and stack[-1][1]['kind'] == 'enum':
            stack[-1][1]['values'].append({'name': enum_value.group(1), 'value': int(enum_value.group(2))})
            continue
        save_key = SAVE_KEY_CONST.match(line)
        if save_key:
            save_keys.append({'name': save_key.group(1), 'value': save_key.group(2)})
    return types, save_keys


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
    folder = dump / WORLD_MAKER_DATA_DIR
    types, save_keys = [], []
    if folder.is_dir():
        for path in sorted(folder.glob('*.cs')):
            file_types, file_save_keys = parse_file(path, WORLD_MAKER_DATA_DIR)
            types.extend(file_types)
            save_keys.extend(file_save_keys)
    names = [t['name'] for t in types]
    return {
        'schema_version': 1,
        'scope': 'declared types only; no save/load/validate semantics (Cpp2IL strips method bodies here)',
        'playerprefs_note': 'every type here is PlayerPrefs-backed local save data for the World Maker feature, '
                             'never a value fetched from the server',
        'counts': {
            'types': len(types),
            'fields': sum(len(t['fields']) for t in types),
            'enum_values': sum(len(t.get('values', [])) for t in types),
            'save_keys': len(save_keys),
        },
        'save_keys': save_keys,
        'types': types,
        'used_by': referencing_files(dump, names, WORLD_MAKER_DATA_DIR),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dump', type=Path, default=Path(os.environ.get('RECON_DUMP_ROOT') or DEFAULT_DUMP))
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/recon/world_maker_data_contract.json')
    args = parser.parse_args()
    if not args.dump.is_dir():
        raise SystemExit(f'dump not found: {args.dump} (set RECON_DUMP_ROOT)')
    report = build(args.dump)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(report['counts']))
