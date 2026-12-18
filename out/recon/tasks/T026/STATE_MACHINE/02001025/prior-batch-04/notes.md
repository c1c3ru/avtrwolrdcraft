# Notas — T026/STATE_MACHINE/02001025 (sub-lote 18 do lote 4, T026)

Máquina: `<JoinHost>d__17`, typedef 4131, token `0x02001025`,
dono `PWC.Multiplayer.MPClient`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1572 bytes, SHA `d09f982cdef42730b0895fe826214bd23552174f15e441d8c315db1f6395a270`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **370/370 endereços alcançáveis, 76/76 calls, arestas taken idênticas (42/42)** ao `census.json` (SHA `9a66bc91c83618e3246262d13671f5916f55820bede12205685da9b2f0853343`), RET em `0x20c5124`. O desassembly linear completo decodifica **393 instruções, 77 calls, 62 arestas taken strict (RET excluído)** — as 23 instruções além do conjunto alcançável são os stubs de landing-pad dos dois fault handlers (`0x20c5174-0x20c51ac` e `0x20c5310-0x20c532c`), alcançáveis só por arestas de exceção que o censo não recupera (divergência documentada, não contradição). Janela `0x20c4d9c..0x20c53c0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly (máquina async void, sem jump table e sem yield): despacho: `ldr state` em `0x20c4e5c`, `cbz w8 -> 0x20c4ee4` (estado 0 → resume; estado != 0, i.e. -1, → caminho inicial). Guarda lazy-init de 12 classes antes do despacho (`0x20c4dc4-0x20c4e48`). Estado 0: `IsReady` (`0x20c4e6c`) → não-pronto: erro (T6); `joinCode` vazio (`IsNullOrEmpty` em `0x20c4e7c`) → erro (T6); senão Relay: `get_Instance` em `0x20c4f60`, dispatch de interface, `blr` em `0x20c4fd4`, `GetAwaiter` (`0x2fdf860`) / `get_IsCompleted` (`0x2fc1134`) → completo: `GetResult` (`0x2fc1164`); incompleto: `state=0`, awaiter em `<>u__1` (+0x40), `AwaitUnsafeOnCompleted` (`0x24de348` em `0x20c5158`), retorno suspenso. Resume (`0x20c4ee4`): awaiter restaurado, `<>u__1=null`, `state=-1`, `GetResult` → `_clientAllocation` (+0x60), `Guid.ToString` + `Concat` + `Log`, `BindClientToRelay`, `ConnectClient`, joinCode em +0x48, `onFinish(true)`, `SetResult` (`0x3284328` em `0x20c5110`). Erros (T6): `LogError` + `ShowError` + `onFinish(false)` → `SetResult`. Fault handler 1 (`0x20c51b0`, Relay catch): código de erro 0x3a99/0x3aa1 → `ShowError`, 2 calls virtuais na exceção, `Concat` + `LogError`, `onFinish(false)` → `SetResult` (não falha o método). Fault handler 2 (`0x20c5330`, catch geral): `SetException` (`0x3284498` em `0x20c5384`, `state=-2`) ou rethrow. Sumidouros: 5 `cbz` → `BL 0x1b88980` em `0x20c5160/0x20c5164/0x20c5168/0x20c516c/0x20c5308`. `SetStateMachine`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linha 33; sem stub de .ctor no .cs).
3. **Cpp2IL** — `owner.cs` (re-verificado, mesmo arquivo do filho 02001024): struct `d__17` nas linhas 20–35 (6 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x28, `onFinish` +0x30, `joinCode` +0x38, `<>u__1` +0x40), factory `JoinHost` nas linhas 101–102 com `[AsyncStateMachine]`; `_clientAllocation` +0x60 (linha 37), `IsReady` +0x324 (linha 42).
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido (método async void, não coroutine).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 370 instr. (censo), 1572 B, arestas, 76 calls (censo) | `census.json` + `census.bin` | `9a66bc91…` / `d09f982c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `7d475485…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `1ee689d4…` |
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

- {'detail': 'Flow census reports 370 reachable instructions (bounded_flow_only); the independent capstone disassembly of the same 1572-byte .bin decodes 393 instructions. The 23 extra instructions are fault-handler landing-pad stubs at 0x20c5174-0x20c51ac (15) and 0x20c5310-0x20c532c (8), which the census could not reach because exception edges are not recovered. calls[] and the crosscheck below are therefore measured against the disassembly (77 calls, 62 strict taken edges), not the census (76 calls, 42 taken edges — the 20 extra taken edges are the unreachable `b` stubs, and the 1 extra call is BL 0x3f939f0 at 0x20c5324 inside the stub region). This is a census limitation, not a contradiction: every census address/call/edge is present in the disassembly (370/370 addresses, 76/76 calls, 42/42 taken edges, RET 0x20c5124).', 'kind': 'census_incomplete_vs_disassembly'}
- {'detail': 'The census reports exception_edges_recovered=false and lists no exception edges; the 22 landing-pad stubs (14 `b 0x20c51b0` to handler 1 at 0x20c51b0: 13 outside the census reachable set + 1 reachable at 0x20c5170; 7 `b 0x20c5330` to handler 2 at 0x20c5330: 6 outside + 1 reachable at 0x20c530c; plus 1 mid-entry into handler 2 at 0x20c531c (0x20c531c-0x20c5328)) have no incoming edge in the census. Which protected region maps to which stub, and which handler each region uses, is unknown (U5). This child is a pending candidate on that ground; see pending_candidate.', 'kind': 'exception_edges_not_recovered'}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Semântica do sink 0x1b88980 (5 sites cbz → BL em 0x20c5160/0x20c5164/0x20c5168/0x20c516c/0x20c5308).
- **U2** — Alvos de call sem metadados (0x2fdf860, 0x2fc1134, 0x2fc1164, 0x24de348, 0x1b7ba44, alvos dos 8 BLR, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0, 0x1b886fc, 0x1b88dac), o guard 0x1b8885c e as 12 classes do lazy-init.
- **U3** — Semântica do scheduler de Task / sync context Unity da suspensão e retomada do await — timing, ordem de retomada, destruição do host e dispatch do onFinish não observados.
- **U4** — Corpos dos callees gerenciados; em particular o que o membro Relay do BLR faz com o join code, o que os dois BLR da exceção retornam, e o que BindClientToRelay/ConnectClient alteram.
- **U5** — Regiões de exceção (bloqueante para os caminhos de falha): qual região protegida mapeia para qual dos 22 stubs, e qual dos dois handlers cada região usa.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac.
- **U7** — Cancelamento e disposal — externos à máquina. Sem CancellationToken e sem Dispose neste struct; SetStateMachine não medido; onFinish NÃO é invocado no caminho SetException.
- **U8** — Estrutura interna de factory, .ctor e SetStateMachine além dos stubs; se a factory passa estado 0, como o método async void é iniciado, o que SetStateMachine faz.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final depende delas e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados.
- **U10** — Identidades e valores estáticos: qual membro Relay o BLR invoca, o que os códigos 0x3a99/0x3aa1 denotam, o que o campo +0x48 contém, o que a constante 0x3f99d88 denota, classes do lazy-init.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset (e SetStateMachine, nas máquinas async) NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs quando o stub existe): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
