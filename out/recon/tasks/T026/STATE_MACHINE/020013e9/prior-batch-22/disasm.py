import json, sys
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
from capstone.arm64 import *

data = open('census.bin','rb').read()
base = 0x2201a50
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = True
insns = list(md.disasm(data, base))
by_addr = {i.address: i for i in insns}
print("disassembled instructions:", len(insns))
print("first:", hex(insns[0].address), insns[0].mnemonic, insns[0].op_str)
print("last:", hex(insns[-1].address), insns[-1].mnemonic, insns[-1].op_str)
# census reachable set
c = json.load(open('census.json'))
reach = set(int(a,16) for a in c["flow"]["reachable_addresses"])
dis = set(by_addr.keys())
print("census reachable:", len(reach), "capstone linear:", len(dis))
print("in census but not capstone-linear:", sorted(hex(a) for a in (reach-dis))[:20])
print("in capstone-linear but not census:", sorted(hex(a) for a in (dis-reach))[:20])
# calls
bl = []
for i in insns:
    if i.mnemonic in ("bl", "blr"):
        tgt = None
        for op in i.operands:
            if op.type == ARM64_OP_IMM:
                tgt = op.imm
            elif op.type == ARM64_OP_REG:
                tgt = "reg:"+i.reg_name(op.reg)
        bl.append((hex(i.address), i.mnemonic, tgt if isinstance(tgt,str) else (hex(tgt) if tgt else None)))
print("BL/BLR count:", len(bl))
census_calls = {(x["site"], x["target"]) for x in c["flow"]["calls"]}
mine = {(a, t) for a,m,t in bl if t and not t.startswith("reg")}
print("census calls:", len(census_calls), "capstone imm calls:", len(mine))
print("in census not in capstone:", sorted(census_calls - mine))
print("in capstone not in census:", sorted(mine - census_calls))
# RET and conditional branches
rets = [i for i in insns if i.mnemonic == "ret"]
conds = [i for i in insns if i.mnemonic in ("b.cond","cbz","cbnz","tbz","tbnz") or i.mnemonic.startswith("b.")]
print("RET count:", len(rets), [hex(i.address) for i in rets])
print("branch mnemonics:", sorted(set(i.mnemonic for i in insns if i.mnemonic.startswith("b") or i.mnemonic in ("cbz","cbnz","tbz","tbnz","ret"))))
# edges
edges = c["flow"]["instruction_edges"]
print("census edges:", len(edges), "sample:", json.dumps(edges[:3]))
kinds = {}
for e in edges:
    kinds[e.get("kind","?")] = kinds.get(e.get("kind","?"),0)+1
print("edge kinds:", kinds)
