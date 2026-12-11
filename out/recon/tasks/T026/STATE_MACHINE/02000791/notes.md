# Notas — T026/STATE_MACHINE/02000791 (sub-lote 2 do lote 1)

Máquina: `<OnLandCoroutine>d__25`, typedef 1935, token `0x02000791`,
dono `Game.Level.LevelProjector`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (152 bytes, SHA `f06ec75b…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **38/38 endereços alcançáveis, 3/3 calls, 3/3 taken edges idênticos** ao `flow-census/02000791.json` (SHA `421f4f32…`). Janela `0x1dfd830..0x1dfd8c8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T4** construída sobre esse desassembly: despacho `cmp #1`, `b.hi 0x1dfd8b4` (estado > 1 → bloco de retorno). Estados 0/1: `state=-1`; cadeia do delegate via GOT `0xe60` (`[x8]` → `[+0xb8]` → `[+8]`); se a entrada for nula, pula o invoke (`cbz 0x1dfd888`); senão `BLR` com método `[x8,#0x18]`, alvo `[x8,#0x40]`, arg `[x8,#0x28]`; `Current=null`, `state=1`, `return (state_original < 2)` via `cset w0,lo` após `cmp #2`. Sem `WaitForSeconds`, sem helper de nulo.
3. **Cpp2IL** — `LevelProjector.cs` (4.047 bytes, SHA `4ce2a73f…`, re-verificado): classe `d__25` nas linhas 6–25 (3 campos), factory `OnLandCoroutine` nas linhas 115–116, dois `Action<LevelProjector>` estáticos (`OnProjectorToggleStateAction` linha 44, `OnPictureSyncPositionAction` linha 46) — o slot GOT `0xe60` não distingue qual deles é invocado (U1).
4. **Sem término interno**: nada no MoveNext põe `state=2` — o caminho `false` só é alcançável se o estado já entrar como 2 (externo/Dispose, U2/U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 38 instr., 152 B, arestas, 3 calls | `batch-01/sub-batch-2/02000791/flow-census.json` + `.bin` | `421f4f32…` / `f06ec75b…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000791/move-next.asm.txt` | `9eaaea67…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelProjector.cs` | `4ce2a73f…` |
| Estado pending, deps T022–T025 | `t026_proposed_tasks.json` (spec do filho, lote 2) | `60d8cd7a…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `in_repo_inputs` da spec
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Which static delegate field GOT slot 0xe60 is (OnProjectorToggleStateAction or OnPictureSyncPositionAction), and therefore which delegate target/method the BLR at 0x1dfd898 invokes.
- **U2** — Internal structure and bodies of the factory, .ctor, Dispose, both get_Current getters and Reset — including whether Dispose is a no-op, what Current returns outside yields, and whether Reset throws.
- **U3** — Unity scheduler semantics of the yields and of starting/stopping this coroutine — resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U5** — Full exception regions and complete method bodies.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U7** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (38/38 endereços, 3/3 calls, 3/3 taken edges).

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
