# Notas — T026/STATE_MACHINE/0200075a (sub-lote 2 do lote 1)

Máquina: `<SpawnScatter>d__39`, typedef 1880, token `0x0200075a`,
dono `Game.Level.LevelPDBulkDataShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `b057fe01…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **131/131 endereços alcançáveis, 24/24 calls, 15/15 taken edges idênticos** ao `flow-census/0200075a.json` (SHA `6c87365d…`). Janela `0x1deb8a0..0x1debaac`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `cmp #1`, `b.eq 0x1deb964` (estado 1), `cbnz -> 0x1deba94` (outros → `false`). Estado 0: `WaitForSeconds(_timeTillSpawn)` (`[x19,#0x5c]`) → estado 1. Estado 1: `SortingGroup.set_sortingOrder(-1)`; `new GameObject` na posição do dono (`get_position`/`set_position`); call não resolvida `0x2573e50` cujo resultado recebe `_scatterBulkData` em `+0x20`; `ScatterItems(transform, ShouldDrop==0, 0)`, `TrackItems(transform, 0)`; call não resolvida `0x24f17fc` com `out` em `[sp,#8]` — bit 0 do retorno decide `Object.Destroy`; se `ShouldDropRootItemsInSpawnPosition` (`[x19,#0x92]`) ≠ 0 → `DropRootItemsInSpawnPosition`; `_didSpawnScatter=1`; `return false`.
3. **Cpp2IL** — `LevelPDBulkDataShopPack.cs` (8.504 bytes, SHA `7bfb9ef6…`, re-verificado): classe `d__39` nas linhas 134–153 (3 campos), factory `SpawnScatter` nas linhas 276–277, `_timeTillSpawn +0x5C` (linha 194), `_scatterBulkData +0x60` (linha 196), `_sortingGroup +0x88` (linha 205), `_didSpawnScatter +0x90` (linha 206), `ShouldDropRootItemsInSpawnPosition +0x92` (linha 209).
4. **Medido, não assumido**: o bloco do estado 1 **nunca lê** `_shouldSpawnItems` (`+0x91`) — o spawn roda incondicionalmente ao entrar no estado 1; e o argumento booleano de `ScatterItems` é o **inverso** de `ShouldDropRootItemsInSpawnPosition` (`cset eq` em `0x1deba14`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr., 524 B, arestas, 24 calls | `batch-01/sub-batch-2/0200075a/flow-census.json` + `.bin` | `6c87365d…` / `b057fe01…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/0200075a/move-next.asm.txt` | `166424a1…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelPDBulkDataShopPack.cs` | `7bfb9ef6…` |
| Estado pending, deps T022–T025 | `t026_proposed_tasks.json` (spec do filho, lote 2) | `60d8cd7a…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `in_repo_inputs` da spec
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-guard paths (does it throw, which exception, does it return).
- **U2** — Internal structure and bodies of the factory, .ctor, Dispose, both get_Current getters and Reset — including whether Dispose is a no-op, what Current returns outside yields, and whether Reset throws.
- **U3** — Unity scheduler semantics of the yields and of starting/stopping this coroutine — resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Unresolved callees and one argument meaning in state 1: the identities of 0x2573e50 (by shape a GetComponent-style fetch) and 0x24f17fc (by shape a TryGet-style fetch with an out), and what ScatterItems' second boolean a
- **U5** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (131/131 endereços, 24/24 calls, 15/15 taken edges).

## Ressalvas para a revisão

- Este contrato é o **primeiro** para este filho (não há contrato anterior para
  reconciliar). As janelas de factory/ctor/Dispose/Current/Reset **não** foram medidas
  nesta rodada (ver U2): nenhuma afirmação sobre elas foi feita — nem mesmo que
  Dispose seja um no-op.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). A certificação final depende de
  T024/T025 (U-DEP).
- O done deste filho depende de revisão independente.
