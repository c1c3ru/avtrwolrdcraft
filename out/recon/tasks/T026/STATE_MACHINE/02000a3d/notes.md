# Notas — 02000a3d `<UpdateTransformBySlideSlope>d__33` (LevelLinkedSlide)

## Medido nesta rodada (2026-12-11)

- Base: main HEAD 9491571f, tasks.json revisão 1919, spec tdi 2619, disposição required_historical_169, estado pending.
- Census `.json` SHA verificado contra a spec: `c73ada621ae99d5f6653a06f237fbd8ba0ba203114f7da69021ad16d9fbc9b45` (MATCH).
- Census `.bin` SHA verificado contra o census `.json` (`inspection.sha256`): `2fe4ada5c01991e7007df21eab1b35ff88038e8ecf9f29302eca94db095de91f` (MATCH, 668 bytes).
- Owner `.cs` SHA: `29a270a9b5e3f5d86cecc9f4b33e5ef9ee08b4650455e9aeaf7d48a992406d09` (3.862 bytes).
- Disassembly (capstone 5.0.7): `move-next.asm.txt` SHA `f4d024229c6250016a640301da5752584a3e5a25d18c3a84d22b688e2f746a5b`, 167 instruções, janela 0x1ef18f4..0x1ef1b90 (668 bytes).

## Cross-check (census × desassembly independente)

- Endereços alcançáveis: 167/167.
- Calls: 19/19 (17 BL + 2 BLR — os primeiros BLR deste sub-lote).
- Taken edges: 27/28 (+1 RET, alvo nulo). Sem divergência — **cobertura total, sem D1 nem D2**.

## Grafo medido

- Dispatch por range (sem jump table): `sub w9,w8,#1; cmp w9,#2; b.hs 0x1ef19a4` — estados 1 e 2 compartilham o corpo principal; estado 0 vai ao gate; outros estados retornam false (T4).
- Estado 0 (gate): state=-1; se `_levelAvatar` (+0x68, ILevelAvatar, owner.cs linha 64) é nulo ou falha no type check (GOT 0x41ac000+0xe48) → yield null, estado 1; se passa → corpo principal.
- Corpo principal (T2, estados 0/1/2): 1ª invocação de interface em `_levelAvatar` (blr 0x1ef1a30, alvo resolvido em runtime pela tabela de interfaces ou pelo helper 0x1b7ba44 com slot 7) → get_transform + get_position → `GetAngleAndClosestPointOfRamp` (ângulo → [sp,#0xc], `_closestPosition` +0x88) → `set_rotation(Internal_FromEulerRad(0, 0, ângulo * literal))` → 2ª invocação de interface em `_levelAvatar` (blr 0x1ef1b34) → get_transform + get_position → `CameraMovementClampper.FocusOnVector2Position` → yield null, estado 2.
- Estado 2 re-entra no corpo principal a cada MoveNext: **sem estado terminal** — atualização por frame indefinida até parada externa (U7).
- Guards: 9 null → sink 0x1ef1b8c (bl 0x1b88980), contados do desassembly. **Sem bounds-guard sink** (nenhum 0x1b88988 — ausência explícita, U2).
- x20 é sobrescrito dentro do corpo principal (ldr x20,[x10] em 0x1ef1ae4) e restaurado pelo epílogo da pilha.
- Fields da máquina (owner.cs linhas 8–10): <>1__state +0x10, <>2__current +0x18, <>4__this +0x20. Factory `UpdateTransformBySlideSlope()` linhas 114–115, protected, sem parâmetros.

## Resoluções (census metadata_targets — sempre verificar antes de escrever U4)

- 6 de 8 alvos não-helper RESOLVIDOS: get_transform 0x3cc84a8 (0x060006e6, mdi 86846) ×3, get_position 0x3cd4584 (0x06000875, mdi 87245) ×2, GetAngleAndClosestPointOfRamp 0x1ef137c (0x06003ada, mdi 15065) ×1, Internal_FromEulerRad 0x3cc0c68 (0x0600058b, mdi 86499) ×1, set_rotation 0x3cd47fc (0x06000883, mdi 87259) ×1, FocusOnVector2Position 0x206d3a0 (0x0600567d, mdi 22140) ×1.
- NÃO resolvidos: 0x1b7ba44 ×2 (helper de resolução de método de interface, chamado com (object, slot 7)) e os 2 BLR (alvos não estáticos — identidades dos métodos invocados UNKNOWN, só a forma da chamada é medida); o tipo-alvo do gate do estado 0 (GOT 0x41ac000+0xe48) também não é resolvido por nome.
- Helpers: 0x1b886e8 ×3, 0x1b88694 ×2, 0x1b88980 ×1.

## Divergências

- Nenhuma (primeiro contrato; census completo).

## Unknowns

- U1 (helper 0x1b88980), U2 (ausência de bounds-guard), U3 (semântica do yield null), U4 (2 alvos não resolvidos + gate type), U5 (regiões de exceção), U6 (helpers de init/write barrier), U7 (StopCoroutine/destruição do host — sem estado terminal), U8 (factory/ctor/Dispose/Current/Reset — só nomes; quem chama a factory e quem escreve `_slideTransformUpdateCoroutine` +0x78 é UNKNOWN), U9 (T022–T025), U10 (literal float em 0xb2f000+0xe20, valor NÃO lido; identidades dos métodos de interface), U11 (cobertura global: 1 de 449 máquinas).

## Entregáveis

- `result.json`, `notes.md` (este arquivo), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- Claim: worker `batch-01-sub-batch-4-child-17-of-20`, estado proposto `NOT YET DONE in this run — awaiting independent review`.
