# Notas — T026/STATE_MACHINE/0200036e (sub-lote 16 do lote 4, T026)

Máquina: `<SendRequest>d__75`, typedef 876, token `0x0200036e`,
dono `PazuCore.PazuCloud.PazuCloudManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1072 bytes, SHA `0ddecf8e…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **244/244 endereços alcançáveis, 59/59 calls, arestas taken idênticas (31/31)**, RET 1/1, ao `census.json` (SHA `b744fa15…`). Janela `0x1ced3e4..0x1ced814`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ced464`, `cmp #1` → estado 1 (`0x1ced534`), `cbnz -> 0x1ced6f8` (qualquer outro estado → `false`). Guarda lazy-init de 7 classes antes do despacho (`0x1ced408-0x1ced450`, flag byte `[x19,#0x24]`).

   - Estado 0 (`0x1ced474`): `state=-1`; aloca `WWWForm`, `AddField(jwtData)`; `UnityWebRequest.Post(url, form)` → `<webRequest>5__2`; `state=-3` (marcador de região try); `AddHeadersToRequest`; `SendWebRequest`; rende a operação (`Current`, `state=1`, `return true`).

   - Estado 1 (`0x1ced534`): `state=-3`; `get_result` + `IsError` → se erro, monta array de 5 strings e loga (`String.Concat` + `SystemLogError`); `get_result` de novo: se `== 2`, `onResponse(constante)`; senão `get_downloadHandler` + `get_text` → `onResponse(texto)`; depois `<>m__Finally1`, `<webRequest>5__2 = null`, `return false`.

   - Bloco despachante (`0x1ced7b4`, alcançável pelo censo via a primeira palavra da tabela): testa `w1` e o estado (1 ou -3 → `<>m__Finally1`); chamáveis não identificados (U12).

   - Sumidouros: 12 `cbz` → `BL 0x1b88980` e 5 checagens → `BL 0x1b88988` (bounds); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`<>m__Finally1`: **não medidos** nesta rodada (só stubs no .cs, linhas 285–301; o corpo de `<>m__Finally1` está em `0x1ced814`, fora da janela).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__75` (owner.cs:262), 7 campos (`<>1__state` +0x10, `<>2__current` +0x18, `jwtData` +0x20, `url` +0x28, `<>4__this` +0x30, `onResponse` +0x38, `<webRequest>5__2` +0x40); factory `SendRequest` (owner.cs:523-524) com `[IteratorStateMachine]`; `<>m__Finally1` (owner.cs:287).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 244 instr. (censo), 1072 B, arestas, 59 calls (censo) | `census.json + census.bin` | `b744fa15… / 0ddecf8e…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ver _evidence.json (capstone 5.0.7)` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `3313bc36…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json (rev 2124, cópia local verificada da main)` | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Spec bytes field: the sub-batch-16 spec records 1072 bytes for the flow census of this child; that is the inspection .bin byte count, not the census.json file size (60944 bytes). The census.json SHA matches the spec exactly (b744fa15…), so the content is pinned; the byte-count field is the divergence, not the file.

- Independent disassembly has 268 instructions vs census 244 reachable: the 24 extra addresses 0x1ced754..0x1ced7b0 are 24 words that decode as `b 0x1ced7b4` each. They are NOT in the census reachable set and have no dispatch site (no `br` / indirect jump) inside the measured window, so they are treated as data (a jump table) rather than executed code; the first table word at 0x1ced750 IS reachable (fallthrough from the sink chain at 0x1ced74c) and is counted by both. All other addresses (244/244), all 59 calls (59/59) and all 31 taken edges (31/31, RET counted separately) agree.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified helpers and class identities: the 7 classes initialized by 0x1b886e8 at the entry guard, and the five no-metadata targets in the finally/exception dispatcher block (0x3f939e0, 0x3f939f0, 0x191502c, 0x1c4d150, 0x1914dc0).

- **U3** — Unity scheduler semantics of yielding a UnityWebRequestAsyncOperation and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (WWWForm, UnityWebRequest, AddHeadersToRequest, IsError, String.Concat, SystemLogError, the download handler); in particular what AddHeadersToRequest adds, what IsError tests, and what onResponse does with the text or the constant.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window; the <>m__Finally1 body at 0x1ced814 is outside the window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier), 0x1b887cc (presumed array allocation, w1=5), 0x1b88980 (null-failure sink), 0x1b88988 (bounds-failure sink) and 0x1b88978 (dispatcher-block helper).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The web request (if in flight) and the onResponse delegate are left in place on the dispatch-false path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, <>m__Finally1, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what <>m__Finally1 does (its body is at 0x1ced814, outside the window), what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: which class each static slot holds, what the init-flag byte guards, what the field-name string (0x41b2000+0x2e0) and the error constant (0x41ac000+0xba0) and the log constants (0x41b2000+0x2d0/0x2d8, 0x41ae000+0xf0) say.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Jump-table data at 0x1ced750..0x1ced7b0 (25 words, all `b 0x1ced7b4`): which code (if any) dispatches through it, and the exact meaning of the w1 flag and of the unidentified callees in the 0x1ced7b4 dispatcher block (0x3f939e0, 0x3f939f0, 0x191502c, 0x1c4d150, 0x1914dc0).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O marcador de estado `-3` é escrito antes das chamadas dentro da região try (0x1ced4ec, 0x1ced53c) e o bloco despachante em `0x1ced7b4` chama `<>m__Finally1` quando o estado é 1 ou -3 — mas o corpo de `<>m__Finally1` está fora da janela e o significado exato de `w1` no despachante é desconhecido (U12).
- O valor `2` comparado com `get_result` em `0x1ced658` é o valor medido; nenhuma semântica de enum Unity foi assumida além do comportamento ramificado observado.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).