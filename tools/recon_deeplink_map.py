#!/usr/bin/env python3
"""Le o dicionario `PazuCore.DeepLink.DeepLinkManager._mapLinkToLevel` (SerializableDictionaryBase<string, LevelType>) direto dos bytes do objeto.

O TypeTreeGenerator falha com campos SerializableDictionary (T020: `typetreegeneratorapi_nullref_*`), entao a leitura e manual. Layout inferido dos bytes e VALIDADO:
cabecalho de MonoBehaviour (32 bytes com m_Name vazio) + 3 ints zero + lista de strings (chaves) + lista de strings (as mesmas chaves) + int[] (valores LevelType).
A validacao e o consumo exato: o objeto inteiro (byte_size) tem de ser lido sem sobra nem falta, e todo valor tem de existir no enum LevelType.

uso: tools/venv/bin/python tools/recon_deeplink_map.py --file out/device/dp/ser/sharedassets1.assets --path-id 265 --out reports/recon/deeplink_map_1.230.json
"""
import argparse, json, re, struct
from pathlib import Path
import UnityPy

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file", type=Path, required=True)
    ap.add_argument("--path-id", type=int, required=True)
    ap.add_argument("--enum", type=Path, default=ROOT / "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Game/LevelType.cs")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    env = UnityPy.load(str(a.file))
    raw = next(o for o in env.objects if o.path_id == a.path_id).get_raw_data()
    enum = {int(m.group(2)): m.group(1) for m in re.finditer(r"^\s*([A-Za-z0-9_]+) = (-?\d+),", a.enum.read_text(), re.M)}

    def rd_str(p):
        n = struct.unpack_from("<i", raw, p)[0]
        return raw[p + 4:p + 4 + n].decode("utf-8"), (p + 4 + n + 3) & ~3

    def rd_list(p):
        n = struct.unpack_from("<i", raw, p)[0]
        p += 4
        out = []
        for _ in range(n):
            s, p = rd_str(p)
            out.append(s)
        return out, p

    if struct.unpack_from("<i", raw, 28)[0] != 0:
        raise SystemExit("m_Name nao vazio: layout do cabecalho diferente do esperado")
    p = 32
    zeros = struct.unpack_from("<3i", raw, p)
    p += 12
    keys_a, p = rd_list(p)
    keys_b, p = rd_list(p)
    n = struct.unpack_from("<i", raw, p)[0]
    p += 4
    values = list(struct.unpack_from("<%di" % n, raw, p))
    p += 4 * n
    problems = []
    if p != len(raw):
        problems.append("consumo %d de %d bytes" % (p, len(raw)))
    if keys_a != keys_b:
        problems.append("as duas listas de chaves diferem")
    if not (len(keys_a) == len(values)):
        problems.append("chaves e valores com tamanhos diferentes")
    bad = sorted({v for v in values if v not in enum})
    if bad:
        problems.append("valores fora do enum LevelType: %s" % bad)
    if problems:
        raise SystemExit("validacao falhou: " + "; ".join(problems))
    result = {"source": {"file": a.file.name, "path_id": a.path_id, "byte_size": len(raw)}, "header_ints": list(zeros), "count": len(values),
              "links": [{"link": k, "levelType": v, "levelTypeName": enum[v]} for k, v in zip(keys_a, values)]}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print("ok: %d links, %d de %d bytes consumidos -> %s" % (len(values), p, len(raw), a.out))


if __name__ == "__main__":
    main()
