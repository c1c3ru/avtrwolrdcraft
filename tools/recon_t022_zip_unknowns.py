#!/usr/bin/env python3
"""T022/UNKNOWN/ZIP-123: triage of the 123 `unknown` ZIP entries of the T013
inventory for executable code (#187).

Each of the 123 entries is opened and read by its structure, never by the
external ZIP signature alone, and gets one verdict:

- `no_code`: the whole entry parses as a known non-executable format
  (text, JSON, Android binary XML, protobuf, SQLite, PKCS#7, IL2CPP managed
  resources, a Unity serialized file, FSB5 audio banks, an MP4 file...), with
  the structural evidence that proves it;
- `unknown`: the entry does not parse as such a format; it gets its own record
  with what was seen (header, entropy, repeated headers).

The two UnityFS archives (data.unity3d and datapack.unity3d) are listed member
by member from their directory (blocks info). No bundle content is read or
interpreted.
"""
import argparse
import collections
import hashlib
import io
import json
import lzma
import math
from pathlib import Path
import re
import sqlite3
import struct
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/UNKNOWN/ZIP-123"
MEMBERS = "reports/recon/t013_apk_members_full.json"
APKS = {
    "base.apk": (28991662, "c7edf76ff14254ecab9dc4162962f5d49d8e13be6e2e74e38f7d992f8c77ca07"),
    "split_config.arm64_v8a.apk": (28984016, "5c304f889fe02d6544071d5504a275be66c4235ff839b53022a746651cdc71d5"),
    "split_UnityDataAssetPack.apk": (1537516203, "66fd0e2732064ddfeaf2d4f596b8f25d81376a703e7b5878c2d9585c5e3ec792"),
}
UNITYFS = [("base.apk", "assets/bin/Data/data.unity3d"),
           ("split_UnityDataAssetPack.apk", "assets/bin/Data/datapack.unity3d")]
MUST_INCLUDE = ["META-INF/com.android.games.engine.build_fingerprint", "assets/bin/Data/boot.config"]
EXPECTED = {"unknown_entries": 123, "unknown_bytes": 212009370, "unityfs_listed": 2}
EXEC_MAGIC = {b"\x7fELF": "ELF", b"dex\n": "DEX", b"MZ": "PE", b"\xcf\xfa\xed\xfe": "Mach-O", b"\xca\xfe\xba\xbe": "Mach-O/class"}


class NotThisFormat(ValueError):
    pass


def entropy(data):
    if not data:
        return 0.0
    c = collections.Counter(data)
    n = len(data)
    return round(-sum(v / n * math.log2(v / n) for v in c.values()), 3)


def exec_magic(data):
    for magic, name in EXEC_MAGIC.items():
        if data.startswith(magic):
            return name
    return None


# ------------------------------------------------------------ text formats
def text(data):
    try:
        s = data.decode("utf-8")
    except UnicodeDecodeError as e:
        raise NotThisFormat("não é UTF-8") from e
    if any(ord(ch) < 9 or 13 < ord(ch) < 32 for ch in s):
        raise NotThisFormat("caracteres de controle")
    return s


def key_value(data):
    s = text(data)
    lines = [ln for ln in s.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    bad = [ln for ln in lines if "=" not in ln]
    if not lines or bad:
        raise NotThisFormat("linhas fora do formato chave=valor")
    return {"format": "text_key_value", "lines": len(lines), "keys": sorted(ln.split("=", 1)[0].strip() for ln in lines)}


def version_text(data):
    s = text(data).strip()
    if not re.fullmatch(r"[0-9][0-9A-Za-z.+\-#]*", s):
        raise NotThisFormat("não é uma versão")
    return {"format": "text_version", "value": s}


def plain_text(data):
    s = text(data).strip()
    return {"format": "text_single_line" if "\n" not in s else "text", "lines": len(s.splitlines()),
            "characters": len(s)}


def uuid_text(data):
    s = text(data).strip()
    if not re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", s):
        raise NotThisFormat("não é um UUID")
    return {"format": "text_uuid"}


def json_doc(data):
    try:
        doc = json.loads(text(data))
    except json.JSONDecodeError as e:
        raise NotThisFormat("JSON inválido") from e
    keys = sorted(doc) if isinstance(doc, dict) else None
    return {"format": "json", "top_level": type(doc).__name__, **({"keys": keys} if keys else {})}


def jar_manifest(data):
    s = text(data)
    first = s.split(":", 1)[0]
    if first not in ("Manifest-Version", "Signature-Version"):
        raise NotThisFormat("não começa com Manifest-Version/Signature-Version")
    return {"format": "jar_manifest" if first == "Manifest-Version" else "jar_signature_file",
            "name_entries": len(re.findall(r"^Name: ", s, re.M))}


# ----------------------------------------------------------- binary formats
SIGNED_DATA = bytes.fromhex("06092a864886f70d010702")


def der_length(data, p):
    n = data[p]
    if n < 0x80:
        return n, p + 1
    k = n & 0x7F
    return int.from_bytes(data[p + 1:p + 1 + k], "big"), p + 1 + k


def pkcs7(data):
    if data[0] != 0x30:
        raise NotThisFormat("não é SEQUENCE DER")
    length, p = der_length(data, 1)
    if p + length != len(data):
        raise NotThisFormat("tamanho DER não cobre o arquivo")
    if data[p:p + len(SIGNED_DATA)] != SIGNED_DATA:
        raise NotThisFormat("sem OID signedData")
    return {"format": "pkcs7_signed_data", "der_length_covers_file": True}


def digest_32(data):
    if len(data) != 32:
        raise NotThisFormat("não tem 32 bytes")
    return {"format": "raw_32_bytes", "note": "tamanho de um SHA-256; sem cabeçalho nem estrutura"}


def axml(data):
    kind, header, size = struct.unpack_from("<HHI", data, 0)
    if kind != 0x0003 or header != 8 or size != len(data):
        raise NotThisFormat("cabeçalho de XML binário Android não cobre o arquivo")
    p, chunks = 8, collections.Counter()
    while p < len(data):
        t, h, s = struct.unpack_from("<HHI", data, p)
        if s < h or p + s > len(data):
            raise NotThisFormat("bloco fora do arquivo")
        chunks[hex(t)] += 1
        p += s
    return {"format": "android_binary_xml", "chunks": dict(sorted(chunks.items()))}


def varint(data, p):
    v, shift = 0, 0
    while True:
        if p >= len(data) or shift > 63:
            raise NotThisFormat("varint fora do arquivo")
        b = data[p]
        v |= (b & 0x7F) << shift
        p += 1
        if not b & 0x80:
            return v, p
        shift += 7


def protobuf_fields(data, p=0, end=None):
    end = len(data) if end is None else end
    fields = collections.Counter()
    while p < end:
        key, p = varint(data, p)
        field, wire = key >> 3, key & 7
        if field == 0:
            raise NotThisFormat("campo 0")
        if wire == 0:
            _, p = varint(data, p)
        elif wire == 1:
            p += 8
        elif wire == 2:
            n, p = varint(data, p)
            p += n
        elif wire == 5:
            p += 4
        else:
            raise NotThisFormat(f"tipo de fio {wire}")
        if p > end:
            raise NotThisFormat("campo passa do fim")
        fields[field] += 1
    return fields


def protobuf(data):
    fields = protobuf_fields(data)
    return {"format": "protobuf", "top_level_fields": len(fields), "records": sum(fields.values())}


def kotlin_builtins(data):
    n = struct.unpack_from(">I", data, 0)[0]
    if not 0 < n < 8:
        raise NotThisFormat("prefixo de versão inválido")
    version = struct.unpack_from(f">{n}I", data, 4)
    fields = protobuf_fields(data, 4 + 4 * n)
    return {"format": "kotlin_builtins_protobuf", "binary_version": ".".join(map(str, version)),
            "top_level_fields": len(fields)}


def sqlite(data):
    if not data.startswith(b"SQLite format 3\0"):
        raise NotThisFormat("sem cabeçalho SQLite")
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        f.write(data)
        f.flush()
        con = sqlite3.connect(f"file:{f.name}?mode=ro", uri=True)
        try:
            check = con.execute("PRAGMA integrity_check").fetchone()[0]
            rows = con.execute("SELECT type, name FROM sqlite_master ORDER BY name").fetchall()
            tables = {}
            for kind, name in rows:
                if kind == "table":
                    cols = [c[1] for c in con.execute(f'PRAGMA table_info("{name}")')]
                    count = con.execute(f'SELECT count(*) FROM "{name}"').fetchone()[0]
                    tables[name] = {"columns": cols, "rows": count}
            objects = collections.Counter(kind for kind, _ in rows)
        finally:
            con.close()
    return {"format": "sqlite3", "integrity_check": check, "tables": tables, "schema_objects": dict(objects)}


def il2cpp_resources(data):
    header, count = struct.unpack_from("<II", data, 0)
    p, names, sizes = 8, [], []
    for _ in range(count):
        size, n = struct.unpack_from("<II", data, p)
        names.append(data[p + 8:p + 8 + n].decode("utf-8"))
        sizes.append(size)
        p += 8 + n
    if p != header + 4 or header + 4 + sum(sizes) != len(data):
        raise NotThisFormat("cabeçalho de recursos gerenciados não cobre o arquivo")
    q, magic = header + 4, []
    for size in sizes:
        m = exec_magic(data[q:q + 4])
        if m:
            magic.append(m)
        q += size
    if magic:
        raise NotThisFormat(f"recurso com magia executável {magic}")
    return {"format": "il2cpp_managed_resources", "resources": names, "resource_bytes": sizes}


def unity_serialized(data):
    _, _, version, _ = struct.unpack_from(">IIII", data, 0)
    if version < 22:
        raise NotThisFormat("versão de arquivo serializado não suportada")
    big = data[16]
    meta_size, file_size, data_offset, _ = struct.unpack_from(">IQQQ", data, 20)
    if file_size != len(data) or data_offset > len(data):
        raise NotThisFormat("tamanho declarado diferente do arquivo")
    e = ">" if big else "<"
    p = 48
    end = data.index(b"\0", p)
    unity = data[p:end].decode()
    p = end + 1
    platform = struct.unpack_from(e + "i", data, p)[0]
    type_tree = data[p + 4]
    if type_tree:
        raise NotThisFormat("árvore de tipos ligada (não suportada)")
    types = struct.unpack_from(e + "i", data, p + 5)[0]
    p += 9
    class_ids = []
    for _ in range(types):
        cid = struct.unpack_from(e + "i", data, p)[0]
        p += 4 + 1 + 2 + (16 if cid == 114 else 0) + 16
        class_ids.append(cid)
    objects = struct.unpack_from(e + "i", data, p)[0]
    p += 4
    per_class = collections.Counter()
    for _ in range(objects):
        p = (p + 3) & ~3
        _, start, size, type_index = struct.unpack_from(e + "qqIi", data, p)
        p += 24
        if data_offset + start + size > len(data):
            raise NotThisFormat("objeto fora do arquivo")
        per_class[class_ids[type_index]] += 1
    return {"format": "unity_serialized_file", "serialized_version": version, "unity_version": unity,
            "target_platform": platform, "objects": objects,
            "objects_by_class_id": {str(k): v for k, v in sorted(per_class.items())},
            "note": "objetos de asset; a classe 48 (Shader) guarda programas de GPU, não código de CPU; a classe 115 "
                    "(MonoScript) só nomeia um script, sem bytecode"}


def fsb5_banks(data):
    p, banks, samples = 0, 0, 0
    while p < len(data):
        if data[p:p + 4] != b"FSB5":
            raise NotThisFormat(f"byte {p} não começa um banco FSB5")
        version, n, shdr, names, size, _ = struct.unpack_from("<6I", data, p + 4)
        p += (60 if version == 1 else 64) + shdr + names + size
        banks += 1
        samples += n
    if p != len(data):
        raise NotThisFormat("o último banco passa do fim")
    return {"format": "fsb5_audio_banks", "banks": banks, "samples": samples, "banks_cover_file": True}


def mp4(data):
    p, boxes, files = 0, [], 0
    while p < len(data):
        size, kind = struct.unpack_from(">I4s", data, p)
        if size == 1:
            size = struct.unpack_from(">Q", data, p + 8)[0]
        if size < 8:
            raise NotThisFormat("caixa MP4 inválida")
        files += kind == b"ftyp"
        boxes.append(kind.decode("latin-1"))
        p += size
    if p != len(data) or not files:
        raise NotThisFormat("as caixas MP4 não cobrem o arquivo")
    return {"format": "mp4", "files": files, "top_level_boxes": boxes}


def iap_blob(data):
    """The 20 obfuscated assets: header only; content not readable."""
    if not data.startswith(b"\0IAP"):
        raise NotThisFormat("sem cabeçalho \\0IAP")
    return None


# -------------------------------------------------------------- dispatcher
def inspectors(path, data):
    name = path.rsplit("/", 1)[-1]
    if path.endswith(".properties"):
        return [key_value]
    if path.startswith("META-INF/") and path.endswith(".version"):
        return [version_text]
    if path == "META-INF/com.android.games.engine.build_fingerprint":
        return [plain_text]
    if path.endswith("boot.config"):
        return [key_value]
    if name == "unity_app_guid":
        return [uuid_text]
    if path.endswith(".json"):
        return [json_doc]
    if name in ("MANIFEST.MF",) or path.endswith(".SF"):
        return [jar_manifest]
    if path.endswith(".RSA"):
        return [pkcs7]
    if name == "stamp-cert-sha256":
        return [digest_32]
    if path.startswith("res/") and path.endswith(".xml"):
        return [axml]
    if path.startswith("res/raw/"):
        return [protobuf]
    if path.endswith(".kotlin_builtins"):
        return [kotlin_builtins]
    if path.endswith(".db"):
        return [sqlite]
    if path.endswith("-resources.dat"):
        return [il2cpp_resources]
    if name == "unity default resources":
        return [unity_serialized]
    if path.endswith(".resource"):
        return [fsb5_banks, mp4]
    if data.startswith(b"\0IAP"):
        return [iap_blob]
    return []


def triage(apk, member, data):
    row = {"apk": apk, "index": member["index"], "path": member["path"], "bytes": len(data),
           "sha256": member["sha256"], "first_bytes": data[:16].hex(), "entropy": entropy(data[:1 << 20])}
    if len(data) != member["bytes"] or hashlib.sha256(data).hexdigest() != member["sha256"]:
        raise SystemExit(f"{apk}:{member['path']}: differs from the T013 inventory")
    magic = exec_magic(data)
    tried = []
    for inspect in inspectors(member["path"], data):
        try:
            evidence = inspect(data)
        except (NotThisFormat, struct.error, IndexError, UnicodeDecodeError) as e:
            tried.append(f"{inspect.__name__}: {e}")
            continue
        if evidence is None:
            break
        if magic:
            tried.append(f"{inspect.__name__}: magia executável {magic}")
            break
        return {**row, "verdict": "no_code", "evidence": evidence}
    return {**row, "verdict": "unknown", "reason": unknown_reason(member["path"], data, tried),
            **({"tried": tried} if tried else {})}


def unknown_reason(path, data, tried):
    if data.startswith(b"\0IAP"):
        version = struct.unpack_from("<I", data, 4)[0]
        return (f"cabeçalho \\0IAP versão {version} seguido de bytes de entropia alta; nenhum formato legível. "
                "Candidato a conteúdo cifrado ou código empacotado; não aberto")
    return "nenhum formato conhecido cobre o arquivo"


# ----------------------------------------------------------------- UnityFS
def lz4_block(src, size):
    out = bytearray()
    p = 0
    while p < len(src):
        token = src[p]
        p += 1
        n = token >> 4
        if n == 15:
            while True:
                b = src[p]
                p += 1
                n += b
                if b != 255:
                    break
        out += src[p:p + n]
        p += n
        if p >= len(src):
            break
        offset = src[p] | src[p + 1] << 8
        p += 2
        m = token & 15
        if m == 15:
            while True:
                b = src[p]
                p += 1
                m += b
                if b != 255:
                    break
        m += 4
        start = len(out) - offset
        for k in range(m):
            out.append(out[start + k])
    if len(out) != size:
        raise ValueError("LZ4: tamanho diferente do declarado")
    return bytes(out)


def decompress(kind, data, size):
    if kind == 0:
        return data
    if kind == 1:
        props, dict_size = data[0], struct.unpack_from("<I", data, 1)[0]
        filters = [{"id": lzma.FILTER_LZMA1, "dict_size": dict_size, "lc": props % 9,
                    "lp": props // 9 % 5, "pb": props // 45}]
        return lzma.LZMADecompressor(lzma.FORMAT_RAW, filters=filters).decompress(data[5:])[:size]
    if kind in (2, 3):
        return lz4_block(data, size)
    raise ValueError(f"compressão {kind}")


def unityfs_directory(f):
    head = f.read(512)
    if not head.startswith(b"UnityFS\0"):
        raise ValueError("sem assinatura UnityFS")
    p = 8
    fmt = struct.unpack_from(">I", head, p)[0]
    p += 4
    strings = []
    for _ in range(2):
        end = head.index(b"\0", p)
        strings.append(head[p:end].decode())
        p = end + 1
    size, csize, usize, flags = struct.unpack_from(">QIII", head, p)
    p += 20
    if fmt >= 7:
        p = (p + 15) & ~15
    if flags & 0x80:
        raise ValueError("blocks info no fim do arquivo (não suportado)")
    f.seek(p)
    info = decompress(flags & 0x3F, f.read(csize), usize)
    q = 16
    blocks = struct.unpack_from(">I", info, q)[0]
    q += 4
    block_rows = []
    for _ in range(blocks):
        u, c, bflags = struct.unpack_from(">IIH", info, q)
        block_rows.append((u, c, bflags))
        q += 10
    nodes = struct.unpack_from(">I", info, q)[0]
    q += 4
    members = []
    for _ in range(nodes):
        offset, length, nflags = struct.unpack_from(">qqI", info, q)
        q += 20
        end = info.index(b"\0", q)
        members.append({"path": info[q:end].decode(), "offset": offset, "size": length, "flags": nflags})
        q = end + 1
    header = {"format_version": fmt, "unity_player": strings[0], "unity_version": strings[1], "bundle_bytes": size,
              "flags": flags, "compression": flags & 0x3F, "blocks": blocks,
              "uncompressed_bytes": sum(u for u, _, _ in block_rows),
              "compressed_bytes": sum(c for _, c, _ in block_rows),
              "block_compressions": dict(collections.Counter(b & 0x3F for _, _, b in block_rows))}
    return header, members


# -------------------------------------------------------------------- run
def load_inventory(root):
    inv = json.loads((root / MEMBERS).read_text(encoding="utf-8"))
    return [(a["name"], m) for a in inv["apks"] for m in a["members"] if m["kind"] == "unknown"]


def open_apks(root):
    out = {}
    for name, (size, digest) in APKS.items():
        path = root / "apk" / name
        if path.stat().st_size != size or base.sha256(path) != digest:
            raise SystemExit(f"{name}: size or hash differs from T001 (fetch it with git lfs pull)")
        out[name] = zipfile.ZipFile(path)
    return out


def build(root):
    zips = open_apks(root)
    rows = [triage(apk, m, zips[apk].read(m["path"])) for apk, m in load_inventory(root)]
    unityfs = []
    for apk, path in UNITYFS:
        with zips[apk].open(path) as raw:
            f = io.BufferedReader(raw, 1 << 20) if zips[apk].getinfo(path).compress_type else raw
            header, members = unityfs_directory(f)
        unityfs.append({"apk": apk, "path": path, **header, "members": members})
    return rows, unityfs


def summarize(rows, unityfs):
    by_verdict = collections.Counter(r["verdict"] for r in rows)
    bytes_by_verdict = collections.Counter()
    for r in rows:
        bytes_by_verdict[r["verdict"]] += r["bytes"]
    formats = collections.Counter(r["evidence"]["format"] for r in rows if r["verdict"] == "no_code")
    counts = {"unknown_entries": len(rows), "unknown_bytes": sum(r["bytes"] for r in rows),
              "unityfs_listed": len(unityfs), "no_code": by_verdict["no_code"], "unknown": by_verdict["unknown"]}
    paths = {r["path"] for r in rows}
    checks = {"counts_equal_proposal": {k: [counts[k], v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts[k] == v for k, v in EXPECTED.items()),
              "entries_reconciled": by_verdict["no_code"] + by_verdict["unknown"] == len(rows),
              "bytes_reconciled": sum(bytes_by_verdict.values()) == EXPECTED["unknown_bytes"],
              "must_include_present": {p: p in paths for p in MUST_INCLUDE},
              "no_code_never_by_signature_only": all("format" in r.get("evidence", {}) for r in rows
                                                     if r["verdict"] == "no_code"),
              "unityfs_members_inside_bundle": all(m["offset"] + m["size"] <= u["uncompressed_bytes"]
                                                   for u in unityfs for m in u["members"])}
    return counts, dict(bytes_by_verdict), dict(sorted(formats.items())), checks


FORMAT_LABELS = {
    "android_binary_xml": "XML binário Android", "fsb5_audio_banks": "bancos de áudio FSB5",
    "il2cpp_managed_resources": "recursos gerenciados do IL2CPP", "jar_manifest": "manifesto JAR",
    "jar_signature_file": "arquivo de assinatura JAR", "json": "JSON", "kotlin_builtins_protobuf":
    "metadados Kotlin (protobuf)", "mp4": "vídeo MP4", "pkcs7_signed_data": "assinatura PKCS#7",
    "protobuf": "protobuf", "raw_32_bytes": "32 bytes sem estrutura (resumo)", "sqlite3": "SQLite",
    "text_key_value": "texto chave=valor", "text_single_line": "texto de uma linha", "text": "texto",
    "text_uuid": "UUID em texto", "text_version": "versão em texto", "unity_serialized_file":
    "arquivo serializado Unity"}


def notes(result):
    c, k = result["counts"], result["checks"]
    lines = ["# T022/UNKNOWN/ZIP-123: as 123 entradas `unknown` do T013, triadas (#187)", "",
             "Cada entrada foi aberta e lida pela estrutura do conteúdo (`tools/recon_t022_zip_unknowns.py`), "
             "nunca só pela assinatura externa do ZIP.", "",
             "## Contagens da proposta", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", f"Sem código: **{c['no_code']}**; unknown: **{c['unknown']}**; soma = {c['unknown_entries']}. "
              f"Bytes: {result['bytes_by_verdict']}.", "", "## Sem código, por formato", "",
              "| Formato | Entradas |", "|---|---:|"]
    for fmt, n in result["no_code_by_format"].items():
        lines.append(f"| {FORMAT_LABELS.get(fmt, fmt)} (`{fmt}`) | {n} |")
    lines += ["", "## UnityFS", "", "| Arquivo | Versão Unity | Blocos | Membros |", "|---|---|---:|---:|"]
    for u in result["unityfs"]:
        lines.append(f"| {u['path']} | {u['unity_version']} | {u['blocks']} | {u['members']} |")
    lines += ["", "## Limites", "",
              "Não certifica o conteúdo semântico de nenhum bundle ou asset, execução Unity/Android, o aceite do "
              "T013 nem o pai T022. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão "
              "independente.", ""]
    return "\n".join(lines)


def files(root):
    rows, unityfs = build(root)
    counts, bytes_by_verdict, formats, checks = summarize(rows, unityfs)
    triage_text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n"
                          for r in rows)
    member_text = "".join(json.dumps({"apk": u["apk"], "bundle": u["path"], **m}, sort_keys=True,
                                     separators=(",", ":"), ensure_ascii=False) + "\n"
                          for u in unityfs for m in u["members"])
    result = {"schema_version": 1, "task": "T022/UNKNOWN/ZIP-123", "counts": counts,
              "bytes_by_verdict": bytes_by_verdict, "no_code_by_format": formats, "checks": checks,
              "unityfs": [{**{k: v for k, v in u.items() if k != "members"}, "members": len(u["members"])}
                          for u in unityfs],
              "deliverables": {
                  "triage.jsonl": {"rows": len(rows), "sha256": hashlib.sha256(triage_text.encode()).hexdigest()},
                  "unityfs_members.jsonl": {"rows": sum(len(u["members"]) for u in unityfs),
                                            "sha256": hashlib.sha256(member_text.encode()).hexdigest()}},
              "inputs": {MEMBERS: base.sha256(root / MEMBERS), **{f"apk/{n}": v[1] for n, v in APKS.items()}},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    out = root / OUT
    return {out / "triage.jsonl": triage_text, out / "unityfs_members.jsonl": member_text,
            out / "result_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_187.md": notes(result)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    out = files(args.root)
    if args.check:
        stale = [str(p) for p, t in out.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in out.items():
        p.write_text(t, encoding="utf-8")
    r = json.loads(out[args.root / OUT / "result_187.json"])
    print(json.dumps({k: r[k] for k in ("counts", "bytes_by_verdict", "no_code_by_format", "checks", "unityfs")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
