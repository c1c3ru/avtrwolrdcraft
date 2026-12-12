# Notas — 02000a5e `<PlayParticlesAndSound>d__4` (LevelSprayItem)

## Medido nesta rodada (2026-12-11)

- Base: main HEAD 9491571f, tasks.json revisão 1919, spec tdi 2652, disposição required_historical_169, estado pending.
- Census `.json` SHA verificado contra a spec: `6154dbc2f3c6b6e4c27ff90eba8b065370b9a05f680e1f1bcbe78d9352ca449d` (MATCH).
- Census `.bin` SHA verificado contra o census `.json` (`inspection.sha256`): `a7ef808e1b617b9316bb96de037ee19a3b740cba445523c2fbe15fdeacb0e25b` (MATCH, 408 bytes).
- Owner `.cs` SHA: `abf8b19d6001d9571f8a4684ec5c3b3cc992e393858ba7f9dbbe55d41a764dc1` (1.585 bytes).
- Disassembly (capstone 5.0.7): `move-next.asm.txt` SHA `02766654564195b42f6349a3377c337f8cae0a2ee159fccc9326bf4639293fa7`, 102 instruções, janela 0x1ef6edc..0x1ef7074 (408 bytes).

## Cross-check (census × desassembly independente)

- Endereços alcançáveis: 29/29 (census é subconjunto consistente).
- Calls do census: 2/2 (ambos lazy-init 0x1b886e8).
- Taken edges do census: 3 taken of 5 non-fallthrough (3 taken + BR + RET).
- **Janela completa: 102 instruções, 13 BL call sites, 10 taken + 1 RET** — divergência **D1** (ver abaixo).

## Divergência D1 — census incompleto (jump table)

- O census registra só 29 instruções alcançáveis e 2 calls porque sua extração de fluxo não segue o dispatch indireto por jump table (`br x10` em 0x1ef6f38; tabela em 0xb55a50, bytes no libil2cpp.so, não lidos).
- A janela verificada tem 102 instruções e 13 BL sites. Confiar em `reachable_instruction_count=29` erraria por 73 instruções e 11 call sites — incluindo o play de som, o Play da partícula e os três yields WaitForSeconds.
- As 7 taken edges ausentes do census estão todas nos blocos da jump table (0x1ef6f44, 0x1ef6f54, 0x1ef6f6c, 0x1ef6fc4, 0x1ef7004, 0x1ef7010, 0x1ef7018).
- Os calls em `result.json` vêm da janela completa (`calls_from_full_window: true`).

## Grafo medido

- Dispatch por jump table: `cmp w8,#3; b.hi` → return false; tabela em 0xb55a50, base 0x1ef6f3c, `br x10`.
- Três blocos medidos para quatro estados — **o mapeamento estado→bloco é INFERIDO** (ordem de endereço, por analogia com os outros D1 do sub-lote) e o alvo do estado 3 é UNKNOWN (U10): 0→A, 1→B, 2→C, 3→? (A, B ou C).
- Bloco A (estado 0 inferido): check bool em `_soundName` (+0x350, string, owner.cs linha 47) via 0x31e5ebc; se zero, play via 0x1caea7c (valor resolvido da tabela de slots + nome + 1.0/1.0/0/0/0/0/0) → yield WaitForSeconds(literal 0xb2f000+0xcfc, valor NÃO lido) → estado 2.
- Bloco B (estado 1 inferido): yield WaitForSeconds(0.25) → estado 1 (self-loop). **Aviso de coerência**: nenhum yield medido mira o estado 1 exceto o próprio B — sob o mapeamento inferido, o estado 1 só é alcançável se a tabela mapear algum estado a B.
- Bloco C (estado 2 inferido): Play `_particleSystem` (+0x348, owner.cs linha 45) via 0x3d0e9a0 → yield WaitForSeconds(literal 0xb2f000+0xfb0, valor NÃO lido) → estado 3.
- Estado 3: destino UNKNOWN — se →A, a sequência repete (o check de `_soundName` pula o re-play); se →B, termina num loop ocioso de 0,25s; se →C, a partícula repete a cada ciclo.
- Guards: 4 null → sink 0x1ef7070 (bl 0x1b88980), contados do desassembly (o census registra 0 — gap D1). **Sem bounds-guard sink** (nenhum 0x1b88988 — ausência explícita, U2).
- Fields da máquina (owner.cs linhas 9–11): <>1__state +0x10, <>2__current +0x18, <>4__this +0x20. Factory `PlayParticlesAndSound()` linhas 55–56, private, sem parâmetros.

## Resoluções (census metadata_targets — sempre verificar antes de escrever U4)

- **Este census tem 0 metadata_targets — NENHUM alvo resolvido pelo próprio filho.**
- Alvos não-helper (todos não resolvidos aqui): 0x31e5ebc ×1, 0x1caea7c ×1, 0x3d0e9a0 ×1, 0x3cd11cc ×3.
- Reviewer leads apenas (NÃO são evidência deste filho): o census do irmão 02000a53 resolve 0x3d0e9a0 como ParticleSystem.Play (0x0600000e, mdi 118869) e 0x3cd11cc como WaitForSeconds..ctor (0x060007e5, mdi 87101).
- Helpers: 0x1b886e8 ×2, 0x1b88970 ×3, 0x1b88694 ×1, 0x1b88980 ×1.

## Unknowns

- U1 (helper 0x1b88980), U2 (ausência de bounds-guard), U3 (semântica dos yields WaitForSeconds), U4 (4 alvos não resolvidos), U5 (regiões de exceção), U6 (helpers de init/alocação/write barrier), U7 (StopCoroutine/destruição do host — término depende do mapeamento do estado 3), U8 (factory/ctor/Dispose/Current/Reset — só nomes; quem chama a factory é UNKNOWN), U9 (T022–T025), U10 (mapeamento da jump table + 2 literais float NÃO lidos), U11 (cobertura global: 1 de 449 máquinas).

## Entregáveis

- `result.json`, `notes.md` (este arquivo), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- Claim: worker `batch-01-sub-batch-4-child-19-of-20`, estado proposto `NOT YET DONE in this run — awaiting independent review`.
