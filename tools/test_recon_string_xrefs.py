"""Static xrefs of string literals and typeof() in libil2cpp (capstone, no Ghidra/Hopper).

Requires the cached original pair in out/recon/il2cpp; absence is a failure, not a skip.
Expected values were read from bounded disassembly of the 1.230 build (T034, 2026-12-04).
"""
import unittest

import recon_string_xrefs as sx


class StringXrefTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ctx = sx.Context.load()

    def test_literal_lookup_is_exact(self):
        slots = self.ctx.string_slots(lambda s: s == "_CAData")
        self.assertTrue(slots)
        self.assertTrue(all(v == "_CAData" for v in slots.values()))

    def test_xref_finds_known_reader(self):
        hits = self.ctx.xrefs(self.ctx.string_slots(lambda s: s == "_CAData"))
        self.assertIn("PWC.Level.LevelClothingUtils.SkinNameKeyForCAData", {h["method"] for h in hits})

    def test_sticker_folder_name_is_general(self):
        hits = self.ctx.xrefs(self.ctx.string_slots(lambda s: s == "General"))
        names = {h["method"] for h in hits}
        self.assertIn("Game.Level.ContextualAnimation.LevelCAStickerItemHandler.GetFolderName", names)

    def test_vectorized_index_matches_sequential_walk(self):
        sample = self.ctx.starts[::997] + [0x22AD998, 0x223ED50, 0x1FD40A8]
        idx = self.ctx.index()
        for va in sample:
            name = self.ctx.names[va]
            seq = sorted(pc for pc, got in self.ctx.slot_loads(va) if self.ctx.decode_slot(got))
            vec = sorted(pc for hits in idx.values() for m, pc in hits if m == name and va <= pc < va + self.ctx.cap
                         and self.ctx.owner(pc) == va)
            self.assertEqual(seq, vec, name)

    def test_callers_of_tail_branch_and_bl(self):
        # OnPutClothing is a 4-byte `b TryAddCAHandlerFromSkinName`; TryAdd calls TryGetCAHandlerTypeForSkinName
        callers = {c["method"] for c in self.ctx.callers(0x22C62D0)}
        self.assertIn("PWC.Level.LevelSkinCATargetHandler.OnPutClothing", callers)
        callers = {c["method"] for c in self.ctx.callers(0x22AE470)}
        self.assertIn("PWC.Level.LevelClothingUtils.TryAddCAHandlerFromSkinName", callers)
        self.assertEqual(self.ctx.callers(0x4), [])

    def test_no_match_gives_no_xrefs(self):
        self.assertEqual(self.ctx.xrefs(self.ctx.string_slots(lambda s: s == "\x00never\x00")), [])

    def test_character_ca_map_pairs_skin_with_handler_type(self):
        pairs = self.ctx.dictionary_pairs(0x223ED50)
        keys = [k for k, _ in pairs]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertGreater(len(pairs), 100)
        # typeof() slots of this map point at high-entropy .data cells that do not decode statically:
        # the handler type stays unknown (None) instead of being guessed.
        self.assertTrue(all(t is None or isinstance(t, str) for _, t in pairs))
        self.assertIn("Hat_A/644", dict(pairs))
        # the two skins that own a *_ST attachment are not in the CA map
        self.assertNotIn("Hat_A/207", dict(pairs))
        self.assertFalse([k for k in keys if k.startswith("Jacket") and k.endswith("/91")])


if __name__ == "__main__":
    unittest.main()
