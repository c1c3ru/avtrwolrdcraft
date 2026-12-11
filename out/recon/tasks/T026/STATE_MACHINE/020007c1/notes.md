# Notas — T026/STATE_MACHINE/020007c1 (sub-lote 2 do lote 1)

Máquina: `<Cook>d__14`, typedef 1983, token `0x020007c1`,
dono `Game.Level.LevelOven`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (580 bytes, SHA `6fda7b88…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **145/145 endereços alcançáveis, 20/20 calls, 25/25 taken edges idênticos** ao `flow-census/020007c1.json` (SHA `48d78b7c…`). Janela `0x1e09114..0x1e09358`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly, relido instrução por instrução: despacho `ldr w8,[x20,#0x10]` em `0x1e09160`, `cmp #1`, `b.eq 0x1e09224` (estado 1), `cbnz -> 0x1e09338` (outros → `false`). Estado 0: `_isOn=1` (`strb 0x1e0918c`), `ParticleSystemsSetActive(this, 1)` (`0x1e09190`), `onTurnOn.Invoke()` se não nulo (`0x1e091a0`), se `_insideLight` não nulo → `LevelLight.SetState(1)` (`0x1e091e4`), `WaitForSeconds(1.0f)` (`0x1e09204`) → 1. Estado 1: loop sobre `cookables` (índice x23, base x24): item nulo → pula (`op_Equality 0x1e0927c`, `tbnz -> 0x1e092e8`, sem helper); `get_transform` (`0x1e09290`), checa `this`, `_transparentContainer`, campo `+0x28` do container (nome/tipo não resolvido), lê `[x8,#0x18]` (0 → bounds helper), elemento em `[x8,#0x20]` (primeiro, índice 0 implícito), `get_transform` do elemento (`0x1e092c0`), `Transform.IsChildOf(itemTransform, elementTransform)` (`0x1e092d4`, alvo `0x3cd6090`) → se verdadeiro, `SetCooked` (`0x1e092e4`); depois `SoundManager.Play(_endCookingSound, 1.0, 1.0, 0, 0, 0, 0)` (`0x1e09334`) → `false`.
3. **Cpp2IL** — `LevelOven.cs` (2.649 bytes, SHA `f0d67210…`, re-verificado): classe `d__14` nas linhas 31–51 (4 campos: `cookables +0x28` linha 36), factory `Cook` nas linhas 86–87, `_transparentContainer +0x20` (linha 70), `_insideLight +0x28` (linha 72), `_endCookingSound +0x38` (linha 76), `onTurnOn +0x40` (linha 77), `_isOn +0x58` (linha 80).
4. **Corrigido contra o rascunho anterior**: a janela é `0x1e09114..0x1e09358` (não `0x1e08e1c..0x1e0900c`); `IsChildOf` é `0x3cd6090` (não `0x3cd48bc`); `ParticleSystemsSetActive` é chamado em `0x1e09190` com alvo `0x1e08e54`; são **onze** sites nulos (não seis); e o `IsChildOf` compara o transform do item (x21) com o transform do **primeiro elemento** de `[container+0x28]` — não com um transform do container diretamente.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 145 instr., 580 B, arestas, 20 calls | `batch-01/sub-batch-2/020007c1/flow-census.json` + `.bin` | `48d78b7c…` / `6fda7b88…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/020007c1/move-next.asm.txt` | `7bd3f462…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelOven.cs` | `f0d67210…` |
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
- **U4** — The container's +0x28 field (name/type) and the +0x18/+0x20 slots of the object it points to — the check reads only the FIRST element of that array-like object, but what the object is is not established.
- **U5** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (145/145 endereços, 20/20 calls, 25/25 taken edges).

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
