# Notas — T026/STATE_MACHINE/02000272 (sub-lote 15 do lote 4, T026)

Máquina: `<DownloadAudioClip>d__60`, typedef 624, token `0x02000272`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (892 bytes, SHA `e82a33eaaca4fbc0c3c8d8f5861033ffbcc0ff87cf8af7d6fc2ce0107db5c555`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **203/203 endereços alcançáveis, 47/47 calls, arestas taken idênticas (25/25)** ao `census.json` (SHA `0b8120bb56b01f36dc97082d7f0b6e4ce5ec08f4a5f4128b2f0b424e2876ad02`), mais 1 RET em `0x1cbdf78`. Janela `0x1cbdce4..0x1cbe060`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O desassembly conta 223 instruções porque decodifica 20 palavras de dados (`0x1cbdfb0..0x1cbdffc`, tabela de salto) como `b 0x1cbe000` — ver divergências.
2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbdd40`, `cmp #1` → estado 1 (`0x1cbddc8`), `cbnz -> 0x1cbdf68` (qualquer outro estado → `false`). Guarda lazy-init de 4 classes antes do despacho (`0x1cbdd08-0x1cbdd2c`).

   - Estado 0 (`0x1cbdd50`): `state=-1`; `GetAudioClip(uri, 13)` em `0x1cbdd64`; o `UnityWebRequest` é guardado em `<webRequest>5__2` (+0x38) e em `<>7__wrap2` (+0x40); `state=-3`; `SendWebRequest` em `0x1cbdda4`; o `AsyncOperation` vai para `Current` (+0x18); `state=1`; `return true`.

   - Estado 1 (`0x1cbddc8`): `state=-3`; `get_result` + `IsError` (`0x1cbdddc`/`0x1cbdde4`); `tbz` em `0x1cbdde8`: sem erro → caminho de sucesso (`0x1cbdef8`): `get_downloadHandler`, `get_data`, `GetContent` → `AudioClip`; `assignClip(clip, data)` via `blr` em `0x1cbdf4c`. Com erro → caminho de erro: array de 5 strings + `String.Concat` + `Utils.SystemLogError` e `onFailure()` via `blr` em `0x1cbdef0`. Conclusão (`0x1cbdf50`): `<>m__Finally1`, `<>7__wrap2` limpo para null, `return false`; `Current` nunca é limpo.

   - Bloco de cauda (`0x1cbe000..0x1cbe05c`): entra por `b 0x1cbe000` em `0x1cbdfac` (fallthrough da cadeia de sumidouros); ramifica em `w1`, chama `<>m__Finally1` quando o estado é 1 ou -3; o despachante que define `w1` está fora da janela (U1/U5).

   - Sumidouros: 12 `cbz`/`b.ls` → stubs encadeados em `0x1cbdf7c..0x1cbdfa8` (7× `BL 0x1b88980`, 5× `BL 0x1b88988`); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`<>m__Finally1`: **não medidos** nesta rodada (só stubs no .cs, linhas 149–165).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__60` nas linhas 126–167 (7 campos: `uri` +0x20, `onFailure` +0x28, `assignClip` +0x30, `<webRequest>5__2` +0x38, `<>7__wrap2` +0x40), factory `DownloadAudioClip` nas linhas 692–693 com `[IteratorStateMachine]`, `<>m__Finally1` linha 151, `SystemLogError` linha 875.
4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.
6. **Nota sobre a spec** — o campo `evidence.flow_census.bytes` da spec (892) é o tamanho do `.bin` do MoveNext, não do `census.json` (49.885 bytes): o `.bin` tem 892 bytes e o SHA confere com o registro `inspection` do censo.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 203 instr. (censo), 892 B, arestas, 47 calls (censo) | `census.json` + `census.bin` | `0b8120bb…` / `e82a33ea…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6e1d111a…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Independent disassembly has 223 instructions vs census 203 reachable: the 20 extra addresses 0x1cbdfb0..0x1cbdffc are 20 words (0x14000014 down to 0x14000001) that decode as `b 0x1cbe000` each. They are NOT in the census reachable set and have no dispatch site (no `br` / indirect jump) inside the measured window, so they are treated as data (a jump table) rather than executed code; the first table word at 0x1cbdfac IS reachable (fallthrough from the sink chain) and is counted by both. All other addresses (203/203), all 47 calls (47/47) and all 25 taken edges (25/25, RET counted separately) agree.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine — and the role of the shared tail block 0x1cbe000..0x1cbe05c entered from the sink chain.

- **U2** — Unidentified no-metadata call targets (array allocation, tail-block helpers) plus the identities of the 4 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return <AsyncOperation>` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (GetAudioClip, SendWebRequest, get_result, IsError, get_error, get_downloadHandler, get_data, GetContent, String.Concat, SystemLogError, <>m__Finally1) and of the assignClip/onFailure delegate targets.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window); the dispatcher and meaning of the 20-word jump-table region 0x1cbdfb0..0x1cbdffc; whether the tail block falls through into <>m__Finally1 at 0x1cbe060.

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b887cc (array allocation) and 0x1b88978 (tail-block helper).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The UnityWebRequest and the pending AsyncOperation are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, <>m__Finally1, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what <>m__Finally1 disposes, what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and literals: the three static string fragments in the error message, the element-type class of the 5-element array, and the AudioType value 13 passed to GetAudioClip (enum member name not recovered).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Adjudicação da revisão independente — accept-partial (U5)

Revisão independente de 2026-12-12 (`batch-04/review/review_sub-batch-15.json`,
base main HEAD `91983211`, rev 2124): **medições confirmadas** — 203 instruções
alcançáveis, 47 calls, 25 taken + 1 RET (re-medidos com capstone 5.0.7; 0
divergências no fluxo alcançável). Veredito: **REJECT quanto a done** — a
atribuição de case da jump table (U5) é bloqueadora de done: a região de 20
palavras `0x1cbdfb0..0x1cbdffc` decodifica como `b 0x1cbe000` idênticos, sem
dispatch site na janela (nenhum `br`, nenhum branch alveja qualquer palavra da
tabela) e sem atribuição de case; as entradas só são alcançáveis por caminhos
fora da janela (U5), e se o bloco de cauda cai em `<>m__Finally1` em
`0x1cbe060` não está afirmado. A tabela de transições da janela, portanto, não
está totalmente fixada e o ciclo de vida não está certificado. **Parcial
documentado NÃO vira done.** A atribuição de case é impossível sem
`libil2cpp.so` (ausente do repo; só no PC/Drive do usuário) — via metadados de
exceção ou métodos vizinhos (`Dispose`, `.ctor`, `<>m__Finally1`) — ou sem
provar que as entradas são inalcançáveis de qualquer lugar. Até lá o filho
permanece **pending**. Nenhuma transição do fluxo alcançável precisa de
retrabalho.

## Ressalvas para a revisão

- **CONTRATO PARCIAL.** Este contrato passou por revisão independente
  (2026-12-12, review_sub-batch-15) e foi adjudicado como parcial documentado
  (accept-partial): **não marque este filho `done`** — a atribuição de case da
  jump table (U5) é bloqueadora de done; só um revisor com `libil2cpp.so`
  pode resolver U5.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, <>m__Finally1, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
