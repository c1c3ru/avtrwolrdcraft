# Notas — T026/STATE_MACHINE/020007c4 (sub-lote 2 do lote 1)

Máquina: `<SpawnPuddles>d__8`, typedef 1986, token `0x020007c4`,
dono `Game.Level.LevelShower`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (296 bytes, SHA `2e7277be…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **74/74 endereços alcançáveis, 10/10 calls, 7/7 taken edges idênticos** ao `flow-census/020007c4.json` (SHA `be0e9034…`). Janela `0x1e0a508..0x1e0a630`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly, relido instrução por instrução: despacho por `sub w9,w8,#1; cmp w9,#2; b.hs 0x1e0a5cc` (`0x1e0a540..0x1e0a548`) — estados 1 e 2 compartilham o bloco, estado 0 e estados > 2 vão a `0x1e0a5cc`, onde `cbnz w8,0x1e0a618` separa o estado 0 (wait 0,5 s) dos demais (`false`). Estados 1/2: `GetPuddleSpawnPoint` (`0x1e0a564`, retorno descartado — sobrescrito por `mov x0,x20` em `0x1e0a574`), `LevelSpawner.TryInstantiate(_spawner, _puddlePrefab, 0, 3, 0, out [sp,#8], 0, 0, 0)` (`0x1e0a590`) → **sempre** `WaitForSeconds(3.0f)` → estado 2, `return true` (loop 2→2 infinito; término só externo). Estado 0: `WaitForSeconds(0.5f)` (`0x1e0a5f4`) → estado 1. O estado é escrito pelo bloco de retorno compartilhado (`0x1e0a60c..0x1e0a610`: w8=1 ou 2).
3. **Cpp2IL** — `LevelShower.cs` (1.751 bytes, SHA `c60b4d1d…`, re-verificado): classe `d__8` nas linhas 6–25 (3 campos), factory `SpawnPuddles` nas linhas 64–65, `_spawner +0xA8` (linha 46), `_puddlePrefab +0xB8` (linha 50).
4. **Corrigido contra o rascunho anterior**: a janela é `0x1e0a508..0x1e0a630` (não `0x1e0a450..0x1e0a630`); há **um** guard de class-init (não três); o retorno de `TryInstantiate` é **ignorado** — não há branch sobre w0 entre a call (`0x1e0a590`) e a alocação do wait; o retorno de `GetPuddleSpawnPoint` é descartado; o estado 0 **não** checa nulo (só dois sites nulos, no bloco 1/2); e o branch que separa o wait de 0,5 s do `false` **está** pinado (`cbnz w8,0x1e0a618` em `0x1e0a5cc`) — o unknown U4 do rascunho foi removido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 74 instr., 296 B, arestas, 10 calls | `batch-01/sub-batch-2/020007c4/flow-census.json` + `.bin` | `be0e9034…` / `2e7277be…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/020007c4/move-next.asm.txt` | `dc51e72a…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelShower.cs` | `c60b4d1d…` |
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

Nenhuma divergência contra o censo: censo == desassembly (74/74 endereços, 10/10 calls, 7/7 taken edges).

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
