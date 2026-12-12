# Notas — 020009f9 `<Unpress>d__44` (LevelTurtleSimonGame) — 2026-12-11

Sub-lote 4, filho 10 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2551, census SHA `bd43cb0816583c7555628861bfa172128f44c77d0cceb88a7a88db0ac63c5ed7`, 234 reachable.
- Census `.json`: `out/recon/t026-flow-census/020009f9.json`, SHA verificado contra a spec: `bd43cb0816583c7555628861bfa172128f44c77d0cceb88a7a88db0ac63c5ed7` (50.359 bytes).
- Census `.bin`: `out/recon/t026-flow-census/020009f9.bin`, SHA `77063ac7ac379ae62725fd7a9ecd088fff7f664befd594650795ce7eab3d0229`, igual ao `inspection.sha256` do census.
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelTurtleSimonGame.cs`, SHA `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` (mesmo arquivo dos irmãos f3–f8).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `c0aed41883354d719308d2e25a555cf39d2271ed91208a2ae45213f65a72dbbd`, janela 0x1ed9a1c..0x1ed9dc4 (936 bytes), 234 instruções.

## Cruzamento censo × desassembly

- Endereços alcançáveis: 234/234.
- Calls: 23/23 (todos BL, 0 BLR).
- Taken edges: 37/38 (+1 RET, alvo nulo — contado à parte).
- Cobertura completa do censo — **sem gap D1** (dispatch direto por cmp #1 / b.eq / cbnz; sem jump table).

## Medido

- 2 estados (0, 1) + terminal (outros estados → false). Estado 0: `<wait>5__2` (+0x2c) = 0.3f (palavra 0x3e99999a); estado 1: `<wait>` -= Time.get_deltaTime().
- Um único yield: null, estado 1, repetido uma vez por frame enquanto `<wait>` > 0 e `_prassingInterapte` (+0xDD) não setado. **Não há WaitForSeconds nesta máquina** — a espera é um countdown float.
- `strh wzr,[x19,#0xdc]` limpa **os dois** bool: `_isPrassing` (+0xDC) e `_prassingInterapte` (+0xDD) numa só escrita de 2 bytes.
- Handling do press: SetPressedState (0x1e48640 — **atenção**: vaddr diferente do 0x1e48634 SetUnlockedState dos irmãos ce/f3); validação contra `_sequence[_indexChecking]`; correto com mais itens → return false; correto no último item → caminho de sucesso; errado → GameOver via StartCoroutine.
- Caminho de sucesso: SetAllSimonGameButtonsState, `_sequenceSuccessCount` += 1, UpdateScoreText, `_highestScore` = max, check de gift via 0x265f670 (bit 31 = sem gift), luz amarela + TrySpawnGift ou luz roxa, `_currentRound` += 1, StartCoroutine(StartRound()).
- Guardas contados do desassembly: 13 null → 0x1ed9dbc (bl 0x1b88980), 5 bounds → 0x1ed9dc0 (bl 0x1b88988).
- Sem loop no window: o `tbnz w0,#0x1f` em 0x1ed9be0 é um branch para frente (0x1ed9ccc); o relatório de back-edge do analyze.py é falso positivo.
- Campos da máquina (owner.cs linhas 276–280): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `index` +0x28, `<wait>5__2` +0x2c. Fábrica `Unpress(int index)` linhas 412–413, privada.
- Registro de registradores: neste window x20 = máquina, x19 = `<>4__this` (confirmado pelo prólogo: `mov x20, x0` em 0x1ed9a38; `ldr x19,[x20,#0x20]` em 0x1ed9a7c).

## Resolvidos (metadata_targets do próprio censo)

10 alvos distintos resolvidos, 12 sites: SetPressedState 0x1e48640 (0x06003117, mdi 12566), SetAllSimonGameButtonsState 0x1ed6e84 (0x0600390f, mdi 14606), UpdateScoreText 0x1ed77a0 (0x06003909, mdi 14600), set_sprite 0x3cd6428 (0x060008cf, mdi 87335) ×2, SetPWSpriteColor 0x2085a10 (0x06005870, mdi 22639) ×2, TrySpawnGift 0x1ed794c (0x0600390c, mdi 14603), StartRound 0x1ed764c (0x06003907, mdi 14598 — fábrica do irmão f8), StartCoroutine 0x3ccbf8c (0x0600075c, mdi 86964) ×2, GameOver 0x1ed7aa4 (0x0600390d, mdi 14604 — fábrica do irmão f4), get_deltaTime 0x3cd1b3c (0x06000819, mdi 87153).
Não resolvidos: 0x2ca3394 (list-index) e 0x265f670 (gift-check), mais os helpers IL2CPP.

## Divergências

Nenhuma. Primeiro contrato desta máquina; não havia contrato anterior para comparar.

## Unknowns

U1–U11 no result.json. Destaques: U4 (2 alvos não resolvidos + helpers), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (literal float em 0xb30000+0x110 carregado mas não usado; valor não lido).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
