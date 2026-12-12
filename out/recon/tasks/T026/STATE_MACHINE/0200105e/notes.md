# Notas — T026/STATE_MACHINE/0200105e (sub-lote 19 do lote 4, T026)

Máquina: `<InitInternal>d__23`, typedef 4188, token `0x0200105e`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (676 bytes, SHA `db9eaf99ac99…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **158/158 endereços alcançáveis, 34/34 calls, arestas taken idênticas (21/21, strict; RET 0x20dd53c separado)** ao `census.json` (SHA `54fdd0250eb8…`). Desassembly linear: **169 instruções, 34 calls, 32 taken strict, 1 RET**. Janela `0x20dd380..0x20dd624`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem `br`.

2. **Divergência censo vs desassembly (containment, precedente 02001033)** — o censo é um subconjunto próprio do desassembly linear: 11 instruções lineares a mais (stubs de landing pad para o tail único, `0x20dd554-0x20dd57c`, todos `b #0x20dd580`) e **0 calls lineares a mais**. Só a primeira entrada da tabela (`0x20dd550`) é alcançável pelo censo. `calls[]` e o crosscheck foram reescritos contra o desassembly (34 calls).

3. **Tabela de transições T0–T13** construída sobre esse desassembly (máquina async Task, `AsyncTaskMethodBuilder` — não enumerator):

   - Despacho (re-medido; FORMA DIFERENTE dos irmãos 0200105b/0200105c): `ldr state` em `0x20dd3c4` (estado em `+0x0`); `cbz -> 0x20dd3f4` (estado 0 → resume await #0); `cmp #1`, `b.ne -> 0x20dd40c` (estado != 1 → entrada inicial); fallthrough estado 1 → resume await #1 (`0x20dd3dc`). Ou seja: `cbz -> resume #0` igual à lição do sub-lote 18, mas a entrada inicial vem por `b.ne` e o resume #1 é o fallthrough — o inverso de 0200105b/c. Estados: -1 inicial, 0 suspenso no EnsureInitServices, 1 suspenso no EnsureSignIn, -2 concluído/falho. Guarda lazy-init de 2 classes antes do despacho (`0x20dd3a4`, `0x20dd3b0`, byte `[x20,#0xb44]`); o static `[0x41ca000+0xce0]` é carregado em x21 (`0x20dd3cc`) para os guards dos caminhos de conclusão/suspensão.

   - Entrada inicial (T2): `EnsureInitServices` (0200105b, irmão deste sub-lote) em `0x20dd410` — **sem `mov x0,x20` antes da chamada** (x0 carrega o que o bloco de init deixou; consistente com a máquina d__30 não ter `<>4__this`, medido em 0200105b; valor do receiver não provado, U2/U4); `GetAwaiter`/`IsCompleted`; `tbz -> 0x20dd4ec` (suspensão #0) se não concluída; senão `GetResult #0` (T5).

   - Resume #0 (T3): restaura + limpa o awaiter, `state=-1`, `b 0x20dd434` (`GetResult #0`). Resume #1 (T4): idem, `b 0x20dd46c` (`GetResult #1`).

   - Await #1 (T5): `GetResult #0`; `EnsureSignIn` (0200105c, irmão deste sub-lote) em `0x20dd448` — **com** `mov x0,x20` em `0x20dd444` (a máquina d__34 TEM `<>4__this`, medido em 0200105c); `GetAwaiter`/`IsCompleted`; `tbz -> 0x20dd4a0` (suspensão #1) se não concluída; senão `GetResult #1` (T6).

   - Suspensões (T7/T8): `state=0/1`, awaiter em `<>u__1 (+0x28)` com write barrier, chamada `0x24d1150` (formato de `AwaitUnsafeOnCompleted`, sem metadados — U2), retorno.

   - Conclusão (T6): `GetResult #1`, `state=-2` (`str [x19],#8`, x19 vira o endereço do builder), guard do init helper (x21), `SetResult`, retorno.

   - Tail (T9): `0x20dd580`, `SetException` (estado -2); entrada não provada (U1); cai fora da janela no fim (U5).

   - Sumidouros (T10): 4 `cbz` → `BL 0x1b88980` (4 calls consecutivas em `0x20dd540-0x20dd54c`); efeitos desconhecidos (U1).

   - Stubs mortos (T11): as 11 instruções lineares a mais, documentadas como divergência.

   - `SetStateMachine`: **não medido** (stub line 85, `[DebuggerHidden]` na linha acima). Sem `.ctor` no .cs (linhas 75–87). `Dispose`/`get_Current`/`Reset`: **não aplicáveis** (máquina async, não IEnumerator).

4. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__23` nas linhas 75–87 (4 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28), factory `InitInternal` nas linhas 233–234 com `[AsyncStateMachine]`.

5. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine como conhecidos-porém-externos; o caminho de início **deste** filho (builder.Start) não foi medido.

## file_offset

Delta `0x4000` pinado pelos `metadata_targets` DO PRÓPRIO filho: 7 alvos distintos com `file_offset = vaddr - 0x4000` (GetResult, SetResult, EnsureInitServices, GetAwaiter, IsCompleted, EnsureSignIn, SetException). O `file_offset` do próprio MoveNext não é declarado pelo censo e não é afirmado aqui.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 158 instr. (censo) / 169 linear, 676 B, 34 calls | `census.json` + `census.bin` | `54fdd0250eb8…` / `db9eaf99ac99…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `59c17ddd6e57…` (capstone 5.0.7) |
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

- **Censo é subconjunto do desassembly**: 158 alcançáveis vs 169 lineares; 11 instruções a mais (stubs de landing pad), 0 calls a mais; todas as arestas/calls do censo estão no desassembly.
- **Entrada do tail não provada**: tail só via `0x20dd550` (fallthrough da cadeia de sumidouros sob hipótese de retorno).
- **Tail cai fora da janela**: o epílogo compartilhado `0x20dd618` termina após o stop exclusivo `0x20dd624`.
- **Despacho com forma diferente dos irmãos**: entrada inicial por `b.ne`, resume #1 no fallthrough (inverso de 0200105b/c); `cbz -> resume #0` igual.
- **Receiver não materializado**: a chamada `EnsureInitServices` (`0x20dd410`) não tem `mov x0,x20`; a chamada `EnsureSignIn` (`0x20dd448`) tem. Consistente com d__30 sem `<>4__this` e d__34 com `<>4__this`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink, 4 sites) e o mecanismo de entrada no tail `0x20dd580`.
- **U2** — Helpers não identificados 0x24d1150 (AwaitUnsafeOnCompleted?), helpers do tail, identidades das 2 classes do lazy-init, e o valor do receiver passado a `EnsureInitServices` em `0x20dd410`.
- **U3** — Semântica do scheduler (timing dos dois awaits, ordem das continuações).
- **U4** — Corpos de `EnsureInitServices`, `EnsureSignIn`, `GetAwaiter`, `IsCompleted`, `GetResult`, `SetResult`, `SetException` (grafos locais dos irmãos já estão nos contratos 0200105b/0200105c deste sub-lote).
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina; fim do tail fora da janela.
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b88980, 0x1b8885c, 0x1b886fc, 0x1b88dac.
- **U7** — Efeito do SetStateMachine, re-entrada do builder após conclusão, cancelamento da Task, destruição do host.
- **U8** — Estrutura interna da factory, .ctor e SetStateMachine além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os dois slots lidos pelo lazy-init e as flags `[x0+0xe0]`.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica o método async: agendamento, timing e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
