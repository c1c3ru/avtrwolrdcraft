# Notas — 02000a53 `<PlayParticlesAndSound>d__5` (LevelPerfume)

## Medido nesta rodada (2026-12-11)

- Base: main HEAD 9491571f, tasks.json revisão 1919, spec tdi 2641, disposição required_historical_169, estado pending.
- Census `.json` SHA verificado contra a spec: `cafabc96b2969ee6dfeebc9a1f80db1876ce68a44abe4d4d5b7b2332ca434f6b` (MATCH).
- Census `.bin` SHA verificado contra o census `.json` (`inspection.sha256`): `674f4e243773c950e426571ee816bc2bd2b0a857dd4be3e15dfb1d28752ff091` (MATCH, 284 bytes).
- Owner `.cs` SHA: `87a0cf53f49b7b0636ca8e2c91f3fd76996c96e321aa8086469e8dfdfa32d874` (1.781 bytes).
- Disassembly (capstone 5.0.7): `move-next.asm.txt` SHA `f267e07c3858f16e49074d726cf403051e9e9a17a68869f9de1339c1997e70a4`, 71 instruções, janela 0x1ef57ac..0x1ef58c8 (284 bytes).

## Cross-check (census × desassembly independente)

- Endereços alcançáveis: 71/71.
- Calls: 11/11 (11 BL, 0 BLR).
- Taken edges: 8/9 (+1 RET, alvo nulo). Sem divergência — **cobertura total, sem D1 nem D2**.

## Grafo medido

- Dispatch por range (sem jump table): `sub w9,w8,#1; cmp w9,#2; b.hs 0x1ef5868` — estados 1 e 2 compartilham o corpo principal; estado 0 vai ao delay; outros estados retornam false (T3).
- Estado 0: delay puro — yield WaitForSeconds(0.5) novo, estado 1. Nenhuma partícula nem som aqui.
- Corpo principal (T2, estados 1 e 2): Play `_cloudsParticleSystem` (+0x348, owner.cs linha 45) + Play `_sparklesParticleSystem` (+0x350, linha 47) + `PlaySound` (argumento de GOT 0x41bf000+0x558) → yield WaitForSeconds(1.0) novo, estado 2.
- Estado 2 re-entra no corpo principal a cada MoveNext: **sem estado terminal** — partículas + som repetem a cada 1,0s indefinidamente até parada externa (U7).
- Guards: 3 null → sink 0x1ef58c4 (bl 0x1b88980), contados do desassembly. **Sem bounds-guard sink** (nenhum 0x1b88988 — ausência explícita, U2).
- Cauda de yield compartilhada (0x1ef58a0): write barrier 0x1b88694, `mov w0,#1`, store de w21 como estado (1 para o delay, 2 para o corpo).
- Fields da máquina (owner.cs linhas 9–11): <>1__state +0x10, <>2__current +0x18, <>4__this +0x20. Factory `PlayParticlesAndSound()` linhas 59–60, private, sem parâmetros.

## Resoluções (census metadata_targets — sempre verificar antes de escrever U4)

- **Todos os 3 alvos não-helper RESOLVIDOS**: ParticleSystem.Play 0x3d0e9a0 (0x0600000e, mdi 118869) ×2, LevelPerfume.PlaySound 0x1ef566c (0x06003b4d, mdi 15180) ×1, WaitForSeconds..ctor 0x3cd11cc (0x060007e5, mdi 87101) ×2.
- Nenhum alvo gerenciado sem resolução neste filho.
- Helpers: 0x1b886e8 ×2, 0x1b88970 ×2, 0x1b88694 ×1, 0x1b88980 ×1.

## Divergências

- Nenhuma (primeiro contrato; census completo).

## Unknowns

- U1 (helper 0x1b88980), U2 (ausência de bounds-guard), U3 (semântica dos yields WaitForSeconds), U4 (efeitos dos 3 alvos resolvidos + argumento do PlaySound), U5 (regiões de exceção), U6 (helpers de init/alocação/write barrier), U7 (StopCoroutine/destruição do host — sem estado terminal), U8 (factory/ctor/Dispose/Current/Reset — só nomes; quem chama a factory é UNKNOWN), U9 (T022–T025), U10 (argumento do PlaySound de GOT 0x41bf000+0x558, identidade/valor NÃO resolvidos), U11 (cobertura global: 1 de 449 máquinas).

## Entregáveis

- `result.json`, `notes.md` (este arquivo), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- Claim: worker `batch-01-sub-batch-4-child-18-of-20`, estado proposto `NOT YET DONE in this run — awaiting independent review`.
