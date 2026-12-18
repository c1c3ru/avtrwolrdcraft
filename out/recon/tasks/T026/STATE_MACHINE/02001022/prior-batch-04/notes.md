# Notas — T026/STATE_MACHINE/02001022 (sub-lote 18 do lote 4, T026)

Máquina: `<HandleChangeSceneRequest>d__8`, typedef 4128, token `0x02001022`,
dono `PWC.Multiplayer.MPChangeSceneRequestsHandler`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (956 bytes, SHA `7ed71f8c5be72c53c0f12763eb497936d9f2e00bb9a8861659632d20f6a53482`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **52/52 endereços alcançáveis, 9/9 calls, arestas taken idênticas (3/3)** ao `census.json` (SHA `e127fcc47c9b142e586b42e0300172e58bdcd96dd2352e6d975c193cf51122e8`), RET em `0x20c3a58`. O desassembly linear completo decodifica **239 instruções, 31 calls, 40 arestas taken strict (RET excluído)** — as 187 instruções além do conjunto alcançável são os blocos de case da jump table, que o censo não alcança além do `br x10` em `0x20c3770` (divergência documentada, não contradição). Janela `0x20c36bc..0x20c3a78`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T14** construída sobre esse desassembly: despacho por jump table: `ldr state` em `0x20c374c`, `cmp #4` → `b.hi 0x20c37ac` (estado > 4 → `false`); tabela em `0xb55ad2`, base de case `0x20c3774`, `br x10` em `0x20c3770` — mapeamento estado→bloco DESCONHECIDO (U1). Guarda lazy-init de 9 classes antes do despacho (`0x20c36e0-0x20c3740`) + 1 no caminho compartilhado (`0x20c3950`). Bloco A (`0x20c3774`): `state=-1`, `_isRunning=1`, aloca + helper `0x2b5a3bc`, junta ao take-next. Bloco B (`0x20c37b4`): `state=-1`, gate `0x20c3240` → timer (T5) ou scene-start (T8). Bloco C (`0x20c37dc`): `state=-1`, delta `0x3cd1aec` vs limite 30.0 → log ou yield 2 ou scene-start. Bloco D (`0x20c3840`): `state=-1`, `<innerTimer> += 0x3cd1b3c()` vs limite 10.0 → wait (T9) ou log + yield 4. Bloco E (`0x20c3880`): `<data>=null`, `state=-1`, junta ao take-next. Take-next (`0x20c389c`): lista vazia → `_isRunning=0`, `false`; senão `<data>=_list[0]`, `Current=null`, `state=1`, `true`. Scene-start (`0x20c38f8`): `0x20c2c2c(...)`, `<innerTimer>=0`. Wait (`0x20c393c`): poll `0x20d3950` → `false` yield 3, `true` yield 4. Yields 1/2/3/4 todos com `Current=null`. Sumidouro: 12 `cbz` + 1 `b` → `BL 0x1b88980` em `0x20c3a74` (última instrução da janela); efeitos desconhecidos (U1). `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 49–63; getters com hint `//Length: 8` nas linhas 39/45 — hint, não corpo medido).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 28–65 (5 campos: `<>4__this` +0x20, `<data>5__2` +0x28, `<innerTimer>5__3` +0x30), factory `HandleChangeSceneRequest` nas linhas 79–80 com `[IteratorStateMachine]`; constantes `MAX_WAIT_FOR_DATA_TIME = 30` (linha 67) e `MAX_WAIT_FOR_SCENE_LOAD_TIME = 10` (linha 68), `_list` +0x10 (linha 69), `_isRunning` +0x18 (linha 70); display classes `<>c__DisplayClass10_0` (linhas 6–14) e `<>c__DisplayClass7_0` (linhas 17–25).
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 52 instr. (censo), 956 B, arestas, 9 calls (censo) | `census.json` + `census.bin` | `e127fcc4…` / `7ed71f8c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `afe558ce…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `74bee0fc…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, baixado da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- {'detail': 'Flow census reports 52 reachable instructions (bounded_flow_only); the independent capstone disassembly of the same 956-byte .bin decodes 239 instructions. The 187 extra instructions are the jump-table case blocks, the shared take-next/scene-start/wait blocks, the yield blocks and the null-failure sink that the census could not reach past the indirect BR at 0x20c3770. calls[] and the crosscheck below are therefore measured against the disassembly (31 calls, 40 strict taken edges), not the census (9 calls, 3 taken edges). This is a census limitation, not a contradiction: every census address/call/edge is present in the disassembly (52/52 addresses, 9/9 calls, 3/3 taken edges, RET 0x20c3a58).', 'kind': 'census_incomplete_vs_disassembly'}
- {'detail': 'The dispatch jump table at 0xb55ad2 (5 bytes, states 0-4) is not in the repo and not in the census .bin; the state->case-block mapping is unknown (U1). This child is a pending candidate on that ground; see pending_candidate.', 'kind': 'jump_table_unreadable'}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Jump-table mapping (bloqueante): qual estado 0–4 mapeia para qual bloco de case (0x20c3774, 0x20c37b4, 0x20c37dc, 0x20c3840, 0x20c3880) — 5 bytes em 0xb55ad2, fora do repo; mais a semântica do sink 0x1b88980.
- **U2** — Alvos de call sem metadados (0x2b5a3bc, 0x20c3240, 0x3cd1aec, 0x3cd1b3c, 0x3ca5578, 0x2cf044c, 0x20c2c2c, 0x20d3950, 0x31dfa68, 0x2cf1f90), o guard 0x1b8885c e as identidades das 10 classes do lazy-init.
- **U3** — Semântica do scheduler Unity de `yield return null` e StartCoroutine — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados; em particular a fonte de tempo dos dois floats, o que 0x20c3240/0x20d3950 testam e o que 0x20c2c2c faz com os argumentos de cena.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina (só MoveNext foi medido, e só dentro da janela).
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b8885c (guard).
- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos à máquina. Dispose NÃO pode ser afirmado como noop aqui. _isRunning, <data>, <innerTimer> e a lista ficam no lugar em todos os caminhos de saída.
- **U8** — Estrutura interna de factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa, o que get_Current retorna, se Reset lança, e como a coroutine é iniciada.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final depende delas e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados.
- **U10** — Identidades e valores estáticos: classes do lazy-init, campos de MPChangeSceneCollectedData (+0x10/+0x18/+0x1c/+0x20/+0x28/+0x38), textos dos logs.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset (e SetStateMachine, nas máquinas async) NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs quando o stub existe): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
