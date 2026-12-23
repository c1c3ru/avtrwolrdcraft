import json, sys
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
from capstone.arm64 import *
cid = sys.argv[1]
base = int(sys.argv[2], 16)
data = open(cid + '.bin','rb').read()
cen = json.load(open(cid + '.json'))
reach = set(int(a,16) for a in cen['flow']['reachable_addresses'])
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = True
insns = {}
for ins in md.disasm(data, base):
    insns[ins.address] = ins
print('bytes:', len(data), 'linear insns:', len(insns))
print('reachable in census:', len(reach))
missing = [hex(a) for a in sorted(reach) if a not in insns]
extra = [hex(a) for a in sorted(insns) if a not in reach]
print('reachable NOT in linear disasm:', len(missing), missing[:10])
print('linear insns NOT in reachable set:', len(extra), extra[:10])
# counts
from collections import Counter
kinds = Counter()
calls = []  # (site, kind, target)
rets = []
taken = []  # conditional/unconditional branch targets within window
for a in sorted(insns):
    ins = insns[a]
    m = ins.mnemonic
    if m == 'ret':
        rets.append(a)
    elif m == 'bl':
        t = ins.operands[0].imm
        calls.append((a, 'BL', t))
    elif m == 'blr':
        calls.append((a, 'BLR', None))
    elif m.startswith('b.'):
        kinds['b.cond'] += 1
        taken.append((a, ins.operands[0].imm))
    elif m == 'b':
        kinds['b'] += 1
        taken.append((a, ins.operands[0].imm))
    elif m in ('cbz','cbnz'):
        kinds[m] += 1
        taken.append((a, ins.operands[1].imm))
    elif m in ('tbz','tbnz'):
        kinds[m] += 1
        taken.append((a, ins.operands[2].imm))
print('RET count:', len(rets), [hex(a) for a in rets])
print('BL count:', sum(1 for c in calls if c[1]=='BL'), 'BLR count:', sum(1 for c in calls if c[1]=='BLR'))
print('branch kinds:', dict(kinds), 'total branch-target edges:', len(taken))
print('census calls:', len(cen['flow']['calls']), 'census edges:', len(cen['flow']['instruction_edges']))
# compare census call sites/targets with capstone
cen_calls = {(int(c['site'],16), c['kind'], int(c['target'],16) if c['target'] else None) for c in cen['flow']['calls']}
my_calls = {(s,k,t) for (s,k,t) in calls}
print('census calls == capstone calls:', cen_calls == my_calls)
print('in census not mine:', sorted(cen_calls - my_calls)[:10])
print('in mine not census:', sorted(my_calls - cen_calls)[:10])
# distinct BL targets
from collections import Counter
tc = Counter(t for (s,k,t) in calls if k=='BL')
print('distinct BL targets:', len(tc))
for t,c in sorted(tc.items(), key=lambda x:-x[1]):
    print(' ', hex(t), 'x', c)
print('BLR sites:', [hex(s) for (s,k,t) in calls if k=='BLR'])
# first 12 instructions (entry)
print('ENTRY:')
for a in sorted(insns)[:12]:
    ins = insns[a]
    print(' ', hex(a), ins.mnemonic, ins.op_str)
# last instructions
print('TAIL:')
for a in sorted(insns)[-6:]:
    ins = insns[a]
    print(' ', hex(a), ins.mnemonic, ins.op_str)
