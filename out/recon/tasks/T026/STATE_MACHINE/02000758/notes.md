# Notas — T026/STATE_MACHINE/02000758 (sub-lote 2 do lote 1)

Máquina: `<ParticlesCoroutine>d__42`, typedef 1878, token `0x02000758`,
dono `Game.Level.LevelPDBulkDataShopPack`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (356 bytes, SHA `fc646e6c…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **89/89 endereços alcançáveis, 9/9 calls, 16/16 taken edges idênticos** ao `flow-census/02000758.json` (SHA `d7093dd5…`). Janela `0x1deb498..0x1deb5fc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly: despacho `cmp #1`, `b.eq 0x1deb4f0` (estado 1), `cbnz -> 0x1deb5e0` (outros → `false`). Estado 0: `i=0`, vai ao loop head. Estado 1: toca todos os `ParticleSystem` do timing corrente (`Play` em `0x1deb534`, loop interno `j`), `<data>=null`, `i++`, volta ao loop head. Loop head (`0x1deb564`): se `i >= _particlesTimings.Length` → `false`; senão `<data> = _particlesTimings[i]`, `WaitForSeconds(<data>+0x10)`, `Current=wait`, `state=1`, `return true`. Um yield por timing.
3. **Cpp2IL** — `LevelPDBulkDataShopPack.cs` (8.504 bytes, SHA `7bfb9ef6…`, re-verificado): classe `d__42` nas linhas 56–77 (5 campos: `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`, `<i>5__2 +0x28`, `<data>5__3 +0x30`), factory `ParticlesCoroutine` nas linhas 263–264, `_particlesTimings +0x48` (linha 188).
4. **Contagens recontadas, não copiadas**: o loop interno lê o array em `[<data> + 0x18]` com elementos em `+0x20 + j*8` e o delay em `[<data> + 0x10]` — medido instrução por instrução, não inferido do nome do campo.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 89 instr., 356 B, arestas, 9 calls | `batch-01/sub-batch-2/02000758/flow-census.json` + `.bin` | `d7093dd5…` / `fc646e6c…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000758/move-next.asm.txt` | `4d430701…` (capstone 5.0.7) |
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
- **U4** — ParticlesTimingData layout — the field names/types at +0x10 (delay float) and +0x18 (array) are inferred from access shape only, not from a type definition.
- **U5** — Helper 0x1b88988 — exact semantics on the index-out-of-range paths (does it throw IndexOutOfRangeException, which message, does it return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (89/89 endereços, 9/9 calls, 16/16 taken edges).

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
