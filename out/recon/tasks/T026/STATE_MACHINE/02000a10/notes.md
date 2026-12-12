# Notas — 02000a10 `<TurnOffLightWhenNeeded>d__12` (LevelTrainStopSign) — 2026-12-11

Sub-lote 4, filho 14 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2574, census SHA `898f0c0cbd8e752b51384fe22eab0b100c9105d9cf49fc9841a5069a71597b4a`, 63 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a10.json`, SHA verificado contra a spec: `898f0c0cbd8e752b51384fe22eab0b100c9105d9cf49fc9841a5069a71597b4a`.
- Census `.bin`: `out/recon/t026-flow-census/02000a10.bin`, SHA `ae3907e7b4438658c122ed71ab1d9f88c3eee3e9bc6b719aafc8a9afc7cde220`, igual ao `inspection.sha256` do census (252 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelTrainStopSign.cs`, SHA `398db153388654321ff83a5b8159aae4beec361d2b57ce4f71452a425294df83` (mesmo arquivo do irmão a0f).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `5b4237acdbd31fdc376b9ca3c483b2bdfecd2154bd269bfe9da0b8f50bf85bb8`, janela 0x1ee034c..0x1ee0448 (252 bytes), 63 instruções.

## Cruzamento censo × desassembly

- Endereços alcançáveis: 63/63.
- Calls: 10/10 (todos BL, 0 BLR).
- Taken edges: 6/7 (+1 RET, alvo nulo — contado à parte).
- Cobertura completa do censo — **sem gap D1/D2** (dispatch direto por cmp #1 / b.eq / cbnz; sem jump table, sem região finally).

## Medido

- 2 estados (0, 1) + terminal. Sem loop no window, sem contador.
- Estado 0: state=-1; aloca objeto predicado (x21, via 0x1b88970); chamada de setup 0x2b2b114 (x1=owner, x2=[GOT type], x3=0, retorno descartado — **não resolvida**); aloca WaitUntil; `WaitUntil..ctor(predicado)`; yield (Current = WaitUntil, estado 1, return true). Detalhe de registrador: o store de Current usa **x0** (`str x20,[x0,#0x18]!` em 0x1ee03fc, x0 = máquina) e o store de estado é `str` simples em [x19,#0x10] — diferente do padrão stur dos outros filhos, medido diretamente.
- Estado 1 (predicado disparou): state=-1; `SetState(false)` em `_levelLight`; return false. A máquina completa após apagar a luz.
- Guardas contados do desassembly: 2 null → 0x1ee0444 (bl 0x1b88980). **Nenhum** bounds-guard sink (sem 0x1b88988 — ausência explícita, U2).
- Campos da máquina (owner.cs linhas 60–62): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20 — só 3 campos. Fábrica `TurnOffLightWhenNeeded()` linhas 141–142, privada, sem parâmetros. Dono: `_levelLight` +0x28 (linha 100).
- Lead para revisão: owner.cs linha 116 declara `private bool <TurnOffLightWhenNeeded>b__12_0() { }` — método predicado gerado pelo compilador, provável alvo do delegate do WaitUntil. **Não** afirmado como binding (a chamada 0x2b2b114 não está resolvida e o corpo do método não foi medido).

## Resolvidos (metadata_targets do próprio censo)

2 de 3 alvos não-helper: WaitUntil..ctor 0x3cd1334 (token 0x060007ec, mdi 87108, 1 param) e SetState 0x22b6b44 (token 0x06007c41, mdi 31808, 1 param).
Não resolvido: 0x2b2b114 ×1 (mesmo vaddr não resolvido no irmão 020009f3).

## Divergências

Nenhuma. Primeiro contrato desta máquina; não havia contrato anterior para comparar.

## Unknowns

U1–U11 no result.json. Destaques: U2 (ausência de bounds-guard), U4 (0x2b2b114 não resolvido), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (predicado do WaitUntil: objeto x21, setup 0x2b2b114, e o método `b__12_0` — só lead).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
