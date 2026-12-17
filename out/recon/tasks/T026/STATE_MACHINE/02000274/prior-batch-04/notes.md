# Notas — T026/STATE_MACHINE/02000274 (sub-lote 15 do lote 4, T026)

Máquina: `<DownloadTexture>d__58`, typedef 626, token `0x02000274`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1332 bytes, SHA `7af5538b360d2807be8e969955929291f7256dcf6159f61c90b8d39a0e91d338`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **307/307 endereços alcançáveis, 63/63 calls, arestas taken idênticas (38/38)** ao `census.json` (SHA `fbc662a6bcf3ee6019b4c6b501c51b5f679ee4749d3bb42cd74d1a463e90d8b2`), mais 1 RET em `0x1cbe61c`. Janela `0x1cbe330..0x1cbe864`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O desassembly conta 333 instruções porque decodifica 26 palavras de dados (`0x1cbe79c..0x1cbe800`, tabela de salto) como `b 0x1cbe804` — ver divergências.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbe3e4`, `cmp #1` → estado 1 (`0x1cbe478`), `cbnz -> 0x1cbe60c` (qualquer outro estado → `false`). Guarda lazy-init de 11 classes antes do despacho (`0x1cbe358-0x1cbe3d0`).

   - Estado 0 (`0x1cbe3f4`): `state=-1`; se `assign` e `assignData` são ambos nulos → `SystemLogError` e `return false` sem criar o request (T3); senão `GetTexture(uri)` em `0x1cbe414`, request em `<webRequest>5__2` (+0x38) e `<>7__wrap2` (+0x40), `state=-3`, `SendWebRequest`, `Current` = `AsyncOperation`, `state=1`, `return true`.

   - Estado 1 (`0x1cbe478`): `state=-3`; `get_result` + `IsError`; com erro → array de 5 strings + `String.Concat` + `SystemLogError` e conclusão (T4). Sem erro → sucesso (`0x1cbe58c`): `get_downloadHandler`, checagem de klass contra o estático `[0x41ae000+0x400]`, `get_texture`, checagem de klass contra `[0x41ae000+0x220]`, `op_Inequality(texture, null)`; textura válida → `assign(texture)` via `blr` (ou `Object.Destroy(texture)` se `assign` é nulo, T6); `assignData(data)` via `blr` se não-nulo; conclusão (`0x1cbe5f4`): `<>m__Finally1`, `<>7__wrap2` limpo, `return false`. Falhas de handler/textura → três caminhos de log (T7).

   - Bloco de cauda (`0x1cbe804..0x1cbe860`): entra por `b 0x1cbe804` em `0x1cbe798` (fallthrough da cadeia de sumidouros); ramifica em `w1`, chama `<>m__Finally1` quando o estado é 1 ou -3; o despachante que define `w1` está fora da janela (U1/U5).

   - Sumidouros: 10 `cbz`/`b.ls` → stubs encadeados em `0x1cbe770..0x1cbe794` (5× `BL 0x1b88980`, 5× `BL 0x1b88988`); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`<>m__Finally1`: **não medidos** nesta rodada (só stubs no .cs, linhas 234–250).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__58` nas linhas 211–252 (7 campos: `assign` +0x20, `assignData` +0x28, `uri` +0x30, `<webRequest>5__2` +0x38, `<>7__wrap2` +0x40), factory `DownloadTexture` nas linhas 698–699 com `[IteratorStateMachine]`, `<>m__Finally1` linha 236.
4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 307 instr. (censo), 1332 B, arestas, 63 calls (censo) | `census.json` + `census.bin` | `fbc662a6…` / `7af5538b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a3a10553…` (capstone 5.0.7) |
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

- Independent disassembly has 333 instructions vs census 307 reachable: the 26 extra addresses 0x1cbe79c..0x1cbe800 are 26 words (0x1400001a down to 0x14000001) that decode as `b 0x1cbe804` each. They are NOT in the census reachable set and have no dispatch site (no `br` / indirect jump) inside the measured window, so they are treated as data (a jump table) rather than executed code; the first table word at 0x1cbe798 (0x1400001b) IS reachable (fallthrough from the sink chain) and is counted by both. All other addresses (307/307), all 63 calls (63/63) and all 38 taken edges (38/38, RET counted separately) agree.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine — and the role of the shared tail block 0x1cbe804..0x1cbe860 entered from the sink chain.

- **U2** — Unidentified no-metadata call targets (array allocation, tail-block helpers, pre-call guard helper 0x1b8885c) plus the identities of the 11 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return <AsyncOperation>` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (GetTexture, SendWebRequest, get_result, IsError, get_error, get_downloadHandler, get_texture, op_Inequality, Destroy, get_data, String.Concat, SystemLogError, <>m__Finally1) and of the assign/assignData delegate targets.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window); the dispatcher and meaning of the 26-word jump-table region 0x1cbe79c..0x1cbe800; whether the tail block falls through into <>m__Finally1 at 0x1cbe864.

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b887cc (array allocation), 0x1b88978 (tail-block helper) and 0x1b8885c (pre-call guard).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The UnityWebRequest and the pending AsyncOperation are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, <>m__Finally1, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what <>m__Finally1 disposes, what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and literals: the static string fragments in the error message and the three log messages, the element-type class of the 5-element array, and the classes compared in the two klass checks (identified by shape/context only).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Adjudicação da revisão independente — accept-partial (U5)

Revisão independente de 2026-12-12 (`batch-04/review/review_sub-batch-15.json`,
base main HEAD `91983211`, rev 2124): **medições confirmadas** — 307 instruções
alcançáveis, 63 calls, 38 taken + 1 RET (re-medidos com capstone 5.0.7; 0
divergências no fluxo alcançável). Veredito: **REJECT quanto a done** — a
atribuição de case da jump table (U5) é bloqueadora de done: a região de 26
palavras `0x1cbe79c..0x1cbe800` decodifica como `b 0x1cbe804` idênticos, sem
dispatch site na janela (nenhum `br`, nenhum branch alveja qualquer palavra da
tabela) e sem atribuição de case; as entradas só são alcançáveis por caminhos
fora da janela (U5), e se o bloco de cauda cai em `<>m__Finally1` em
`0x1cbe864` não está afirmado. A tabela de transições da janela, portanto, não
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
