# Notas — T026/STATE_MACHINE/020007d1 (sub-lote 2 do lote 1)

Máquina: `<PlaySound>d__10`, typedef 1999, token `0x020007d1`,
dono `Game.Level.LevelWashingMachine`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (284 bytes, SHA `5d35d5e1…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **71/71 endereços alcançáveis, 9/9 calls, 8/8 taken edges idênticos** ao `flow-census/020007d1.json` (SHA `ad563cee…`). Janela `0x1e0cda0..0x1e0ceb8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly, relido instrução por instrução: despacho `ldr w9,[x19,#0x10]` em `0x1e0cde8`, `cmp #1`, `b.eq 0x1e0ce74` (estado 1), `cbnz -> 0x1e0cea4` (outros → `false`). Estado 0: `state=-1` (`0x1e0ce00`); `this` nulo → helper (`0x1e0ce04`); `_soundPlayer` nulo → helper (`0x1e0ce0c`); `Play(_soundPlayer, nome@GOT 0x5a8, 1.0, 0, 0)` (`0x1e0ce28`), `WaitForSeconds(Play_retorno + literal 0xb30064)` (`fadd 0x1e0ce50`) → 1. Estado 1: `Play(_soundPlayer, nome@GOT 0x5a0, 1.0, 1, 0)` (`0x1e0cea0`) → `false`.
3. **Cpp2IL** — `LevelWashingMachine.cs` (2.123 bytes, SHA `c84563fa…`, re-verificado): classe `d__10` nas linhas 6–25 (3 campos), factory `PlaySound` nas linhas 71–72, `_soundPlayer +0x30` (linha 58).
4. **Corrigido contra o rascunho anterior**: a janela é `0x1e0cda0..0x1e0ceb8` (não `0x1e0cd94..0x1e0cebc`); os três guards são `0x1e0cdc4/0x1e0cdd0/0x1e0cddc` (GOT `0xf80/0x5a0/0x5a8`); aqui **não há** `IsNullOrEmpty` e os dois nomes de som são literais de string via GOT (`0x5a8`/`0x5a0`), não campos do dono — os nomes e o valor do literal `0xb30064` estão fora da evidência (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 71 instr., 284 B, arestas, 9 calls | `batch-01/sub-batch-2/020007d1/flow-census.json` + `.bin` | `ad563cee…` / `5d35d5e1…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/020007d1/move-next.asm.txt` | `4849bca1…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelWashingMachine.cs` | `c84563fa…` |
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
- **U4** — The two sound-name literals (GOT 0x5a8 and 0x5a0) and the float literal added to the Play return (address 0xb30064) — the sounds played and the exact wait duration cannot be stated.
- **U5** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U6** — Full exception regions and complete method bodies.
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U8** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (71/71 endereços, 9/9 calls, 8/8 taken edges).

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
