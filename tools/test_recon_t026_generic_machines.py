import copy
import struct
import unittest
import recon_t026_generic_machines as probe

class GenericMachineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        src=probe.nav.ROOT/'out/recon/il2cpp'
        cls.binary=(src/'libil2cpp.so').read_bytes();cls.metadata=(src/'global-metadata.dat').read_bytes()
        probe.nav.verify_pair(cls.binary,cls.metadata)
        cls.elf=probe.nav.Elf(cls.binary);cls.meta=probe.nav.Metadata(cls.metadata)
        cls.result=probe.recover(cls.elf,cls.meta)

    def test_alternatives_never_replace_null_direct_slots(self):
        self.assertEqual(len(self.result['records']),4)
        self.assertEqual(sum(len(r['distinct_registered_targets']) for r in self.result['records']),6)
        self.assertTrue(all(r['direct_method_pointer_still_unresolved'] and not r['semantic_completion'] for r in self.result['records']))

    def test_invalid_generic_context_is_rejected(self):
        r=self.result['records'][0]['method_specs'][0]
        elf=copy.copy(self.elf);elf.data=bytearray(self.binary)
        address=int(r['method_spec']['vaddr'],16)+4
        struct.pack_into('<i',elf.data,elf.offset(address,4),0x7ffffffe)
        with self.assertRaisesRegex(ValueError,'instantiation outside'):
            probe.recover(elf,self.meta)

    def test_nonexecutable_registered_pointer_is_rejected(self):
        fn=self.result['records'][0]['method_specs'][0]['registered_functions'][0]
        elf=copy.copy(self.elf);elf.relocations=dict(self.elf.relocations)
        slot=int(fn['pointer_slot'],16);elf.relocations[slot]=0x1234
        with self.assertRaisesRegex(ValueError,'not executable'):
            probe.recover(elf,self.meta)

    def test_changed_definition_identity_is_rejected(self):
        meta=copy.copy(self.meta);meta.data=bytearray(self.metadata)
        pos=meta.tables['methods']['offset']+2009*36+24
        struct.pack_into('<I',meta.data,pos,0x060007db)
        with self.assertRaisesRegex(ValueError,'exact metadata identity'):
            probe.recover(self.elf,meta)

if __name__=='__main__':unittest.main()
