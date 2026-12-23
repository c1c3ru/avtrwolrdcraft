import json
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
so = open('../../evidence/libil2cpp.so','rb').read()
cen = json.load(open('020013ef.json'))
targets = sorted(set(int(c['target'],16) for c in cen['flow']['calls']))
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
def dis_at(vaddr, n=6):
    off = vaddr - 0x4000
    if off < 0 or off+4*n > len(so):
        return f'OUT OF FILE (off={hex(off)})'
    ins = list(md.disasm(so[off:off+4*n], vaddr))
    if not ins:
        return 'NO DECODE'
    return ' | '.join(f'{i.mnemonic} {i.op_str}' for i in ins)
print('targets:', len(targets))
for t in targets:
    print(hex(t), '->', dis_at(t, 4))
