#!/usr/bin/env python3
"""Recupera, dos BYTES de libil2cpp.so (build 1.230), o que cada handler CA "hardcoded"
(`LevelCA*DropAreaHandler`, família sem registro no CACatalog) devolve em:
  - GetFolderName()  -> literal de string (pasta de animação)
  - GetSpineType()   -> constante inteira (enum PWC.AvatarSpine.SpineType)
  - .ctor            -> lista de LevelCAConfig(name, ..., folderNameOverride, isNameFullAnimationName)
                        que vira o `_configs` devolvido por GetAnimations()

Sem Ghidra/Hopper (OOM nesta máquina): capstone, só os poucos métodos de cada classe.

Formas aceitas (qualquer outra = recusa, não palpite):
  GetFolderName: corpo que só carrega UM slot GOT de string literal (o par `ldr x0, slot; bl
    il2cpp init de metadata 0x1b886e8` é aquecimento do slot), termina em `ldr x0, [xS]; ...; ret`
    com xS = esse slot, e não chama mais nada.
  GetSpineType:  exatamente `mov w0, #N; ret`.
  .ctor:         emulação linear de registradores: cada `bl LevelCAConfig..ctor` lê x1 (name),
    w2 (repetitions), x4 (folderNameOverride), w5 (isNameFullAnimationName) dos valores rastreados.
    Se algum desses argumentos não for rastreável (veio de memória/cálculo), a config é marcada
    `opaque` e a classe não é promovida.

Herança: método ausente na classe é procurado no pai declarado em out/cpp2il/DiffableCs (ex.
LevelCADogInABoxDropAreaHandler herda GetFolderName de LevelCAPetInABoxDropAreaHandler).

uso:
  <venv-com-capstone>/bin/python tools/recon_ca_droparea_bytes.py --data <dir com libil2cpp.so,
      global-metadata.dat, assembly_csharp_methods.jsonl> [--out out/recon/ca_dropareas/bytes_evidence.json]
      Classe1 Classe2 ...   (sem classes: DEFAULT_CLASSES + INFERRED_CLASSES, ver LOOP_STATE)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import recon_il2cpp as r  # noqa: E402

DEFAULT_DATA = ROOT / "out" / "recon" / "il2cpp"
DEFAULT_OUT = ROOT / "out" / "recon" / "ca_dropareas" / "bytes_evidence.json"
CPP2IL = ROOT / "out" / "cpp2il" / "DiffableCs" / "Assembly-CSharp"
INIT_METADATA = 0x1B886E8          # il2cpp_codegen_initialize_runtime_metadata (só aquece o slot)
KIND_STRING = 5
GETTER_CAP = 0x100
CTOR_CAP = 0x2000
CALLER_SAVED = [f"x{i}" for i in range(19)]

# Os 38 handlers CA de DropArea dos 58 interiores sem match exato de pasta por nome (2026-12-01):
# 28 sem candidato nenhum + 10 com candidato só relaxando (ver LOOP_STATE.md).
DEFAULT_CLASSES = [f"LevelCA{n}DropAreaHandler" for n in (
    "BabyStorller BalletMat Barre BigAquarium BrouchureStand BusStation CEOOffice "
    "CashierWithoutAMachine CatPuddle CatScratchTower CatTower CypherCircle DJTable DanceMat "
    "DogInABox DogPuddle Fountain FreeStyleCrowd HandSanitizer HipHopBarre KawaiiBear "
    "KawaiiShopBrandPhotoBooth PetInABox PlayFountain PlayFountainToddler Podium PointUpTalking "
    "ProjectorScreen SandBoxToddler SchoolEntrance ShoeShopBrandPhotoBooth ShoesMirror "
    "SittingToddlerMirror SleepingToddler StandingToddlerMirror ToddlerKidsRider WrenchCafting "
    "YogaBouncingChair").split()]
# Os 19 que já estavam em "inferredFolders" (casamento de nome): também lidos dos bytes, pra conferir o
# palpite - 5 deles estavam errados (ex. YogaMat -> Yoga_Exercises no adulto, não Yoga_Mat do cachorro).
INFERRED_CLASSES = [f"LevelCA{n}DropAreaHandler" for n in (
    "Aquarium Audience BabyCarrier BallPit Barista Cashier DanceFloor DrinkingFountain "
    "ExaminationTable GuestBook MetalDetector Mirror Rug ShopDisplay Sink Springboard "
    "WaterPuddle WeightHeightMeasure YogaMat").split()]


class Refused(ValueError):
    """O corpo do método não tem a forma provada; nada é inferido."""


class Binary:
    def __init__(self, elf_bytes, meta_bytes, rows):
        from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
        self.elf = r.Elf(elf_bytes)
        self.meta = r.Metadata(meta_bytes)
        self.lt, _ = struct.unpack_from("<II", self.meta.data, 8)
        self.so, _ = struct.unpack_from("<II", self.meta.data, 16)
        self.methods: dict[str, dict[str, int]] = {}
        self.names: dict[int, str] = {}
        self.config_ctor = None
        for x in rows:
            if not x.get("vaddr"):
                continue
            va = int(x["vaddr"], 16)
            cls = x["declaring_type"].split(".")[-1]
            self.methods.setdefault(cls, {}).setdefault(x["name"], va)
            self.names.setdefault(va, cls + "." + x["name"])
            # LevelCAConfig(string name, int repetitions, ..., string extraData): a sobrecarga de 10 args
            if cls == "LevelCAConfig" and x["name"] == ".ctor" and x.get("parameter_count") == 10:
                self.config_ctor = va
        if self.config_ctor is None:
            raise ValueError("LevelCAConfig..ctor(10 args) ausente da tabela de métodos")
        self.cs = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
        self.sha256 = hashlib.sha256(elf_bytes).hexdigest()

    @classmethod
    def load(cls, data: Path = DEFAULT_DATA, mutable=False):
        elf = (data / "libil2cpp.so").read_bytes()
        rows = [json.loads(l) for l in (data / "assembly_csharp_methods.jsonl").open()]
        return cls(bytearray(elf) if mutable else elf, (data / "global-metadata.dat").read_bytes(), rows)

    def code(self, va, n):
        off = self.elf.offset(va, n)
        return bytes(self.elf.data[off:off + n])

    def literal_at_got(self, got) -> str | None:
        try:
            enc = struct.unpack_from("<Q", self.elf.data, self.elf.offset(self.elf.pointer(got), 8))[0]
        except Exception:
            return None
        if enc >> 29 != KIND_STRING:
            return None
        idx = (enc & 0x1FFFFFFF) >> 1
        ln, di = struct.unpack_from("<II", self.meta.data, self.lt + idx * 8)
        return self.meta.data[self.so + di:self.so + di + ln].decode("utf-8")

    def disasm(self, va, cap):
        out = []
        for ins in self.cs.disasm(self.code(va, cap), va):
            out.append(ins)
            if ins.mnemonic == "ret":
                break
        return out


def _imm(op):
    return int(op.split("#")[1].strip("]!"), 0)


def _mem(op_str):
    """'x0, [x20, #0x38]' -> ('x0', 'x20', 0x38); 'x0, [x20]' -> ('x0','x20',0); None se outra forma."""
    m = re.fullmatch(r"([xw]\d+), \[(x\d+|sp)(?:, #(-?0x[0-9a-f]+|-?\d+))?\]!?", op_str)
    if not m:
        post = re.fullmatch(r"([xw]\d+), \[(sp)\], #(-?0x[0-9a-f]+|-?\d+)", op_str)
        return (post.group(1), "sp", 0) if post else None
    return m.group(1), m.group(2), int(m.group(3), 0) if m.group(3) else 0


def parse_string_getter(b: Binary, va: int) -> dict:
    """Devolve {"literal", "gotSlot", "bodyBytes"} ou levanta Refused."""
    body = b.disasm(va, GETTER_CAP)
    if not body or body[-1].mnemonic != "ret":
        raise Refused(f"{va:#x}: sem ret em {GETTER_CAP:#x} bytes")
    pages, regs, slots = {}, {}, set()
    returned = None
    for ins in body:
        m, op = ins.mnemonic, ins.op_str
        if m == "adrp":
            reg, _, val = op.partition(", ")
            pages[reg] = int(val.lstrip("#"), 16)
            regs.pop(reg, None)
        elif m == "ldr":
            mm = _mem(op)
            if mm is None:
                raise Refused(f"{ins.address:#x}: ldr fora da forma: {op}")
            dst, base, off = mm
            if base in pages and dst.startswith("x"):
                got = pages[base] + off
                lit = b.literal_at_got(got)
                if lit is None:
                    raise Refused(f"{ins.address:#x}: slot {got:#x} não é string literal")
                slots.add((got, lit))
                regs[dst] = ("slot", got, lit)
            elif dst == "x0" and off == 0 and regs.get(base, ("",))[0] == "slot":
                returned = regs[base]
                regs[dst] = ("str",) + regs[base][1:]
            elif base == "sp":
                pass  # restauração de registradores salvos
            else:
                raise Refused(f"{ins.address:#x}: carga não rastreável: {op}")
            pages.pop(dst, None)
        elif m == "bl":
            if _imm(op) != INIT_METADATA:
                raise Refused(f"{ins.address:#x}: chamada inesperada {op}")
        elif m in ("str", "stp", "ldp", "ldrb", "strb", "tbnz", "tbz", "ret") or (m == "mov" and op.startswith("w8, #")):
            if m in ("tbnz", "tbz") and not (va <= _imm(op.split(", ")[-1]) < body[-1].address + 4):
                raise Refused(f"{ins.address:#x}: desvio pra fora do corpo")
        else:
            raise Refused(f"{ins.address:#x}: instrução fora da forma: {m} {op}")
    if len(slots) != 1:
        raise Refused(f"{va:#x}: {len(slots)} literais distintos (esperado 1)")
    if returned is None:
        raise Refused(f"{va:#x}: x0 final não vem do slot literal")
    got, lit = next(iter(slots))
    return {"literal": lit, "gotSlot": f"{got:#x}", "bodyBytes": b.code(va, len(body) * 4).hex()}


def parse_int_getter(b: Binary, va: int) -> dict:
    body = b.disasm(va, 8)
    if (len(body) != 2 or body[0].mnemonic != "mov" or not body[0].op_str.startswith("w0, #")
            or body[1].mnemonic != "ret"):
        raise Refused(f"{va:#x}: GetSpineType não é `mov w0, #N; ret`")
    return {"value": _imm(body[0].op_str), "bodyBytes": b.code(va, 8).hex()}


def parse_field_getter(b: Binary, va: int) -> dict:
    """GetAnimations() trivial: `ldr x0, [x0, #off]; ret` (devolve o campo _configs montado no .ctor)."""
    body = b.disasm(va, 8)
    mm = _mem(body[0].op_str) if body and body[0].mnemonic == "ldr" else None
    if len(body) != 2 or not mm or mm[:2] != ("x0", "x0") or body[1].mnemonic != "ret":
        raise Refused(f"{va:#x}: GetAnimations não é `ldr x0, [x0, #off]; ret`")
    return {"fieldOffset": mm[2], "bodyBytes": b.code(va, 8).hex()}


def parse_ctor_configs(b: Binary, va: int) -> list[dict]:
    """Emulação linear (sem seguir desvios) dos registradores até o primeiro `ret`."""
    body = b.disasm(va, CTOR_CAP)
    if not body or body[-1].mnemonic != "ret":
        raise Refused(f"{va:#x}: .ctor sem ret em {CTOR_CAP:#x} bytes")
    pages, regs, configs, stack = {}, {}, [], {}

    def val(reg):
        if reg in ("xzr", "wzr"):
            return ("imm", 0)
        return regs.get("x" + reg[1:])

    for ins in body:
        m, op = ins.mnemonic, ins.op_str
        if m == "adrp":
            reg, _, v = op.partition(", ")
            pages[reg] = int(v.lstrip("#"), 16)
            regs.pop(reg, None)
            continue
        if m in ("bl", "b"):
            target = _imm(op)
            if target == b.config_ctor:
                args = [val(x) for x in ("x1", "x2", "x3", "x4", "x5")]
                cfg = {"callSite": f"{ins.address:#x}"}
                name, rep, _, fold, full = args
                if name and name[0] == "str":
                    cfg["name"] = name[2]
                else:
                    cfg["opaque"] = True
                if rep and rep[0] == "imm":
                    cfg["repetitions"] = rep[1]
                if fold and fold[0] == "str":
                    cfg["folderNameOverride"] = fold[2]
                elif not (fold and fold == ("imm", 0)):
                    cfg["opaque"] = True
                if full and full[0] == "imm":
                    cfg["isNameFullAnimationName"] = bool(full[1])
                else:
                    cfg["opaque"] = True
                # demais args: x6 thumbPathOverride, x7 alternateIdleAnimation; pilha (AAPCS64):
                # [sp] preAnimation, [sp+8] trackIndex, [sp+0x10] extraData
                extra = {"thumbPathOverride": val("x6"), "alternateIdleAnimation": val("x7"),
                         "preAnimation": stack.get(0), "trackIndex": stack.get(8), "extraData": stack.get(0x10)}
                untracked = []
                for key, v in extra.items():
                    if v == ("imm", 0):
                        continue
                    if v and v[0] == "str":
                        cfg[key] = v[2]
                    elif v and v[0] == "imm" and key == "trackIndex":
                        cfg[key] = v[1]
                    else:
                        untracked.append(key)
                if untracked:
                    cfg["untracked"] = untracked
                configs.append(cfg)
            if m == "bl":
                for reg in CALLER_SAVED:
                    regs.pop(reg, None)
                    pages.pop(reg, None)
                stack.clear()
            continue
        if m in ("str", "stp") and "[sp" in op and not op.endswith("]!"):
            ops, _, mem = op.partition(", [")
            sm = re.fullmatch(r"sp(?:, #(0x[0-9a-f]+|\d+))?\]", mem)
            if sm:
                base_off = int(sm.group(1), 0) if sm.group(1) else 0
                srcs = ops.split(", ")
                width = 8 if srcs[0][0] == "x" or srcs[0] == "xzr" else 4
                for i, src in enumerate(srcs):
                    stack[base_off + i * width] = val(src)
            continue
        dst = op.split(", ")[0] if op else ""
        xdst = "x" + dst[1:] if dst[:1] in ("x", "w") and dst[1:].isdigit() else None
        if m == "ldr" and (mm := _mem(op)):
            d, base, off = mm
            if base in pages and d.startswith("x"):
                got = pages[base] + off
                lit = b.literal_at_got(got)
                regs[xdst] = ("slot", got, lit) if lit is not None else None
            elif off == 0 and (regs.get(base) or ("",))[0] == "slot":
                regs[xdst] = ("str",) + regs[base][1:]
            else:
                regs.pop(xdst, None)
            pages.pop(xdst, None)
        elif m == "mov" and xdst:
            src = op.split(", ")[1]
            if src.startswith("#"):
                regs[xdst] = ("imm", int(src[1:], 0))
            else:
                regs[xdst] = val(src)
            pages.pop(xdst, None)
        elif xdst and m not in ("str", "stp", "strb", "strh", "cbz", "cbnz", "tbz", "tbnz", "cmp", "b.eq",
                                "b.ne", "b.hs", "b.lo", "b.ls", "b.hi", "b.ge", "b.lt", "b.le", "b.gt"):
            regs.pop(xdst, None)
            pages.pop(xdst, None)
            if m == "ldp":
                second = op.split(", ")[1]
                regs.pop("x" + second[1:], None)
    return configs


def parent_of(cls: str, cpp2il: Path = CPP2IL) -> str | None:
    for f in cpp2il.rglob(cls + ".cs"):
        m = re.search(r"class " + re.escape(cls) + r" : (\w+)", f.read_text(errors="replace"))
        if m:
            return m.group(1)
    return None


def find_method(b: Binary, cls: str, name: str, cpp2il: Path = CPP2IL):
    seen, c = [], cls
    while c and c not in seen:
        seen.append(c)
        va = b.methods.get(c, {}).get(name)
        if va is not None:
            return c, va
        c = parent_of(c, cpp2il)
        if c in ("LevelCADropAreaHandlerBase", "LevelCAParentHandlerBase", "LevelCAHandlerBase"):
            return None  # abstrato/base genérica: não tem literal próprio
    return None


def extract_class(b: Binary, cls: str, cpp2il: Path = CPP2IL) -> dict:
    rec: dict = {"class": cls}
    refusals = []
    hit = find_method(b, cls, "GetFolderName", cpp2il)
    if hit:
        owner, va = hit
        try:
            rec["folder"] = {"vaddr": f"{va:#x}", "declaredIn": owner, **parse_string_getter(b, va)}
        except Refused as e:
            refusals.append(f"GetFolderName: {e}")
    else:
        refusals.append("GetFolderName: sem override")
    hit = find_method(b, cls, "GetSpineType", cpp2il)
    if hit:
        owner, va = hit
        try:
            rec["spineType"] = {"vaddr": f"{va:#x}", "declaredIn": owner, **parse_int_getter(b, va)}
        except Refused as e:
            refusals.append(f"GetSpineType: {e}")
    else:
        refusals.append("GetSpineType: sem override")
    hit = find_method(b, cls, "GetAnimations", cpp2il)
    if hit:
        owner, va = hit
        try:
            rec["getAnimations"] = {"vaddr": f"{va:#x}", "declaredIn": owner, **parse_field_getter(b, va)}
        except Refused as e:
            refusals.append(f"GetAnimations: {e}")
    else:
        refusals.append("GetAnimations: sem override")
    ctor = b.methods.get(cls, {}).get(".ctor")
    owner = cls
    if ctor is not None:
        # .ctor que é só `b <ctor do pai>` herda as configs do pai
        first = b.disasm(ctor, 4)
        if first and first[0].mnemonic == "b" and _imm(first[0].op_str) in b.names:
            target = _imm(first[0].op_str)
            owner = b.names[target].rsplit(".", 1)[0]
            ctor = target
        try:
            rec["configs"] = {"vaddr": f"{ctor:#x}", "declaredIn": owner, "items": parse_ctor_configs(b, ctor)}
        except Refused as e:
            refusals.append(f".ctor: {e}")
    if refusals:
        rec["refused"] = refusals
    return rec


def verify_record(b: Binary, rec: dict) -> None:
    """Relê os bytes nos endereços gravados e levanta Refused se qualquer coisa não bater."""
    f = rec.get("folder")
    if f:
        got = parse_string_getter(b, int(f["vaddr"], 16))
        if got["literal"] != f["literal"] or got["bodyBytes"] != f["bodyBytes"] or got["gotSlot"] != f["gotSlot"]:
            raise Refused(f"{rec['class']}: GetFolderName em {f['vaddr']} não bate com a evidência gravada")
    s = rec.get("spineType")
    if s:
        got = parse_int_getter(b, int(s["vaddr"], 16))
        if got != {"value": s["value"], "bodyBytes": s["bodyBytes"]}:
            raise Refused(f"{rec['class']}: GetSpineType em {s['vaddr']} não bate com a evidência gravada")
    g = rec.get("getAnimations")
    if g:
        got = parse_field_getter(b, int(g["vaddr"], 16))
        if got != {"fieldOffset": g["fieldOffset"], "bodyBytes": g["bodyBytes"]}:
            raise Refused(f"{rec['class']}: GetAnimations em {g['vaddr']} não bate com a evidência gravada")
    c = rec.get("configs")
    if c:
        if parse_ctor_configs(b, int(c["vaddr"], 16)) != c["items"]:
            raise Refused(f"{rec['class']}: configs do .ctor em {c['vaddr']} não batem com a evidência gravada")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    a = ap.parse_args(argv)
    b = Binary.load(a.data)
    recs = [extract_class(b, c) for c in (a.classes or DEFAULT_CLASSES + INFERRED_CLASSES)]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps({"binarySha256": b.sha256, "evidence": "capstone static disassembly of "
                                 "GetFolderName/GetSpineType/.ctor per class (tools/recon_ca_droparea_bytes.py)",
                                 "classes": recs}, indent=1, ensure_ascii=False) + "\n")
    for rec in recs:
        print(rec["class"], rec.get("folder", {}).get("literal"), rec.get("spineType", {}).get("value"),
              len(rec.get("configs", {}).get("items", [])), rec.get("refused", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
