# Notas — T026/STATE_MACHINE/0200078a (sub-lote 2 do lote 1)

Máquina: `<PaintRoutine>d__23`, typedef 1928, token `0x0200078a`,
dono `Game.Level.LevelNailBrushDragItemHandler`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (936 bytes, SHA `25722c37…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **234/234 endereços alcançáveis, 39/39 calls, 31/31 taken edges idênticos** ao `flow-census/0200078a.json` (SHA `82864099…`). Janela `0x1dfae04..0x1dfb1ac`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly — o filho mais complexo do sub-lote: despacho `cmp #2` (estado 2), `cmp #1` (estado 1), `cbnz -> 0x1dfb194` (outros → `false`). Estado 0: cria `<>c__DisplayClass23_0` (Object..ctor), zera `delayFinished`/`brushMovementFinished` (`[x21,#0x10]`/`#0x28`), `LeanTween.delayedCall(0.5s, Action b__0)`, guarda o tween id em `<delayTweenId>5__2 +0x38`, cria `WaitUntil` (predicado `b__1` via call `0x2b2b114`), yield → 1. Estado 1: se `delayFinished` e `_isDragged` e `op_Inequality(_currentTarget, character)==false` → `StartBrushMovement(Action b__2)` e cai no bloco do estado 2; senão cancela o tween (só se o delay não terminou) e `CancelCurrentProcess`, `false`. Estado 2: se `brushMovementFinished` → invoca o delegate via `BLR` (vtable `+0x2d8`) e cancela; senão, se `_isDragged` e alvo igual → `Current=null`, `state=2`, `return true` (loop); senão cancela.
3. **Cpp2IL** — `LevelNailBrushDragItemHandler.cs` (4.907 bytes, SHA `ea33dcf2…`, re-verificado): classe `d__23` nas linhas 36–58 (6 campos: `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`, `character +0x28`, `<>8__1 +0x30`, `<delayTweenId>5__2 +0x38`), factory `PaintRoutine` nas linhas 139–140, display class `<>c__DisplayClass23_0` nas linhas 6–21 (`delayFinished +0x10`, `<>4__this +0x18`, `character +0x20`, `brushMovementFinished +0x28`), `_paintDelay = 0,5` const (linha 76), `_isDragged +0x10C` (linha 99), `_currentTarget +0x110` (linha 101).
4. **Sem WaitForSeconds**: o único objeto de yield é um `WaitUntil` — o `return true` do estado 2 usa `Current=null`. O alvo do `BLR` não foi resolvido a um nome (U4): `OnTargetEnterCharacterHand(character, true)` tem a mesma forma, mas o slot da vtable não prova que seja ele.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 234 instr., 936 B, arestas, 39 calls | `batch-01/sub-batch-2/0200078a/flow-census.json` + `.bin` | `82864099…` / `25722c37…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/0200078a/move-next.asm.txt` | `7fd79e44…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelNailBrushDragItemHandler.cs` | `ea33dcf2…` |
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
- **U4** — Unresolved delegate/virtual targets: the predicate .ctor (0x2b2b114), the three delegate method pointers (GOT 0xd98, 0xda0, 0xda8), and the BLR virtual target — including whether the BLR target is OnTargetEnterCharacterH
- **U5** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (234/234 endereços, 39/39 calls, 31/31 taken edges).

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
