# Notas — T026/STATE_MACHINE/02000757 (sub-lote 2 do lote 1)

Máquina: `<DestroyPack>d__43`, typedef 1877, token `0x02000757`,
dono `Game.Level.LevelPDBulkDataShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (244 bytes, SHA `229888d0…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **61/61 endereços alcançáveis, 9/9 calls, 7/7 taken edges idênticos** ao `flow-census/02000757.json` (SHA `b5226610…`). Janela `0x1deb358..0x1deb44c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `cmp #1`, `b.eq 0x1deb3f4` (estado 1), `cbnz -> 0x1deb434` (outros → `false`). Estado 0: `state=-1`; `WaitForSeconds(_timeTillDestroy)` (`[x0,#0x58]`) alocado e construído, guardado em `Current` com write barrier; `state = 1`, `return true`. Estado 1: `state=-1`; `get_gameObject(this)` (`0x3cc84e4`); helper guardado `0x1b8885c` (flag `[tipo+0xe0]`); `PWCUtils.DestroyGeneric(gameObject, 0)` (`0x20826c4`); `return false`. Nulo (`this`) → helper `0x1b88980`.
3. **Cpp2IL** — `LevelPDBulkDataShopPack.cs` (8.504 bytes, SHA `7bfb9ef6…`, re-verificado): classe `d__43` nas linhas 18–37 (3 campos, offsets iguais aos acessos do MoveNext), factory `DestroyPack` nas linhas 229–230 com `[IteratorStateMachine(typeof(<DestroyPack>d__43))]`, `_timeTillDestroy +0x58` (linha 192).
4. **Sem clamp**: nenhum compare de float precede o `.ctor` de `WaitForSeconds` — o valor de `_timeTillDestroy` é passado direto; o comportamento do engine para 0/negativo/NaN/+Infinity é desconhecido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 61 instr., 244 B, arestas, 9 calls | `batch-01/sub-batch-2/02000757/flow-census.json` + `.bin` | `b5226610…` / `229888d0…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000757/move-next.asm.txt` | `ce798e97…` (capstone 5.0.7) |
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
- **U4** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U5** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U6** — Full exception regions and complete method bodies.
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U8** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (61/61 endereços, 9/9 calls, 7/7 taken edges).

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
