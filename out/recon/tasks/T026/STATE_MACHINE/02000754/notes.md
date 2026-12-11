# Notas — T026/STATE_MACHINE/02000754 (sub-lote 2 do lote 1)

Máquina: `<PlayAlternateIdleAnimations>d__28`, typedef 1874, token `0x02000754`,
dono `Game.Level.LevelItemsMenuShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `87192a0d…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **131/131 endereços alcançáveis, 21/21 calls, 16/16 taken edges idênticos** ao `flow-census/02000754.json` (SHA `9f15e04d…`). Janela `0x1de98a8..0x1de9ab4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `cmp #2` (estado 2 → bloco compartilhado com o estado 0), `cmp #1` (estado 1), `cbnz -> 0x1de9a98` (outros → `false`). Estados 0/2: `WaitForSeconds(_alternateIdleAnimationsInterval)` → estado 1. Estado 1: `UnityEngine.Random.Range(0, count)`, elemento via call não resolvida `0x2cf044c`, `PlayAnimation`, `AddAnimation(0, _idleAnimation, loop, 0.0)`, delegate de evento no `TrackEntry` (método via GOT `0x628`), `GetCurrent(0)`, `WaitForSeconds(duração em [TrackEntry+0x10]+0x28)` → estado 2. Loop sem saída interna: 1 → 2 → 1 → …
3. **Cpp2IL** — `LevelItemsMenuShopPack.cs` (6.988 bytes, SHA `04a70a45…`, re-verificado): classe `d__28` nas linhas 96–115 (3 campos), factory `PlayAlternateIdleAnimations` nas linhas 212–213, `_alternateIdleAnimationsInterval +0x38` (linha 144), `_alteranteIdleAnimations +0x40` (linha 147), `_idleAnimation +0x30` (linha 142), `_skeletonAnimation +0x20` (linha 136).
4. **Diferença medida contra 02000736**: aqui o sorteio usa `UnityEngine.Random.Range` (`0x3cc6028`) e **não há** a chamada guardada `0x1b8885c` antes do sorteio — verificado instrução por instrução, não copiado do irmão.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr., 524 B, arestas, 21 calls | `batch-01/sub-batch-2/02000754/flow-census.json` + `.bin` | `9f15e04d…` / `87192a0d…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000754/move-next.asm.txt` | `1e1c7ea1…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelItemsMenuShopPack.cs` | `04a70a45…` |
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
