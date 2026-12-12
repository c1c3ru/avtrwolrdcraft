# Notas — T026/STATE_MACHINE/0200105c (sub-lote 19 do lote 4, T026)

Máquina: `<EnsureSignIn>d__34`, typedef 4186, token `0x0200105c`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1824 bytes, SHA `55fc0a654943…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **426/426 endereços alcançáveis, 82/82 calls, arestas taken idênticas (60/60, strict; RET 0x20dcd6c separado)** ao `census.json` (SHA `495cc9219e2f…`). Desassembly linear: **456 instruções, 83 calls, 85 taken strict, 1 RET**. Janela `0x20dc9a8..0x20dd0c8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem `br`.

2. **Divergência censo vs desassembly (containment, precedente 02001033)** — o censo é um subconjunto próprio do desassembly linear: 30 instruções lineares a mais (stubs de landing pad para os dois tails + 1 stub morto com chamada) e **1 call linear a mais** (`bl 0x3f939f0` em `0x20dcff0`, no stub morto). Só a primeira entrada da tabela (`0x20dcf20`) é alcançável pelo censo. `calls[]` e o crosscheck foram reescritos contra o desassembly (83 calls), não herdados do censo (82).

3. **Tabela de transições T0–T17** construída sobre esse desassembly (máquina async, não enumerator):

   - Despacho (re-medido, não copiado): `ldr state` em `0x20dca44` (estado em `+0x0`); `cbz -> 0x20dcab4` (estado 0 → resume await #0); `cmp #1`, `b.eq -> 0x20dcb54` (estado 1 → resume await #1); fallthrough estado -1 → entrada inicial (`0x20dca5c`). Estados: -1 inicial, 0 suspenso no SignUser #0, 1 suspenso no SignUser #1, -2 concluído/falho. Guarda lazy-init de 9 classes antes do despacho (`0x20dc9d0-0x20dca30`, byte `[x20,#0xb41]`).

   - Entrada inicial (T2): `AuthenticationService.get_Instance` + chamada virtual (slot 0xc, resolvida em runtime pela vtable); bit 0 set → `SetResult` (conclusão síncrona); bit 0 clear → await #0 (T5).

   - Resume #0 (T3): `GetResult`, re-check virtual (slot 0xc); bit 0 set → V4 (T8); senão → V5 (T9). Resume #1 (T4): `GetResult`, re-check virtual (slot 0xc); bit 0 clear → erro (T7); senão → V4 (T8).

   - Awaits (T5/T9): `SignUserWithCustomTokenWithAutoRefresh` nos dois awaits (#0 e #1); `GetAwaiter`/`IsCompleted`/`GetResult`; suspensões (T6/T11): `state=0/1`, awaiter em `<>u__1 (+0x28)` com write barrier, chamada `0x24d10d4` (formato de `AwaitUnsafeOnCompleted`, sem metadados — U2), retorno.

   - V4 (T8): chamada virtual (slot 0x10) retorna o player ID → `this+0x38` (`UnityServicePlayerID`, owner.cs line 174) com write barrier; `String.Concat` + `Debug.Log`; → conclusão (T10).

   - Erro (T7): `HideClickBlocker`, `ShowErrorMessageIfNoMessageActive`, `Debug.LogError`; → conclusão (T10).

   - Conclusão (T10): `state=-2` (`str [x19],#8`, x19 vira o endereço do builder), `SetResult`, retorno.

   - Tail A (T12): `0x20dcf54`, log-and-resume — `LogException` e salto para a continuação do resume #1 (`0x20dcb74`); entrada não provada (U1). Tail B (T13): `0x20dd020`, `SetException` (estado -2); entrada (movs) linear-only; corpo a partir de `0x20dd028` é alcançável pelo censo via tail A; cai fora da janela no fim (U5).

   - Sumidouros (T14): 11 `cbz` → `BL 0x1b88980` (11 calls consecutivas em `0x20dcef4-0x20dcf1c`); efeitos desconhecidos (U1).

   - Stubs mortos (T15): as 30 instruções lineares a mais, documentadas como divergência.

   - `SetStateMachine`: **não medido** (stub line 54, `[DebuggerHidden]` na linha acima). Sem `.ctor` no .cs (linhas 44–56). `Dispose`/`get_Current`/`Reset`: **não aplicáveis** (máquina async, não IEnumerator).

4. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__34` nas linhas 44–56 (4 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28), factory `EnsureSignIn` nas linhas 216–217 com `[AsyncStateMachine]`; `UnityServicePlayerID` line 174 (+0x38).

5. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine como conhecidos-porém-externos; o caminho de início **deste** filho (builder.Start) não foi medido.

## file_offset

Delta `0x4000` pinado pelos `metadata_targets` DO PRÓPRIO filho: 13 alvos distintos com `file_offset = vaddr - 0x4000` (get_Instance, SetResult, Log, SignUser, GetAwaiter, IsCompleted, GetResult, Concat, LogError, LogException, SetException, HideClickBlocker, ShowErrorMessageIfNoMessageActive). O `file_offset` do próprio MoveNext não é declarado pelo censo e não é afirmado aqui.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 426 instr. (censo) / 456 linear, 1824 B, 82/83 calls | `census.json` + `census.bin` | `495cc9219e2f…` / `55fc0a654943…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `710609bf578d…` (capstone 5.0.7) |
| Struct/campos/factory Cpp2IL | `owner.cs` | `7f4f2889580a…` |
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

- **Censo é subconjunto do desassembly**: 426 alcançáveis vs 456 lineares; 30 instruções a mais (stubs de landing pad), 1 call a mais (`bl 0x3f939f0` em `0x20dcff0`); todas as arestas/calls do censo estão no desassembly.
- **Entrada dos tails não provada**: tail A só via `0x20dcf20` (fallthrough da chamada ao sink sob hipótese de retorno); tail B sem entrada no censo (só o corpo a partir de `0x20dd028` é alcançável, via tail A).
- **Tails caem fora da janela**: o epílogo compartilhado `0x20dd0bc` termina após o stop exclusivo `0x20dd0c8`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink, 11 sites) e o mecanismo de entrada nos tails `0x20dcf54`/`0x20dd020`.
- **U2** — Helpers não identificados 0x24d10d4 (AwaitUnsafeOnCompleted?), 0x1b7ba44 (miss do lookup, 5 sites), os 5 alvos das chamadas virtuais (slots 0xc, 0xc, 0xc, 0x10, 0x46), helpers dos tails e identidades das 9 classes do lazy-init.
- **U3** — Semântica do scheduler Task (timing de rede do SignUser, ordem das continuações).
- **U4** — Corpos de `get_Instance`, `SignUserWithCustomTokenWithAutoRefresh`, `GetAwaiter`, `IsCompleted`, `GetResult`, `SetResult`, `SetException`, `Concat`, `Log`, `LogError`, `LogException`, `HideClickBlocker`, `ShowErrorMessageIfNoMessageActive`; identidades dos 5 métodos virtuais; significado do bit 0 de retorno.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina; fim dos tails fora da janela.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b88980, 0x1b8885c, 0x1b886fc, 0x1b88dac, 0x1b7ba44.
- **U7** — Efeito do SetStateMachine, re-entrada do builder após conclusão, cancelamento da Task, destruição do host.
- **U8** — Estrutura interna da factory, .ctor e SetStateMachine além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os nove slots e as flags `[x0+0xe0]`.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica o método async: agendamento da Task, timing de rede e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
