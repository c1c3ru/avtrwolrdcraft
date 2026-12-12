# Notas — T026/STATE_MACHINE/02000734 (sub-lote 2 do lote 1)

Máquina: `<DisableCShape>d__25`, typedef 1842, token `0x02000734`,
dono `Game.Level.LevelShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (216 bytes, SHA `3f5505c3…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **54/54 endereços alcançáveis, 7/7 calls, 8/8 taken edges idênticos** ao `flow-census/02000734.json` (SHA `b27d18fb…`). Janela `0x1de0680..0x1de0758`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `ldr state` em `0x1de06b0`, `cmp #1`, `b.eq 0x1de0710` (estado 1), `cbnz -> 0x1de0740` (qualquer outro estado → `false`). Estado 0: `state=-1` em `0x1de06c8` **antes** de qualquer checagem/callback; `WaitForSeconds(_timeTillCshapeDisable)` (`[x20,#0x5c]`) alocado (`0x1b88970`) e construído (`0x3cd11cc`), guardado direto em `Current` (`+0x18`) com write barrier; `state = 1`, `return true`. Estado 1: `state=-1`; se `_newSpineBox` (`[x20,#0x68]`) não nulo → `MoveNewBoxesOut` (`0x1de027c`); `_cShape.set_enabled(false)` (`0x3cc79b8`); `return false`. Nulo (`this` ou `_cShape`) → helper `0x1b88980`.
3. **Cpp2IL** — `LevelShopPack.cs` (6.668 bytes, SHA `b6985902…`, re-verificado): classe `d__25` nas linhas 44–81 (3 campos, offsets iguais aos acessos do MoveNext), factory `DisableCShape` nas linhas 196–197 com `[IteratorStateMachine(typeof(<DisableCShape>d__25))]`, campos do dono `_timeTillCshapeDisable +0x5C` (linha 181), `_cShape +0x50` (linha 177), `_newSpineBox +0x68` (linha 185).
4. **Sem clamp**: nenhum compare de float precede o `.ctor` de `WaitForSeconds` — o valor de `_timeTillCshapeDisable` (inclusive 0, negativo, NaN, +Infinity) é passado direto; o comportamento do engine para esses valores é desconhecido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 54 instr., 216 B, arestas, 7 calls | `batch-01/sub-batch-2/02000734/flow-census.json` + `.bin` | `b27d18fb…` / `3f5505c3…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000734/move-next.asm.txt` | `0c535c67…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelShopPack.cs` | `b6985902…` |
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
- **U4** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U5** — Full exception regions and complete method bodies.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U7** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (54/54 endereços, 7/7 calls, 8/8 taken edges).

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
