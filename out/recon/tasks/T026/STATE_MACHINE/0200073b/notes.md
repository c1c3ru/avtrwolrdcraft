# Notas — T026/STATE_MACHINE/0200073b (sub-lote 2 do lote 1)

Máquina: `<HuntedSequenceCoroutine>d__10`, typedef 1849, token `0x0200073b`,
dono `Game.Level.LevelCursedMirrorItemHandler`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (240 bytes, SHA `05583499…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **60/60 endereços alcançáveis, 10/10 calls, 8/8 taken edges idênticos** ao `flow-census/0200073b.json` (SHA `98c3bd82…`). Janela `0x1de1548..0x1de1638`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly: despacho `cmp #1`, `b.eq 0x1de15d4` (estado 1), `cbnz -> 0x1de1624` (outros → `false`). Estado 0: `WaitForSeconds(1.0f)` literal (`fmov s0,#1.0` em `0x1de15a8`), `Current=wait`, `state=1`, `return true` — **sem checagem de `this`**. Estado 1: `GetRandomNumberInRange(0,2)`; `this` nulo (checagem **depois** da chamada) → helper `0x1b88980`; zero → `TweenRandomSpider`, não-zero → `TweenRandomGhost`; `return false`.
3. **Cpp2IL** — `LevelCursedMirrorItemHandler.cs` (2.459 bytes, SHA `506b1471…`, re-verificado): classe `d__10` nas linhas 25–60 (3 campos), factory `HuntedSequenceCoroutine` nas linhas 77–78, `TweenRandomGhost`/`TweenRandomSpider` sem argumentos.
4. **Ordem medida, não assumida**: a checagem de nulo do estado 1 vem depois da chamada aleatória — o random roda mesmo com `this` nulo.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 60 instr., 240 B, arestas, 10 calls | `batch-01/sub-batch-2/0200073b/flow-census.json` + `.bin` | `98c3bd82…` / `05583499…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/0200073b/move-next.asm.txt` | `c5eba49f…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelCursedMirrorItemHandler.cs` | `506b1471…` |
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
- **U4** — GetRandomNumberInRange endpoint semantics — whether the range [0, 2) or [0, 2] is produced, i.e. whether the ghost branch can take values other than 1.
- **U5** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (60/60 endereços, 10/10 calls, 8/8 taken edges).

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
