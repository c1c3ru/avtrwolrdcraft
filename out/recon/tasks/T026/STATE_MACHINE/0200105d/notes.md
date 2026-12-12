# Notas — T026/STATE_MACHINE/0200105d (sub-lote 19 do lote 4, T026)

Máquina: `<Init>d__22`, typedef 4187, token `0x0200105d`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (580 bytes, SHA `98a8c67da2e6…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **138/138 endereços alcançáveis, 26/26 calls, arestas taken idênticas (16/16, strict; RET 0x20dd2b8 separado)** ao `census.json` (SHA `dadfb1e627ba…`). Desassembly linear: **145 instruções, 26 calls, 23 taken strict, 1 RET**. Janela `0x20dd130..0x20dd374`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem `br`.

2. **Divergência censo vs desassembly (containment, precedente 02001033)** — o censo é um subconjunto próprio do desassembly linear: 7 instruções lineares a mais (stubs de landing pad para o tail único, `0x20dd2cc-0x20dd2e4`, todos `b #0x20dd2e8`) e **0 calls lineares a mais**. Só a primeira entrada da tabela (`0x20dd2c8`) é alcançável pelo censo. `calls[]` e o crosscheck foram reescritos contra o desassembly (26 calls).

3. **Tabela de transições T0–T11** construída sobre esse desassembly (máquina async VOID, `AsyncVoidMethodBuilder` — não enumerator, não Task):

   - Despacho (re-medido, não copiado): `ldr state` em `0x20dd170` (estado em `+0x0`); `cbz -> 0x20dd1e4` (estado 0 → resume); fallthrough estado -1 → entrada inicial (`0x20dd178`). Estados: -1 inicial, 0 suspenso no único await, -2 concluído/falho. Guarda lazy-init de 2 classes antes do despacho (`0x20dd154`, `0x20dd160`, byte `[x20,#0xb43]`).

   - Entrada inicial (T2): chamada virtual em `this` (vtable `+0x178`, `blr` em `0x20dd188`) retornando a Task aguardada; `GetAwaiter`/`IsCompleted`; `tbnz -> 0x20dd1f8` (continuação do resume) se já concluída; senão suspensão (T3).

   - Suspensão (T3): `state=0`, awaiter em `<>u__1 (+0x38)` com write barrier, chamada `0x24e1480` (formato de `AwaitUnsafeOnCompleted`, sem metadados — U2), retorno.

   - Resume (T4): restaura + limpa o awaiter, `state=-1`, `GetResult`; `onFinish` nulo → conclusão (T7); senão → invocação (T5).

   - Invocação (T5): `get_Instance` + chamada virtual (slot 0xc); `onFinish` (`Action<Boolean>`) invocado via delegate (`blr` em `0x20dd294`) com o bit 0 do resultado; → conclusão (T7).

   - Conclusão (T7): `state=-2` (`str [x19],#8`, x19 vira o endereço do builder), `SetResult` (`AsyncVoidMethodBuilder`), retorno.

   - Tail (T6): `0x20dd2e8`, `SetException` (estado -2); entrada não provada (U1); cai fora da janela no fim (U5).

   - Sumidouros (T8): 3 `cbz` → `BL 0x1b88980` (3 calls consecutivas em `0x20dd2bc-0x20dd2c4`); efeitos desconhecidos (U1).

   - Stubs mortos (T9): as 7 instruções lineares a mais, documentadas como divergência.

   - `SetStateMachine`: **não medido** (stub line 70, `[DebuggerHidden]` na linha acima). Sem `.ctor` no .cs (linhas 59–72). `Dispose`/`get_Current`/`Reset`: **não aplicáveis** (máquina async, não IEnumerator).

4. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__22` nas linhas 59–72 (5 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x28, `onFinish` +0x30, `<>u__1` +0x38), factory `Init` nas linhas 230–231 com `[AsyncStateMachine]`.

5. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine como conhecidos-porém-externos; o caminho de início **deste** filho (builder.Start) não foi medido.

## file_offset

Delta `0x4000` pinado pelos `metadata_targets` DO PRÓPRIO filho: 6 alvos distintos com `file_offset = vaddr - 0x4000` (GetAwaiter, IsCompleted, GetResult, get_Instance, SetResult, SetException). O `file_offset` do próprio MoveNext não é declarado pelo censo e não é afirmado aqui.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 138 instr. (censo) / 145 linear, 580 B, 26 calls | `census.json` + `census.bin` | `dadfb1e627ba…` / `98a8c67da2e6…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `026f572aa15c…` (capstone 5.0.7) |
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

- **Censo é subconjunto do desassembly**: 138 alcançáveis vs 145 lineares; 7 instruções a mais (stubs de landing pad), 0 calls a mais; todas as arestas/calls do censo estão no desassembly.
- **Entrada do tail não provada**: tail só via `0x20dd2c8` (fallthrough da cadeia de sumidouros sob hipótese de retorno).
- **Tail cai fora da janela**: o epílogo compartilhado `0x20dd368` termina após o stop exclusivo `0x20dd374`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink, 3 sites) e o mecanismo de entrada no tail `0x20dd2e8`.
- **U2** — Helpers não identificados 0x24e1480 (AwaitUnsafeOnCompleted?), 0x1b7ba44 (miss do lookup), as chamadas virtuais (vtable `+0x178` e slot 0xc), o layout dos campos do delegate `onFinish`, helpers do tail e identidades das 2 classes do lazy-init.
- **U3** — Semântica do scheduler (timing, ordem das continuações).
- **U4** — Corpos de `GetAwaiter`, `IsCompleted`, `GetResult`, `get_Instance`, `SetResult`, `SetException`; identidades da chamada virtual em `this` e da chamada de interface (slot 0xc); significado do bit 0 de retorno.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina; fim do tail fora da janela.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b88980, 0x1b886fc, 0x1b88dac, 0x1b7ba44.
- **U7** — Efeito do SetStateMachine, re-entrada do builder após conclusão, cancelamento, destruição do host.
- **U8** — Estrutura interna da factory, .ctor e SetStateMachine além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os dois slots lidos pelo lazy-init.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica o método async: agendamento, timing e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
