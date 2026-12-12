# Notas — T026/STATE_MACHINE/02000759 (sub-lote 2 do lote 1)

Máquina: `<PlayAlternateIdleAnimations>d__34`, typedef 1879, token `0x02000759`,
dono `Game.Level.LevelPDBulkDataShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `e676742c…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **131/131 endereços alcançáveis, 21/21 calls, 16/16 taken edges idênticos** ao `flow-census/02000759.json` (SHA `4df61927…`). Janela `0x1deb648..0x1deb854`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `cmp #2` (estado 2 → bloco compartilhado com o estado 0), `cmp #1` (estado 1), `cbnz -> 0x1deb838` (outros → `false`). Estados 0/2: `WaitForSeconds(_alternateIdleAnimationsInterval)` → estado 1. Estado 1: `UnityEngine.Random.Range(0, count)`, elemento via call não resolvida `0x2cf044c`, `PlayAnimation`, `AddAnimation(0, _idleAnimation, loop, 0.0)`, delegate de evento no `TrackEntry` (método via GOT `0x6a0`), `GetCurrent(0)`, `WaitForSeconds(duração em [TrackEntry+0x10]+0x28)` → estado 2. Loop sem saída interna: 1 → 2 → 1 → …
3. **Cpp2IL** — `LevelPDBulkDataShopPack.cs` (8.504 bytes, SHA `7bfb9ef6…`, re-verificado): classe `d__34` nas linhas 96–115 (3 campos), factory `PlayAlternateIdleAnimations` nas linhas 266–267, `_alternateIdleAnimationsInterval +0x38` (linha 182), `_alteranteIdleAnimations +0x40` (linha 185), `_idleAnimation +0x30` (linha 180), `_skeletonAnimation +0x20` (linha 174).
4. **Loop sem término interno**: nenhuma transição dentro do MoveNext retorna `false` exceto o caminho de outros-estados (inalcançável pelas transições da própria máquina) e o helper de nulo — o término é só externo (U2/U3). Registrado como fato medido, não como suposição.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr., 524 B, arestas, 21 calls | `batch-01/sub-batch-2/02000759/flow-census.json` + `.bin` | `4df61927…` / `e676742c…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000759/move-next.asm.txt` | `8f567d1e…` (capstone 5.0.7) |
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
- **U4** — Unresolved callees/fields in state 1: the List<string> element accessor (0x2cf044c), the duration field at [TrackEntry+0x10]+0x28, and the TrackEntry event delegate target method.
- **U5** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U6** — Full exception regions and complete method bodies.
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U8** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (131/131 endereços, 21/21 calls, 16/16 taken edges).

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
