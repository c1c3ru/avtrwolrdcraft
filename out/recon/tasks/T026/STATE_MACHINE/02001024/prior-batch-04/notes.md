# Notas — T026/STATE_MACHINE/02001024 (sub-lote 18 do lote 4, T026)

Máquina: `<InitInternal>d__16`, typedef 4130, token `0x02001024`,
dono `PWC.Multiplayer.MPClient`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (648 bytes, SHA `1bb0892a112599cac7bdb7fe04d5c30bc87345b9ed15c4fb973aa528d3d61cbf`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **154/154 endereços alcançáveis, 31/31 calls, arestas taken idênticas (20/20)** ao `census.json` (SHA `2371c47c82483abe4471a5122f2c78dcf25f81e65344f640dbba94f14d638355`), RET em `0x20c4c58`. O desassembly linear completo decodifica **162 instruções, 31 calls, 28 arestas taken strict (RET excluído)** — as 8 instruções além do conjunto alcançável são os stubs `b 0x20c4c90` do fault handler (`0x20c4c70-0x20c4c8c`), alcançáveis só por arestas de exceção que o censo não recupera (divergência documentada, não contradição). Janela `0x20c4aac..0x20c4d34`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly (máquina async, sem jump table e sem yield): despacho: `ldr state` em `0x20c4afc`, `cbz w8 -> 0x20c4b84` (estado 0 → resume; estado != 0, i.e. -1, → caminho inicial). Guarda lazy-init de 3 classes antes do despacho (`0x20c4ad0-0x20c4ae8`). Estado 0 (`0x20c4b0c`): `InitInternal` base em `0x20c4b18`, `GetAwaiter` em `0x20c4b24`, `get_IsCompleted` em `0x20c4b34` → completo: `GetResult` (T4); incompleto: `state=0`, awaiter em `<>u__1` (+0x28), `AwaitUnsafeOnCompleted` (`0x24d0e68` em `0x20c4b7c`), retorno suspenso. Resume (`0x20c4b84`): awaiter restaurado, `<>u__1=null`, `state=-1`, `GetResult` em `0x20c4ba0`. Pós-await (`0x20c4ba4`): `get_Instance` em `0x20c4ba8`, loop de dispatch de interface (`0x20c4bb4-0x20c4bf8`), `blr x8` em `0x20c4c14`; bit 0 do resultado → `IsReady=1` (`0x20c4c24`); `state=-2`, `SetResult` em `0x20c4c48`. Sumidouros: 4 `cbz` → `BL 0x1b88980` em `0x20c4c5c/0x20c4c60/0x20c4c64/0x20c4c68`. Fault handler (`0x20c4c90`): 9 stubs `b 0x20c4c90` (`0x20c4c6c-0x20c4c8c`); `w1==1` → processa e `SetException` em `0x20c4cf8` (`state=-2`); senão rethrow (`0x1c4d150`/`0x1914dc0` em `0x20c4d2c/0x20c4d30`). `SetStateMachine`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linha 16; sem stub de .ctor no .cs).
3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__16` nas linhas 6–18 (4 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28), factory `InitInternal` nas linhas 98–99 com `[AsyncStateMachine]`; `IsReady` +0x324 (linha 42). O mesmo arquivo contém a máquina irmã `<JoinHost>d__17` (linhas 20–35), que NÃO é este filho.
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido (método async Task, não coroutine).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 154 instr. (censo), 648 B, arestas, 31 calls (censo) | `census.json` + `census.bin` | `2371c47c…` / `1bb0892a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `55fe63d1…` (capstone 5.0.7) |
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

- {'detail': 'Flow census reports 154 reachable instructions (bounded_flow_only); the independent capstone disassembly of the same 648-byte .bin decodes 162 instructions. The 8 extra instructions are the `b 0x20c4c90` fault-handler landing-pad stubs at 0x20c4c70-0x20c4c8c, which the census could not reach because exception edges are not recovered. calls[] and the crosscheck below are therefore measured against the disassembly (31 calls, 28 strict taken edges), not the census (31 calls, 20 taken edges — the 8 extra taken edges are exactly those stubs). This is a census limitation, not a contradiction: every census address/call/edge is present in the disassembly (154/154 addresses, 31/31 calls, 20/20 taken edges, RET 0x20c4c58).', 'kind': 'census_incomplete_vs_disassembly'}
- {'detail': 'The census reports exception_edges_recovered=false and lists no exception edges; the 9 landing-pad stubs at 0x20c4c6c-0x20c4c8c (all `b 0x20c4c90`) have no incoming edge in the census. Which protected region maps to which stub is unknown (U5). This child is a pending candidate on that ground; see pending_candidate.', 'kind': 'exception_edges_not_recovered'}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Semântica do sink 0x1b88980 (4 sites cbz → BL em 0x20c4c5c/0x20c4c60/0x20c4c64/0x20c4c68).
- **U2** — Alvos de call sem metadados (0x24d0e68, 0x1b7ba44, alvo do BLR, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0, 0x1b886fc, 0x1b88dac), o guard 0x1b8885c e as 3 classes do lazy-init.
- **U3** — Semântica do scheduler de Task / sync context Unity da suspensão e retomada do await — timing, ordem de retomada, destruição do host e cancelamento não observados.
- **U4** — Corpos dos callees gerenciados; em particular o que o membro do BLR testa (bit 0 → IsReady) e o que o InitInternal base faz.
- **U5** — Regiões de exceção (bloqueante para o caminho de falha): qual região protegida mapeia para qual dos 9 stubs de landing-pad; se todo throw alcança SetException.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac.
- **U7** — Cancelamento e disposal — externos à máquina. Sem CancellationToken e sem Dispose neste struct; SetStateMachine não medido.
- **U8** — Estrutura interna de factory, .ctor e SetStateMachine além dos stubs; se a factory passa estado 0, como a Task é iniciada, o que SetStateMachine faz.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final depende delas e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados.
- **U10** — Identidades e valores estáticos: qual membro do AuthenticationService o BLR invoca, o que a constante 0x3f99d88 denota, classes do lazy-init.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset (e SetStateMachine, nas máquinas async) NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs quando o stub existe): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
