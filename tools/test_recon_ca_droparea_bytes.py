"""Fixa, nos BYTES reais de libil2cpp.so (1.230), o que os handlers CA "hardcoded" devolvem em
GetFolderName()/GetSpineType()/.ctor, e que a verificação recusa bytes/endereços adulterados.

Precisa de capstone e dos dados do il2cpp (libil2cpp.so, global-metadata.dat,
assembly_csharp_methods.jsonl). Dado ausente = FALHA, não skip. Diretório: $RECON_IL2CPP_DATA, senão
out/recon/il2cpp desta árvore, senão o do checkout principal (quando rodando numa worktree).

uso: <venv-com-capstone>/bin/python -m unittest tools/test_recon_ca_droparea_bytes.py
"""
import json
import os
import struct
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import recon_ca_droparea_bytes as rcb  # noqa: E402

EVIDENCE = rcb.DEFAULT_OUT


def _data_dir() -> Path:
    # numa worktree (<main>/.claude/worktrees/<nome>) cai pro out/ do checkout principal
    main_checkout = rcb.ROOT.parents[2] if rcb.ROOT.parent.name == "worktrees" else rcb.ROOT
    for cand in (os.environ.get("RECON_IL2CPP_DATA"), rcb.DEFAULT_DATA, main_checkout / "out/recon/il2cpp"):
        if cand and (Path(cand) / "libil2cpp.so").is_file():
            return Path(cand)
    raise AssertionError("libil2cpp.so ausente: defina RECON_IL2CPP_DATA (dado ausente = falha)")


_BIN = None


def binary():
    global _BIN
    if _BIN is None:  # um único carregamento (74 MB) pra suíte inteira, mutável pros negativos
        _BIN = rcb.Binary.load(_data_dir(), mutable=True)
    return _BIN


class Patch:
    """Troca uma palavra de instrução no ELF em memória e restaura ao sair."""

    def __init__(self, b, va, new_word):
        self.b, self.off, self.new = b, b.elf.offset(va, 4), new_word

    def __enter__(self):
        self.old = struct.unpack_from("<I", self.b.elf.data, self.off)[0]
        struct.pack_into("<I", self.b.elf.data, self.off, self.new(self.old))

    def __exit__(self, *exc):
        struct.pack_into("<I", self.b.elf.data, self.off, self.old)


class LiteralsFromBytes(unittest.TestCase):
    def test_cat_puddle_folder_spine_and_configs(self):
        b = binary()
        self.assertEqual(rcb.parse_string_getter(b, 0x1F3A8A0)["literal"], "Pool")
        self.assertEqual(rcb.parse_int_getter(b, 0x1F3AA04)["value"], 3)  # SpineType.Cat
        cfgs = rcb.parse_ctor_configs(b, 0x1F3AA0C)
        self.assertEqual([(c["name"], c.get("folderNameOverride")) for c in cfgs],
                         [("Playing_In_Puddle", "Shower"), ("Bowl_Drinking", "Food_Bowl")])

    def test_point_up_talking_is_an_animation_inside_cashier(self):
        rec = rcb.extract_class(binary(), "LevelCAPointUpTalkingDropAreaHandler")
        self.assertNotIn("refused", rec)
        self.assertEqual((rec["folder"]["vaddr"], rec["folder"]["literal"]), ("0x1f59f6c", "Cashier"))
        self.assertEqual(rec["spineType"]["value"], 1)
        self.assertEqual([c["name"] for c in rec["configs"]["items"]], ["Point_Up_Talking"])

    def test_sleeping_toddler_uses_bed_on_toddler_skeleton(self):
        rec = rcb.extract_class(binary(), "LevelCASleepingToddlerDropAreaHandler")
        self.assertEqual((rec["folder"]["literal"], rec["spineType"]["value"]), ("Bed", 13))

    def test_full_animation_name_flag_is_read(self):
        rec = rcb.extract_class(binary(), "LevelCACatTowerDropAreaHandler")
        first = rec["configs"]["items"][0]
        self.assertEqual((first["name"], first["isNameFullAnimationName"]), ("General/Falling_Asleep", True))

    def test_register_and_stack_passed_config_args(self):
        b = binary()
        baby = rcb.extract_class(b, "LevelCABabyStorllerDropAreaHandler")["configs"]["items"]
        tired = next(c for c in baby if c["name"] == "Gets_Tired_And_Sleeps")
        self.assertEqual(tired["alternateIdleAnimation"], "CA/Baby_Crib/Sleeping_Deeply")  # x7
        dj = rcb.extract_class(b, "LevelCADJTableDropAreaHandler")["configs"]["items"]
        self.assertEqual({c.get("extraData") for c in dj}, {"KPop_DJ"})  # [sp, #0x10]

    def test_bytes_contradict_the_old_name_guess_for_yoga_mat(self):
        # o casamento de nome tinha dado Yoga_Mat (esqueleto do cachorro); os bytes dizem outra coisa
        rec = rcb.extract_class(binary(), "LevelCAYogaMatDropAreaHandler")
        self.assertEqual((rec["folder"]["literal"], rec["spineType"]["value"]), ("Yoga_Exercises", 1))

    def test_inherited_folder_but_runtime_spine_type_is_refused(self):
        rec = rcb.extract_class(binary(), "LevelCADogInABoxDropAreaHandler")
        self.assertEqual((rec["folder"]["declaredIn"], rec["folder"]["literal"]),
                         ("LevelCAPetInABoxDropAreaHandler", "In_A_Box"))
        self.assertNotIn("spineType", rec)
        self.assertTrue(any(r.startswith("GetSpineType") for r in rec["refused"]))


class CommittedEvidence(unittest.TestCase):
    def test_every_committed_record_still_matches_the_binary(self):
        ev = json.loads(EVIDENCE.read_text())
        b = binary()
        self.assertEqual(ev["binarySha256"], rcb.Binary.load(_data_dir()).sha256)
        self.assertEqual(len(ev["classes"]), 57)  # 38 sem match de nome + 19 antes "inferred"
        for rec in ev["classes"]:
            rcb.verify_record(b, rec)


class RefusesTamperedBytes(unittest.TestCase):
    def setUp(self):
        ev = json.loads(EVIDENCE.read_text())
        self.rec = next(r for r in ev["classes"] if r["class"] == "LevelCACatPuddleDropAreaHandler")

    def test_redirected_literal_slot_is_refused(self):
        # `ldr x20, [x20, #0x38]` ("Pool") -> #0x40: o corpo passa a carregar 2 slots distintos
        with Patch(binary(), 0x1F3A8B4, lambda w: w + (1 << 10)):
            with self.assertRaises(rcb.Refused):
                rcb.verify_record(binary(), self.rec)
        rcb.verify_record(binary(), self.rec)  # restaurado: volta a passar

    def test_changed_spine_type_immediate_is_refused(self):
        # `mov w0, #3` -> `mov w0, #4` (imm16 nos bits 5..20)
        with Patch(binary(), 0x1F3AA04, lambda w: w + (1 << 5)):
            with self.assertRaises(rcb.Refused):
                rcb.verify_record(binary(), self.rec)

    def test_wrong_address_is_refused(self):
        bad = json.loads(json.dumps(self.rec))
        bad["folder"]["vaddr"] = "0x1f3a8a4"
        with self.assertRaises(rcb.Refused):
            rcb.verify_record(binary(), bad)
        bad = json.loads(json.dumps(self.rec))
        bad["spineType"]["vaddr"] = "0x1f3aa00"
        with self.assertRaises(rcb.Refused):
            rcb.verify_record(binary(), bad)

    def test_tampered_literal_in_evidence_is_refused(self):
        bad = json.loads(json.dumps(self.rec))
        bad["folder"]["literal"] = "Puddle"
        with self.assertRaises(rcb.Refused):
            rcb.verify_record(binary(), bad)

    def test_non_literal_getter_shapes_are_refused(self):
        with self.assertRaises(rcb.Refused):
            rcb.parse_int_getter(binary(), 0x1F29B84)  # PetInABox.GetSpineType: depende do animal em runtime
        with self.assertRaises(rcb.Refused):
            rcb.parse_string_getter(binary(), 0x1F3AA04)  # um GetSpineType não é getter de string


if __name__ == "__main__":
    unittest.main()
