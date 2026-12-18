# Notas — T026/STATE_MACHINE/02001032 (sub-lote 18 do lote 4, T026)

Máquina: `<GetJoinCode>d__35`, typedef 4144, token `0x02001032`,
dono `PWC.Multiplayer.MPHost`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1172 bytes, SHA `52d66ecf14e6ec24d6fd1f980af0ae8265438f248c350ca74f9b4ce5c29ae72f`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **274/274 endereços alcançáveis, 57/57 calls, arestas taken idênticas (31/31)** ao `census.json` (SHA `aae160ebfe115b0cc3923ebc3496c69109eef3667bc8b6d489e9a4a8a99d73ce`), RET em `0x20c9a70`. O desassembly linear completo decodifica **293 instruções, 58 calls, 43 arestas taken strict (RET excluído)** — as 19 instruções além do conjunto alcançável são os stubs de landing-pad dos dois fault handlers (`0x20c9a88-0x20c9aac`, `0x20c9ab4`, `0x20c9ba0-0x20c9bc4`), alcançáveis só por arestas de exceção que o censo não recupera (divergência documentada, não contradição); a call extra é BL `0x3f939f0` em `0x20c9bb8`, dentro da região de stubs. Janela `0x20c97e0..0x20c9c74`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly (máquina async Task<String>, sem jump table e sem yield): despacho: `ldr state` em `0x20c988c`, `cbz w8 -> 0x20c992c` (estado 0 → resume; estado != 0, i.e. -1, → caminho inicial). Guarda lazy-init com 10 BL `0x1b886e8` em `0x20c9808-0x20c9874` e flag em `[0x44fc000,#0xa9a]`. Um único await (TaskAwaiter<String>, `<>u__1` +0x28): suspensão em `0x20c9a1c` (state=0, AwaitUnsafeOnCompleted em `0x20c9a5c`), retomada em `0x20c992c` (state=-1), conclusão com SetResult em `0x20c9a14` (state=-2 em `0x20c99ec`). Dois fault handlers: handler 1 (Relay catch) em `0x20c9ab8` — extrai código/mensagem da exceção por duas chamadas virtuais (`vtable+0x188`/`+0x1b8`), concatena (String.Concat 3-param, metadados), LogError, e completa a Task com null no ponto compartilhado `0x20c99e8`; handler 2 (general catch) em `0x20c9bc8` — SetException em `0x20c9c38`. Ambos compartilham a cauda wrapper+rethrow em `0x20c9c60-0x20c9c70`.
3. **Efeitos medidos**: nenhum campo do host é escrito por esta máquina — `_hostAllocation` (+0x78, owner.cs:95) é só lido (em `0x20c98d0`); o join code sai pela Task<String>, não por campo. 5 sites cbz convergem no sink `0x1b88980` (`0x20c9a74/0x20c9a78/0x20c9a7c/0x20c9a80/0x20c9b98`). Seis calls trazem metadados do censo (Debug.Log ×2, get_Instance, Concat ×2, LogError); o delta file_offset é 16384 uniforme, então `methods.move.file_offset` é `0x20c57e0`.
4. **Pending candidate**: U5 (regiões de exceção) bloqueia a certificação dos caminhos de falha — ver `pending_candidate` no result.json. O contrato certifica o conjunto limitado de efeitos e a estrutura completa em nível de instrução, NÃO o mapeamento região-protegida → stub/handler.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 274 instr. (censo), 1172 B, arestas, 57 calls (censo) | `census.json` + `census.bin` | `aae160eb…` / `52d66ecf…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `63e58424…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ba5e6330…` |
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

- {'detail': 'Flow census reports 274 reachable instructions (bounded_flow_only); the independent capstone disassembly of the same 1172-byte .bin decodes 293 instructions. The 19 extra instructions are fault-handler landing-pad stub-region instructions at 0x20c9a88-0x20c9aac (10), 0x20c9ab4 (1) and 0x20c9ba0-0x20c9bc4 (8, excluding the reachable 0x20c9ba8 and 0x20c9bac in that span), which the census could not reach because exception edges are not recovered. calls[] and the crosscheck below are therefore measured against the disassembly (58 calls, 43 strict taken edges), not the census (57 calls, 31 taken edges — the 12 extra taken edges are the unreachable `b` stubs, and the 1 extra call is BL 0x3f939f0 at 0x20c9bb8 inside the stub region). This is a census limitation, not a contradiction: every census address/call/edge is present in the disassembly (274/274 addresses, 57/57 calls, 31/31 taken edges, RET 0x20c9a70). Unlike the siblings, the census DOES model part of the mid-entry region: the chain 0x20c9b98 (sink BL, cbz target) -> 0x20c9b9c -> 0x20c9ba8 -> 0x20c9ab0 -> 0x20c9bc8 is census-reachable, and both handler bodies (0x20c9ab8-0x20c9b94 and 0x20c9bc8-0x20c9c70) are census-reachable; only the stub instructions themselves lie outside.', 'kind': 'census_incomplete_vs_disassembly'}
- {'detail': "The census reports exception_edges_recovered=false and lists no exception edges; the 19 landing-pad stubs have no incoming edge in the census (the 2 reachable stubs 0x20c9a84 and 0x20c9ab0 are reached only by the census's may-return fallthrough model after sink BLs, not by exception edges). Which protected region maps to which stub, and which handler each region uses, is unknown (U5). This child is a pending candidate on that ground; see pending_candidate.", 'kind': 'exception_edges_not_recovered'}
- {'detail': 'Measured structure, not a contradiction: the success path and handler 1 share the completion point at 0x20c99e8 (state=-2, SetResult-shaped 0x307bb90 — with the join-code string on success, with null on the handled Relay failure via b 0x20c99e8 at 0x20c9b70); both handlers share the wrapper-build + rethrow tail at 0x20c9c60-0x20c9c70 (handler 1 via b 0x20c9c60 at 0x20c9b94, handler 2 via fallthrough from 0x20c9c5c and via b.ne 0x20c9bcc -> 0x20c9c68). The two handlers are selected by different discriminators: handler 1 compares w1 against the immediate 1 (cmp w1,#1 at 0x20c9abc), handler 2 compares w1 against w22 (cmp w1,w22 at 0x20c9bc8).', 'kind': 'shared_completion_and_rethrow_tails'}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Semântica do sink 0x1b88980 (5 sites cbz → BL em 0x20c9a74/0x20c9a78/0x20c9a7c/0x20c9a80/0x20c9b98).
- **U2** — Alvos de call sem metadados (51 de 57 calls do censo; com metadados só Debug.Log, get_Instance, Concat ×2 e LogError): 0x1b886e8, 0x1b8885c, 0x1b7ba44, 0x2fdf860, 0x2fc1134, 0x2fc1164, 0x23f5f24, 0x307bb90, 0x307bdc0, 0x1b88694, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0, 0x1b886fc, 0x1b88dac, 0x1b88980 e os alvos dos 3 BLR, e as 10 classes do lazy-init.
- **U3** — Semântica do scheduler de Task / sync context Unity da suspensão e retomada do await — timing, ordem de retomada, destruição do host e dispatch de conclusão não observados.
- **U4** — Corpos dos callees gerenciados; em particular o que o membro da BLR faz com as duas palavras de _hostAllocation+0x10, o que as duas chamadas virtuais da exceção retornam, e o que SetResult/SetException fazem com o terceiro argumento.
- **U5** — Regiões de exceção (bloqueante para os caminhos de falha): qual região protegida mapeia para qual das 24 instruções de stub (19 fora do conjunto alcançável do censo), o que significa o par discriminador w1/w22, e se todo throw do corpo principal alcança um handler.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac, 0x1b7ba44.
- **U7** — Cancelamento e disposal — externos à máquina. Sem CancellationToken e sem Dispose neste struct; SetStateMachine não medido.
- **U8** — Factory, .ctor e SetStateMachine além dos stubs do .cs (owner.cs:181-182, 66, 69); state -1 após construção é convenção, não medido.
- **U9** — Dependência condicional T022/T023/T024/T025 — a certificação final depende deles; o trabalho delimitado NÃO espera a conclusão deles.
- **U10** — Valores estáticos: as duas palavras em [_hostAllocation,#0x10]; o +1 no cálculo do slot da interface; a constante 0x3f99d88; o que retornam as virtuais em vtable+0x188/+0x1b8.
- **U11** — Cobertura global (1 de 449 filhos; 458 eventos; 1147 closures).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset (e SetStateMachine, nas máquinas async) NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs quando o stub existe): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
