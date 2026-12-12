# Notas — T026/STATE_MACHINE/020007bb (sub-lote 2 do lote 1)

Máquina: `<ClickOnAllScreens>d__3`, typedef 1977, token `0x020007bb`,
dono `Game.Level.LevelFlightScheduleBoard`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (416 bytes, SHA `9bdfdf4e…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **104/104 endereços alcançáveis, 13/13 calls, 19/19 taken edges idênticos** ao `flow-census/020007bb.json` (SHA `a3381556…`). Janela `0x1e07678..0x1e07818`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly, relido instrução por instrução: despacho `ldr w8,[x19,#0x10]` em `0x1e076a8`, `cmp #1`, `b.eq 0x1e0773c` (estado 1), `cbnz -> 0x1e077dc` (outros → `false`). Estado 0: desativa todos os `_allScreens` (loop: `get_gameObject` `0x1e076f8` + `SetActive(false)` `0x1e07708` por elemento; `b.lt` se length<1 pula), guarda o array em `<>7__wrap1 +0x28`, índice `<>7__wrap2 +0x30 = 0`, e **processa o índice 0 na mesma chamada** (cai na cauda compartilhada `0x1e07750`). Estado 1: `i++` (`0x1e07748`), depois a cauda: se `i >= len` → zera `<>7__wrap1` (`0x1e077e8`), `_isClicked=false` (`[x21,#0x28]`, `0x1e077f8`), `return false`; senão `get_gameObject` + `SetActive(true)` (`0x1e07794`) + `PerformRemoteClick` (`0x1e077a0`), `WaitForSeconds(0.25f)` → 1, `return true`.
3. **Cpp2IL** — `LevelFlightScheduleBoard.cs` (1.638 bytes, SHA `00f6c798…`, re-verificado): classe `d__3` nas linhas 6–24 (5 campos: `<>7__wrap1 +0x28` linha 11, `<>7__wrap2 +0x30` linha 12), factory `ClickOnAllScreens` nas linhas 51–52, `_allScreens +0x20` (linha 46), `_isClicked +0x28` (linha 47).
4. **Corrigido contra o rascunho anterior**: a janela começa em `0x1e07678` (não `0x1e075ec`); há **um** guard de class-init (não dois); cada elemento passa por `get_gameObject` (`0x3cc84e4`) antes do `SetActive` (`0x3ccad98`, não `0x3cc5a98`); são **oito** sites nulos e **dois** de bounds (não 6/1).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 104 instr., 416 B, arestas, 13 calls | `batch-01/sub-batch-2/020007bb/flow-census.json` + `.bin` | `a3381556…` / `9bdfdf4e…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/020007bb/move-next.asm.txt` | `d3b086b8…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelFlightScheduleBoard.cs` | `00f6c798…` |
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
- **U4** — Helper 0x1b88988 — exact semantics on the index-out-of-range paths (does it throw IndexOutOfRangeException, which message, does it return).
- **U5** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U6** — Full exception regions and complete method bodies.
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U8** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (104/104 endereços, 13/13 calls, 19/19 taken edges).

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
