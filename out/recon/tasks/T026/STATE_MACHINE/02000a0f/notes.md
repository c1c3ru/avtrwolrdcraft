# Notas — 02000a0f `<FlickerLight>d__11` (LevelTrainStopSign) — 2026-12-11

Sub-lote 4, filho 13 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2573, census SHA `9aaa086eeeeb09c963feaaaaf0d193f5d9677a15555afff7ada4a545cb79a055`, 49 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a0f.json`, SHA verificado contra a spec: `9aaa086eeeeb09c963feaaaaf0d193f5d9677a15555afff7ada4a545cb79a055`.
- Census `.bin`: `out/recon/t026-flow-census/02000a0f.bin`, SHA `2aefa88f2375803bc850259cd80c95601e0f43b16dc25200a8cbab7d27730edc`, igual ao `inspection.sha256` do census (196 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelTrainStopSign.cs`, SHA `398db153388654321ff83a5b8159aae4beec361d2b57ce4f71452a425294df83` (3.975 bytes).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `a7d999e5f1b1028356e79aac1f22deeb49255274d678796aae8c31502462b750`, janela 0x1ee023c..0x1ee0300 (196 bytes), 49 instruções.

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
- Guardas contados do desassembly: 2 null → 0x1ee02fc (bl 0x1b88980). **Nenhum** bounds-guard sink (sem 0x1b88988 — ausência explícita, U2).
- Campos da máquina (owner.cs linhas 22–24): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20 — só 3 campos. Fábrica `FlickerLight()` linhas 123–124, privada, sem parâmetros. Dono: `_levelLight` +0x28 (linha 100), `_needFlicker` +0x38 (linha 103, bool — **não lido** em nenhum lugar do MoveNext medido).
- **Irmão verificado:** a assinatura de instruções (mnemônicos + alvos relativos de branch + alvos absolutos de BL) é idêntica à do irmão 02000a07, exceto o offset do flag byte de lazy-init (#0x561 aqui vs #0x54b lá). Comparação normalizada feita nesta rodada, não assumida. Cada contrato foi construído da sua própria evidência.

## Resolvidos (metadata_targets do próprio censo)

**Ambos** os alvos não-helper resolvidos: LevelLight.SetState 0x22b6b44 (token 0x06007c41, mdi 31808, 1 param) e WaitForSeconds..ctor 0x3cd11cc (token 0x060007e5, mdi 87101, 1 param). Mesmos alvos do irmão a07; SetState 0x22b6b44 era não resolvido no 020009e8 (lead para o revisor, contrato de e8 não alterado).

## Divergências

Nenhuma. Primeiro contrato desta máquina; não havia contrato anterior para comparar.

## Unknowns

U1–U11 no result.json. Destaques: U2 (ausência de bounds-guard), U4 (nenhum alvo gerenciado não resolvido — só os helpers; efeitos de SetState além da forma da chamada), U7 (máquina sem estado terminal — parada externa; `_needFlicker` não consultado no MoveNext), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (significado do byte +0x20 de LevelLight).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
