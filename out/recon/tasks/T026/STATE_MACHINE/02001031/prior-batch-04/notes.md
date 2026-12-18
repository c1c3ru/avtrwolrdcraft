# Notas — T026/STATE_MACHINE/02001031 (sub-lote 18 do lote 4, T026)

Máquina: `<AllocateHost>d__33`, typedef 4143, token `0x02001031`,
dono `PWC.Multiplayer.MPHost`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1076 bytes, SHA `5e2592e1a66584bf4d6f5a4ad481e43c15d838c9b44000b2c9cff3f591c94c54`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **254/254 endereços alcançáveis, 51/51 calls, arestas taken idênticas (23/23)** ao `census.json` (SHA `d4587eb8d69068bb8182b0c846a7d9dd36273c20302468272a250df914c3ea2a`), RET em `0x20c967c`. O desassembly linear completo decodifica **269 instruções, 51 calls, 38 arestas taken strict (RET excluído)** — as 15 instruções além do conjunto alcançável são os stubs de landing-pad do fault handler (`0x20c9698-0x20c96d0`), alcançáveis só por arestas de exceção que o censo não recupera (divergência documentada, não contradição). Janela `0x20c9344..0x20c9778`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly (máquina async Task, sem jump table e sem yield): despacho: `ldr state` em `0x20c940c`, `cbz w8 -> 0x20c94c8` (estado 0 → resume; estado != 0, i.e. -1, → caminho inicial). Guarda lazy-init com 12 BL `0x1b886e8` em `0x20c9370-0x20c93f4` e flag em `[0x44fc000,#0xa98]`. Um único await (TaskAwaiter<Allocation>, `<>u__1` +0x30): suspensão em `0x20c9624` (state=0, AwaitUnsafeOnCompleted em `0x20c9664`), retomada em `0x20c94c8` (state=-1), conclusão com SetResult em `0x20c961c` (state=-2 em `0x20c9600`). Um único fault handler em `0x20c96d4` com 16 stubs (`0x20c9694-0x20c96d0`): SetException em `0x20c973c` ou rethrow em `0x20c9770-0x20c9774`, selecionado pelo discriminador w1 (`cmp w1,#1` em `0x20c96d8`) e pelo predicado virtual em `0x20c9700`.
3. **Efeitos medidos**: `<maxConnections>5__2` (+0x28) = 4 em `0x20c9468` (const MAX_CONNECTIONS é 3 — divergência documentada, U10); Allocation do GetResult armazenada em `_hostAllocation` (+0x78, owner.cs:95) em `0x20c9550`; valor de 16 bytes construído por `0x2e400e4` armazenado em `_serverConnections` (+0x330, owner.cs:97) em `0x20c95fc`; 5 sites cbz convergem no sink `0x1b88980` (`0x20c9680/0x20c9684/0x20c9688/0x20c968c/0x20c9690`).
4. **Com metadados em 9 das 51 calls**: Debug.Log (3 sites), String.Concat, RelayService.get_Instance, String.Format, AllocatorHandle.op_Implicit, AsyncTaskMethodBuilder.SetResult e SetException são identificados pelo censo (U2); as outras 42 calls são descrições por endereço + forma de chamada. `methods.move.file_offset` (0x20c5344) é derivado como vaddr − 16384, delta pinado pelos próprios `metadata_targets` do censo.
5. **Pending candidate**: U5 (regiões de exceção) bloqueia a certificação dos caminhos de falha — ver `pending_candidate` no result.json. O contrato certifica o conjunto limitado de efeitos e a estrutura completa em nível de instrução, NÃO o mapeamento região-protegida → stub/handler.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 254 instr. (censo), 1076 B, arestas, 51 calls (censo) | `census.json` + `census.bin` | `d4587eb8…` / `5e2592e1…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `b89b52ef…` (capstone 5.0.7) |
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

- {'detail': 'Flow census reports 254 reachable instructions (bounded_flow_only); the independent capstone disassembly of the same 1076-byte .bin decodes 269 instructions. The 15 extra instructions are fault-handler landing-pad stubs at 0x20c9698-0x20c96d0 (15 `b 0x20c96d4`), which the census could not reach because exception edges are not recovered. calls[] and the crosscheck below are therefore measured against the disassembly (51 calls, 38 strict taken edges), not the census (51 calls, 23 taken edges — the 15 extra taken edges are the unreachable `b` stubs). This is a census limitation, not a contradiction: every census address/call/edge is present in the disassembly (254/254 addresses, 51/51 calls, 23/23 taken edges, RET 0x20c967c). The 16th stub at 0x20c9694 IS census-reachable, by fallthrough after the sink BL at 0x20c9690.', 'kind': 'census_incomplete_vs_disassembly'}
- {'detail': 'The census reports exception_edges_recovered=false and lists no exception edges; the 16 landing-pad stubs at 0x20c9694-0x20c96d0 have no incoming edge in the census. Which protected region maps to which stub, and what the w1 discriminator at 0x20c96d8 means, is unknown (U5). This child is a pending candidate on that ground; see pending_candidate.', 'kind': 'exception_edges_not_recovered'}
- {'detail': '<maxConnections>5__2 (+0x28, owner.cs:48) is stored as 4 (mov w8,#4 at 0x20c9464, str at 0x20c9468) while the MAX_CONNECTIONS const is 3 (owner.cs:90). The AllocateHost .cs body is a stub, so this is not a contradiction — but the +1 (host slot?) is unexplained in this run (U10). The value 4 is also passed as x1 to the interface BLR at 0x20c94fc and as w1 to 0x2e400e4 at 0x20c95f0.', 'kind': 'unexplained_constant'}
- {'detail': 'Correction (fix-up 2026-12-12): this census DOES carry metadata_targets — 9 of the 51 calls (Debug.Log at 0x20c9440/0x20c9460/0x20c95c0, String.Concat at 0x20c9458, RelayService.get_Instance at 0x20c9470, String.Format at 0x20c95a0, AllocatorHandle.op_Implicit at 0x20c95d0, AsyncTaskMethodBuilder.SetResult at 0x20c961c, SetException at 0x20c973c). The earlier entry applying the 02000396 precedent (a sub-batch-17 child whose census genuinely had 0 metadata_targets) was wrong for this child and is replaced by this correction; methods.move.file_offset (0x20c5344) is derived as vaddr minus 16384, the delta pinned by this census's own metadata_targets (U2).', 'kind': 'census_metadata_targets_present'}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Semântica do sink 0x1b88980 (5 sites cbz → BL em 0x20c9680/0x20c9684/0x20c9688/0x20c968c/0x20c9690).
- **U2** — Alvos de call sem metadados (42 de 51): 0x1b886e8 (12 sites), 0x1b8885c (5 sites), 0x1b88980 (5 sites, U1), 0x1b88694 (2 sites), 0x1b886fc (2 sites), 0x3f939f0 (2 sites), 0x1b7ba44, 0x2fdf860, 0x2fc1134, 0x2fc1164, 0x24d005c, 0x1b88864, 0x2e400e4, 0x3f939e0, 0x1b88dac, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0 e o alvo do BLR em 0x20c94fc — e as 12 classes do lazy-init. Com metadados (9): Debug.Log (0x3ca5578, 3 sites), String.Concat (0x31d3914), RelayService.get_Instance (0x3bfb6f4), String.Format (0x31e040c), AllocatorHandle.op_Implicit (0x3a3af84), AsyncTaskMethodBuilder.SetResult (0x32849c0) e SetException (0x3284a64).
- **U3** — Semântica do scheduler de Task / sync context Unity da suspensão e retomada do await — timing, ordem de retomada, destruição do host e dispatch de conclusão não observados.
- **U4** — Corpos dos callees gerenciados; em particular o que o membro da BLR faz com maxConnections, o que 0x2e400e4 escreve no slot de 16 bytes, e o que String.Format (0x31e040c) retorna.
- **U5** — Regiões de exceção (bloqueante para os caminhos de falha): qual região protegida mapeia para qual dos 16 stubs, o que significa o discriminador w1 em 0x20c96d8, e se todo throw do corpo principal alcança o handler.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac, 0x1b88864, 0x1b7ba44.
- **U7** — Cancelamento e disposal — externos à máquina. Sem CancellationToken e sem Dispose neste struct; SetStateMachine não medido.
- **U8** — Factory, .ctor e SetStateMachine além dos stubs do .cs (owner.cs:159-160, 51, 54); state -1 após construção é convenção, não medido.
- **U9** — Dependência condicional T022/T023/T024/T025 — a certificação final depende deles; o trabalho delimitado NÃO espera a conclusão deles.
- **U10** — Valores estáticos: por que maxConnections é 4 se MAX_CONNECTIONS é 3; o que denota a constante 0x3f99d88; o que guarda o campo +0x48 do Allocation.
- **U11** — Cobertura global (1 de 449 filhos; 458 eventos; 1147 closures) e o conteúdo exato do Allocation e do valor de 16 bytes em _serverConnections.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset (e SetStateMachine, nas máquinas async) NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs quando o stub existe): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
