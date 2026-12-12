# Notas — T026/STATE_MACHINE/0200105b (sub-lote 19 do lote 4, T026)

Máquina: `<EnsureInitServices>d__30`, typedef 4185, token `0x0200105b`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (808 bytes, SHA `cb4680eb08a7…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **191/191 endereços alcançáveis, 40/40 calls, arestas taken idênticas (27/27, strict; RET 0x20dc864 separado)** ao `census.json` (SHA `81bfd0ba16da…`). Desassembly linear: **202 instruções, 40 calls, 38 taken strict, 1 RET**. Janela `0x20dc618..0x20dc940`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem `br`.

2. **Divergência censo vs desassembly (containment, precedente 02001033)** — o censo é um subconjunto próprio do desassembly linear: 11 instruções lineares a mais, todas `b #0x20dc89c` sem chamadas (0 chamadas lineares a mais): o slot isolado em `0x20dc6e4` (fallthrough do `b #0x20dc760` em `0x20dc6e0`) e a corrida de 10 em `0x20dc874-0x20dc898` (cada uma no fallthrough do `b` anterior; a primeira da corrida, `0x20dc870`, É alcançável pelo censo). Nenhuma tem aresta de entrada no grafo do censo: nunca executam no grafo medido. `calls[]` e o crosscheck foram reescritos contra o desassembly, não herdados do censo.

3. **Tabela de transições T0–T15** construída sobre esse desassembly (máquina async, não enumerator):

   - Despacho (re-medido, não copiado): `ldr state` em `0x20dc678` (estado em `+0x0`); `cbz -> 0x20dc6a8` (estado 0 → resume await #0); `cmp #1`, `b.ne -> 0x20dc6c0` (estado -1 e outros → entrada inicial); fallthrough estado 1 → resume await #1 (`0x20dc690`). Estados: -1 inicial, 0 suspenso no Delay, 1 suspenso no InitializeAsync, -2 concluído. Guarda lazy-init de 4 classes antes do despacho (`0x20dc63c-0x20dc660`, byte `[x20,#0xb3f]`).

   - Entrada inicial (T2/T3): `UnityServices.get_State` duas vezes; `==2` → `SetResult` (conclusão síncrona); `==1` → `Task.Delay(300)` (await #0, estado 0); senão → `InitializeAsync` (await #1, estado 1). Nomes dos membros do enum (valores 2 e 1) não recuperados (U4).

   - Resume #0 (T4): restaura o awaiter, `state=-1`, `GetResult`, volta ao segundo check. Resume #1 (T9): restaura o awaiter, `state=-1`, `GetResult`, → conclusão (T10).

   - Suspensões (T7/T8): `state=0/1`, awaiter em `<>u__1 (+0x20)` com write barrier, chamada `0x24d1058` (formato de `AwaitUnsafeOnCompleted`, sem metadados — U2), retorno.

   - Conclusão (T10): `state=-2` (`str [x19],#8`, x19 vira o endereço do builder), `SetResult`, retorno.

   - Tail (T11): região `0x20dc89c-0x20dc93c` com `SetException` (estado -2); entrada não provada (U1); cai fora da janela no fim (U5). NÃO afirmar que é o handler de catch.

   - Sumidouros (T12): 2 `cbz` → `BL 0x1b88980` (`0x20dc868`, `0x20dc86c`); efeitos desconhecidos (U1).

   - Slots mortos (T13): as 11 instruções lineares a mais, documentadas como divergência.

   - `SetStateMachine`: **não medido** (stub line 39, with a `[DebuggerHidden]` attribute on the line above). Sem `.ctor` no .cs (linhas 30–41). `Dispose`/`get_Current`/`Reset`: **não aplicáveis** (máquina async, não IEnumerator).

4. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__30` nas linhas 30–41 (3 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>u__1` +0x20; sem `<>4__this`), factory `EnsureInitServices` nas linhas 211–212 com `[AsyncStateMachine]`.

5. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine como conhecidos-porém-externos; o caminho de início **deste** filho (builder.Start) não foi medido.

## file_offset

Delta `0x4000` pinado pelos `metadata_targets` DO PRÓPRIO filho: 8 alvos distintos com `file_offset = vaddr - 0x4000` (GetResult, SetResult, get_State, InitializeAsync, GetAwaiter, IsCompleted, SetException, Delay). O `file_offset` do próprio MoveNext não é declarado pelo censo e não é afirmado aqui.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 191 instr. (censo) / 202 linear, 808 B, 40 calls | `census.json` + `census.bin` | `81bfd0ba16da…` / `cb4680eb08a7…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `039ceaddea09…` (capstone 5.0.7) |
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

- **Censo é subconjunto do desassembly**: 191 alcançáveis vs 202 lineares; 11 instruções a mais (slots `b #0x20dc89c` mortos), 0 calls a mais; todas as arestas/calls do censo estão no desassembly.
- **Entrada do tail não provada**: o tail `0x20dc89c` só é alcançável via `0x20dc870`, que por sua vez só é alcançável pelo fallthrough da chamada ao sink sob a hipótese de retorno do censo.
- **Tail cai fora da janela**: o caminho `0x20dc934` termina após o stop exclusivo `0x20dc940`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) e o mecanismo de entrada no tail `0x20dc89c`.
- **U2** — Helpers não identificados 0x24d1058 (AwaitUnsafeOnCompleted?), helpers do tail (0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0, 0x1b886fc, 0x1b88dac) e identidades das 4 classes do lazy-init.
- **U3** — Semântica do scheduler Task (timing do Delay 300ms, InitializeAsync, ordem das continuações).
- **U4** — Corpos de `get_State`, `InitializeAsync`, `Task.Delay`, `GetAwaiter`, `IsCompleted`, `GetResult`, `SetResult`, `SetException`; nomes do enum de `get_State`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina; fim do tail fora da janela.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b88980, 0x1b8885c, 0x1b886fc, 0x1b88dac.
- **U7** — Efeito do SetStateMachine, re-entrada do builder após conclusão, cancelamento da Task, destruição do host.
- **U8** — Estrutura interna da factory, .ctor e SetStateMachine além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os cinco slots e as flags `[x0+0xe0]`.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica o método async: agendamento da Task, timing do delay e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
