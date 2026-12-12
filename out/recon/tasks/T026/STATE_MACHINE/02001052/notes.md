# Notas — T026/STATE_MACHINE/02001052 (sub-lote 19 do lote 4, T026)

Máquina: `<HandleMoveAvatarRequest>d__7`, typedef 4176, token `0x02001052`,
dono `PWC.Multiplayer.MPMoveAvatarRequestsHandler`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (592 bytes, SHA `97d373d89bc2…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **148/148 endereços alcançáveis, 19/19 calls, arestas taken idênticas (25/25, strict; RET 0x20d9cd4 separado)** ao `census.json` (SHA `44fa3d3622fc…`). Janela `0x20d9a8c..0x20d9cdc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho (enumerator, não async): `ldr state` em `0x20d9b08`, `cmp #1` → estado 1 (`0x20d9b34`), `cbnz -> 0x20d9ca8` (qualquer outro estado → `false`); estado 0 é o fallthrough (entrada inicial). Só existem os estados 0 e 1 (sem `cmp #2`). Guarda lazy-init de 6 classes antes do despacho (`0x20d9ac0-0x20d9afc`, byte `[x20,#0xb22]`).

   - Estado 0 (`0x20d9b1c`): `state=-1`; `_isRunning=true` (`[x24,#0x18]`); entra no loop.

   - Estado 1 (`0x20d9b34`): `state=-1`; re-entra no loop (recarrega `_list`, recalcula `count-1`); `_isRunning` não é re-setado.

   - Loop (T4): índice reverso `i = size-1 .. 0` (`[list,#0x18]` como bound, `tbnz w20 bit 31` como saída); por item: fetch via helper não identificado `0x2cf044c`; `MPAvatarData` em `item+0x20` (`ldr [x22,#0x20]!`); `ApplyData` (`0x20d9ba0`); flag `[x21,#0x18]==1` → `SpawnAvatar` (`0x20d9bb8`), senão `TrySendEvent` (`0x20d9bd0`); chamada não identificada `0x2cf1f90` (`0x20d9be4`); `i--`.

   - Caminho de tempo (T5): `MPAvatarData` nulo → `Time.get_time`, idade `time - [x21,#0x28]` vs `3.0` (`WAIT_TIME`, owner.cs line 54); não expirado → item pulado neste frame (sem remoção), retentado no próximo frame.

   - Caminho expirado (T6): idade `> 3.0` → flag `==1` → `SpawnAvatar`; senão `TryCreateMPAvatarData` (`0x20d9c30`); `false` → `ToString` + `Concat` + `LogError`, volta ao compare da flag.

   - Yield (T7): saída do loop com `_size != 0`: `Current=null` (com write barrier), `state=1`, `return true`.

   - Término (T8): saída do loop com `_size == 0`: `_isRunning=false`, `return false`, estado fica `-1`.

   - Sumidouro (T9): 6 sites → `BL 0x1b88980` em `0x20d9cd8` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; `.ctor` line 36, `get_Current` lines 41 e 44, `Reset` line 47, `Dispose` line 50; propriedades `Current` lines 23 e 29, getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__7` nas linhas 17–52 (3 campos: `<>4__this` +0x20), factory `HandleMoveAvatarRequest` nas linhas 63–64 com `[IteratorStateMachine]`; `WAIT_TIME = 3` line 54, `_list` line 55, `_isRunning` line 56, `_monoBehaviour` line 57.

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## file_offset

Delta `0x4000` pinado pelos `metadata_targets` DO PRÓPRIO filho: 8 alvos com `file_offset = vaddr - 0x4000` (ApplyData, SpawnAvatar, TrySendEvent, get_time, TryCreateMPAvatarData, ToString, Concat, LogError). O `file_offset` do próprio MoveNext não é declarado pelo censo e não é afirmado aqui.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 148 instr. (censo), 592 B, arestas, 19 calls (censo) | `census.json` + `census.bin` | `44fa3d3622fc…` / `97d373d89bc2…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `bc02218f46a5…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `6e5bdd8ad936…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `9f761dc8…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos (6 sites).
- **U2** — Helpers não identificados 0x2cf044c (fetch do item), 0x2cf1f90 (pós-item, remoção não provada), 0x1b8885c (init) e identidades das 6 classes do lazy-init.
- **U3** — Semântica do scheduler Unity do yield `null` e do StartCoroutine.
- **U4** — Corpos de `ApplyData`, `SpawnAvatar`, `TrySendEvent`, `TryCreateMPAvatarData`, `get_time`, `ToString`, `Concat`, `LogError`; nomes dos campos de `MPMoveAvatarCollectedData`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b88980 (sink), 0x1b8885c (init).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui. `_isRunning` fica `true` se a coroutine for parada externamente.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os seis slots ([0x41cb000+0x750/0x758/0x760/0x768], [0x41ae000+0xf0], [0x41ac000+0xae8]) e a flag `[x8+0xe0]`.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
