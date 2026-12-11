# Notas — T026/STATE_MACHINE/020007ac (sub-lote 2 do lote 1)

Máquina: `<PlaySound>d__14`, typedef 1962, token `0x020007ac`,
dono `Game.Level.LevelAppliancesMachineHelper`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (320 bytes, SHA `b6836170…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **80/80 endereços alcançáveis, 11/11 calls, 11/11 taken edges idênticos** ao `flow-census/020007ac.json` (SHA `6e4d1be9…`). Janela `0x1e0329c..0x1e033dc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T6** construída sobre esse desassembly, relido instrução por instrução: despacho `ldr w8,[x19,#0x10]` em `0x1e032d8`, `cmp #1`, `b.eq 0x1e0339c` (estado 1), `cbnz -> 0x1e033c4` (outros → `false`). Estado 0: `state=-1` (`0x1e032f0`); `this` nulo → helper; `_soundPlayer` carregado (`0x1e03300`) com guard `0x1b8885c` (`0x1e03310`); `Object.op_Equality(_soundPlayer, null)` (`0x1e03320`) → se nulo, `return false` **direto** (`tbnz 0x1e03324 -> 0x1e033c4`); `String.IsNullOrEmpty(_turnOnSoundName)` (`0x1e03330`, alvo `0x31dffdc`) → se vazio, vai ao bloco do estado 1 (`0x1e033a8`); senão `_soundPlayer` recarregado e `cbz` (`0x1e0333c`) → helper; `GameSoundPlayer.Play(_soundPlayer, _turnOnSoundName, 1.0, 0, 0)` (`0x1e03350`), `WaitForSeconds(Play_retorno_float + literal 0xb30064)` (`fadd 0x1e03378`) → 1. Estado 1: `Play(_soundPlayer, _workSoundName, 1.0, 1, 0)` (`0x1e033c0`) → `false`.
3. **Cpp2IL** — `LevelAppliancesMachineHelper.cs` (2.311 bytes, SHA `9474745d…`, re-verificado): classe `d__14` nas linhas 6–25 (3 campos), factory `PlaySound` nas linhas 78–79, `_soundPlayer +0x30` (linha 48), `_workSoundName +0x40` (linha 52), `_turnOnSoundName +0x48` (linha 54), `_turnOffSoundName +0x50` (linha 56).
4. **Corrigido contra o rascunho anterior**: a janela começa em `0x1e0329c` (não `0x1e031f4`); são **dois** guards de class-init (não quatro); `IsNullOrEmpty` é `0x31dffdc` (não `0x3ccbd90`); o `op_Equality` (`0x3ccb8d8`, `0x1e03320`) estava ausente; e o `_soundPlayer` nulo no estado 0 tem **dois** desfechos medidos — `false` direto via `op_Equality` e helper via `cbz` no recarregamento.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 80 instr., 320 B, arestas, 11 calls | `batch-01/sub-batch-2/020007ac/flow-census.json` + `.bin` | `6e4d1be9…` / `b6836170…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/020007ac/move-next.asm.txt` | `e2a8805a…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelAppliancesMachineHelper.cs` | `9474745d…` |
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
- **U4** — The literal added to the Play return float (address 0xb30064) — the exact wait duration cannot be stated.
- **U5** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U7** — Full exception regions and complete method bodies.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

Nenhuma divergência contra o censo: censo == desassembly (80/80 endereços, 11/11 calls, 11/11 taken edges).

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
