# Notas — T026/STATE_MACHINE/0200105f (sub-lote 19 do lote 4, T026)

Máquina: `<SendMessagesForUser>d__27`, typedef 4189, token `0x0200105f`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (420 bytes, SHA `{BIN_SHA[:12]}…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **105/105 endereços alcançáveis, 15/15 calls, arestas taken idênticas (17/17, strict; RET 0x20dd82c separado)** ao `census.json` (SHA `{CENSUS_JSON_SHA[:12]}…`). Janela `0x20dd690..0x20dd834`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x20dd6e0`, `sub #1`, `cmp #2`, `b.hs 0x20dd704` (state-1 unsigned >= 2); em `0x20dd704`, `cbnz w8 -> 0x20dd7e8` (qualquer estado exceto 0 → `false`). Estados 1 e 2 retomam no frame check; estado 0 segue o caminho inicial. Guarda lazy-init de 4 classes antes do despacho (`0x20dd6b0-0x20dd6d4`, byte `[x20,#0xb46]`).

   - Estado 0 (`0x20dd708`): `state=-1`; null-checks em `this` e `_runningQueues`; `Add playerUID` em `0x20dd72c` (helper não identificado 0x2b543f0); entra no loop de fila (`0x20dd7b8`).

   - Estados 1/2 (`0x20dd6f4`): `state=-1`; null-check em `this`; retomam no frame check (`0x20dd768`).

   - Frame check (`0x20dd768`): `_lastSentMessageFrame` vs `Time.frameCount` (`0x20dd770`); igual → yield null, estado 2 (T7). Diferente → envio virtual `BLR x8` em `0x20dd798`, `_lastSentMessageFrame = frameCount`, `<message>5__2 = null`, volta ao loop.

   - Loop de fila (`0x20dd7b8`): `count (+0x20) > 0` → dequeue em `0x20dd740` (helper não identificado 0x2ec0dbc); `wait != null` → yield wait, estado 1 (T8); `wait == null` → frame check. `count == 0` → `Remove playerUID` em `0x20dd7e4` (helper não identificado 0x2b53ab4) e `return false` (T6, único término normal).

   - Sumidouro (T9): 7 sites → `BL 0x1b88980` em `0x20dd830` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 90–128; getters com hint `//Length: 8` nas linhas 102, 108 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__27` nas linhas 90–128 (6 campos: `<>4__this` +0x20, `playerUID` +0x28, `messagesQueue` +0x30, `<message>5__2` +0x38), factory `SendMessagesForUser` nas linhas 238–239 com `[IteratorStateMachine]`; `Message` (wait +0x10, bytes +0x18, uids +0x20) nas linhas 156–162; `_runningQueues` +0x20 na linha 168, `_lastSentMessageFrame` +0x30 na linha 170.

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **file_offset** — MoveNext `0x20d9690` = vaddr `0x20dd690` menos 0x4000, delta pinado pelos metadata_targets DO PRÓPRIO filho: `UnityEngine.Time.get_frameCount` vaddr `0x3cd1c3c` → file_offset `0x3ccdc3c` (censo, calls em `0x20dd770`/`0x20dd7a0`). Não copiado de irmão; não provado por ELF header (libil2cpp.so ausente).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 105 instr. (censo), 420 B, arestas, 15 calls (censo) | `census.json` + `census.bin` | `{CENSUS_JSON_SHA[:12]}…` / `{BIN_SHA[:12]}…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `{ASM_SHA[:12]}…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `{OWNER_SHA[:12]}…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `{SPEC_SHA[:12]}…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos (7 sites).
- **U2** — Helpers não identificados 0x2b543f0 (Add), 0x2ec0dbc (Dequeue), 0x2b53ab4 (Remove), o alvo do BLR de envio virtual e as identidades das 4 classes do lazy-init.
- **U3** — Semântica do scheduler Unity do yield `WaitForSecondsRealtime` e do StartCoroutine.
- **U4** — Corpos de `get_frameCount`, dos helpers Add/Dequeue/Remove, do alvo do envio virtual; identidade exata do campo +0x20 (count) e da duração do `WaitForSecondsRealtime`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui. A entrada em `_runningQueues` só é removida no término normal; parada no meio do caminho deixa a entrada (limpeza desconhecida).
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os 4 slots ([0x41b2000+0xdd8], [0x41ca000+0xc38], [0x41cb000+0x9c8], [0x41cb000+0x9d0]) lidos como class pointers e, dereferenciados, como method pointers.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
