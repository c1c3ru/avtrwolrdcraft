# Notas — 02000a07 `<FlickerLight>d__13` (LevelBusStopSign) — 2026-12-11

Sub-lote 4, filho 12 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2565, census SHA `6439a8c804e15193b618037af6d543304e60aded540e22830b454dc3b325d5cb`, 49 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a07.json`, SHA verificado contra a spec: `6439a8c804e15193b618037af6d543304e60aded540e22830b454dc3b325d5cb`.
- Census `.bin`: `out/recon/t026-flow-census/02000a07.bin`, SHA `fd1f2fc74b43f61e8bdf1ccd783994fbe6dcb5d87ea288e6ccbe0eea7e23547b`, igual ao `inspection.sha256` do census (196 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelBusStopSign.cs`, SHA `2425f80cb4c289ccb1674626c1dd78cd4c82069f5a8771cd918e21b8e716c590` (2.140 bytes).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `c1554448dfabc96a2164f002949eec0f4626e7d4142a2a239ce9e937e5c04e3d`, janela 0x1edea34..0x1edeaf8 (196 bytes), 49 instruções.

## Cruzamento censo × desassembly

- Endereços alcançáveis: 49/49.
- Calls: 6/6 (todos BL, 0 BLR).
- Taken edges: 7/8 (+1 RET, alvo nulo — contado à parte).
- Cobertura completa do censo — **sem gap D1/D2** (dispatch direto por cmp #1 / b.eq / cbnz; sem jump table, sem região finally).

## Medido

- 2 estados (0, 1) + terminal. Sem loop no window, sem contador, sem estado terminal — a máquina pisca indefinidamente até ser parada externamente.
- Estado 0: state=-1, yield direto (sem tocar na luz).
- Estado 1: state=-1; lê um byte em `[_levelLight,#0x20]` (a classe LevelLight NÃO está na evidência local — o byte não é nomeado como campo); `SetState(byte == 0 ? 1 : 0)` — inverte o estado atual; yield.
- Yield (compartilhado): WaitForSeconds(0.5) NOVO a cada yield (fmov s0,#0.5), estado 1, return true.
- Guardas contados do desassembly: 2 null → 0x1edeaf4 (bl 0x1b88980). **Nenhum** bounds-guard sink (sem 0x1b88988 — ausência explícita, U2).
- Campos da máquina (owner.cs linhas 8–10): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20 — só 3 campos. Fábrica `FlickerLight()` linhas 60–61, privada, sem parâmetros. Dono: `_levelLight` +0x28 (linha 48), `_flickerCoroutine` +0x40 (linha 52, provável handle de start/stop).

## Resolvidos (metadata_targets do próprio censo)

**Ambos** os alvos não-helper resolvidos: LevelLight.SetState 0x22b6b44 (token 0x06007c41, mdi 31808, 1 param) e WaitForSeconds..ctor 0x3cd11cc (token 0x060007e5, mdi 87101, 1 param).
**Lead para revisão:** SetState 0x22b6b44 era NÃO resolvido no irmão 020009e8 (chamado ×4 lá). O contrato de e8 NÃO foi alterado — isto é só um lead para o revisor, não evidência de e8.

## Divergências

Nenhuma. Primeiro contrato desta máquina; não havia contrato anterior para comparar.

## Unknowns

U1–U11 no result.json. Destaques: U2 (ausência de bounds-guard), U4 (nenhum alvo gerenciado não resolvido — só os helpers; efeitos de SetState além da forma da chamada), U7 (máquina sem estado terminal — parada externa), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (significado do byte +0x20 de LevelLight).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
