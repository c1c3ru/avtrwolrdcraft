# Notas — T026/STATE_MACHINE/020001ec (sub-lote 14 do lote 4, T026)

Máquina: `<DownloadData>d__15`, typedef 490, token `0x020001ec`,
dono `PazuCore.BlackFridayManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (984 bytes, SHA `9709223f7d06326ac6e7c1be13e8bca21aaeaf3a8a6bb3defe304c59a274371c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **246 instruções no desassembly contra 177 no censo** — divergência D1 (ver abaixo). Todas as 40 calls do censo, as 22 arestas taken do censo e o único RET conferem exatamente. Janela `0x1c92540..0x1c92918`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 6 classes antes do despacho (`0x1c92564-0x1c925a0`, byte `[0x44f9000+0xc24]`); o endereço do slot de `this` salvo é guardado em `[sp,#8]` (`0x1c925ac-0x1c925b0`); `ldr state` em `0x1c925b4`, `cmp #1` → estado 1 (`0x1c9262c`), `cbnz -> 0x1c92760` (qualquer outro estado → `false`). Atenção: `x19` guarda `this` só até `0x1c926b4`, onde é sobrescrito com o texto baixado; depois disso `this` é acessado pelo slot `[sp,#0x18]`.

   - Estado 0 (`0x1c925c4`): `state=-1`; `UnityWebRequest.Get` em `0x1c925dc` (URL de `[[0x41ae000+0x790]]`, candidata `SERVER_DATA_URL`, owner.cs:216) → `<request>5__2` (+0x28) com write barrier; `state=-3` em `0x1c925fc` (entrada no try — marcador try/finally do iterador C#); `SendWebRequest` em `0x1c92608` → `Current` = UnityWebRequestAsyncOperation; `state=1` em `0x1c92624`, `return true`. Yield único: a operação assíncrona, NÃO null.

   - Estado 1 (`0x1c9262c`): `state=-3` em `0x1c92634` (permanece -3 até todas as saídas do estado 1); `get_result` em `0x1c92640`; `IsError` em `0x1c92648`; erro → caminho de erro (`0x1c9265c`), sucesso → `0x1c9269c`.

   - Erro (`0x1c9265c`): `get_error` em `0x1c92664`; `String.Concat` (3 args) em `0x1c92688`; `SystemLogError` em `0x1c92694`; vai para o cleanup terminal (`0x1c92748`).

   - Sucesso (`0x1c9269c`): `get_downloadHandler` em `0x1c926a4`; `get_text` em `0x1c926b0` (texto em `x19`); `IsNullOrEmpty` em `0x1c926bc`; texto vazio → log em `0x1c926d8`, `<>m__Finally1` em `0x1c926e0`, `return false` — **sem** anular `<request>5__2`. Texto presente → parse candidato em `0x1c926f8` (helper `0x258f6c8`, `x0` = texto, `x1` = `[[0x41ae000+0x788]]`, candidato `JsonUtility.FromJson(string, Type)` com `typeof(Data)` — NÃO provado); resultado nulo → log em `0x1c92738-0x1c92744` e cleanup; resultado presente → delegate `assign` (+0x20) invocado indiretamente (`blr x9` em `0x1c9271c`: `x0` = `[assign,#0x40]`, `x1` = Data, `x2` = `[assign,#0x28]`) e cleanup.

   - Cleanup terminal (`0x1c92748`): `<>m__Finally1` em `0x1c9274c`; `<request>5__2 = null` em `0x1c92754` com write barrier; `return false`. `Current` nunca é limpo.

   - Sumidouros: 6 `cbz` → `BL 0x1b88980` (`0x1c92774`, `0x1c92778`, `0x1c9277c`, `0x1c92780`, `0x1c92784`, `0x1c92788`). Não há sumidouro de bounds (`0x1b88988`) nem `0x1b889a4` nesta máquina. Se um sumidouro retornar, o fluxo cai no `b #0x1c928a4` em `0x1c9278c` (epílogo do handler).

   - Região do handler de exceção (`0x1c92790–0x1c92914`, D1): entrada em `0x1c92790` (`x0` = exceção, `x1` = seletor; `cmp w19,#1`); checagem de tipo via `0x1b88dac` em `0x1c927c0` — falha → caminho de rethrow em `0x1c9282c` (helpers `0x3f93aa0`/`0x3f93ab0`); sucesso → extração (`0x3f939f0`), chamada virtual (`ldp x9, x1, [x8,#0x168]`; `blr x9`), `Concat` + `SystemLogError` (`0x1c92818`/`0x1c92824`), e salto de volta para `0x1c926dc` (finally + `return false`): a exceção é ENGOLIDA. Tabela de landing pads em `0x1c9284c–0x1c928a0`: 19 branches convergindo no epílogo (18 para `0x1c928a4`, 1 para `0x1c928ac`). Epílogo em `0x1c928a4–0x1c92914`: seletor==1 → extração (`0x3f939e0`/`0x3f939f0`), nulo → `return false`; helpers de rethrow `0x1914dcc`/`0x1b88978`/`0x1c4d150`; `<>m__Finally1` em `0x1c92908` SÓ quando o estado é 1 ou -3 (checado em `0x1c928f0–0x1c92904`); tail calls `0x1b88978`/`0x1914dc0` em `0x1c9290c–0x1c92914`, sem `ret` na janela.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`<>m__Finally1`: **não medidos** nesta rodada (só stubs no .cs, linhas 68–84; `<>m__Finally1` linha 70, entrada `0x1c92918` por metadado do censo — corpo fora da janela).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__15` nas linhas 48–88 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `assign` +0x20, `<request>5__2` +0x28), factory `DownloadData` nas linhas 250–251 com `[IteratorStateMachine]`; classe `Data` nas linhas 206–212 (`version` +0x10, `buyButtonTextureUrl` +0x18, `backgroundTextureUrl` +0x20); constante `SERVER_DATA_URL` na linha 216. O mesmo arquivo contém as classes dos filhos 020001ed (`d__18`, linhas 90–127) e 020001ee (`d__19`, linhas 129–166).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 177 instr. (censo), 984 B, arestas, 40 calls (censo) | `census.json` + `census.bin` | `316a836f…` / `9709223f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `5378b1d8…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | `0c721ad7…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **D1 (nova, unknown U12)**: desassembly linear = 246 instruções vs censo alcançável 177. 69 instruções extras (região do handler de exceção `0x1c92790–0x1c928a0`: entrada `0x1c92790–0x1c9282c`, caminho de rethrow `0x1c9282c–0x1c92848`, tabela de landing pads `0x1c9284c–0x1c928a0`), 12 calls extras, 24 arestas taken extras. Todas as 40 calls do censo, as 22 arestas taken do censo e o RET conferem exatamente. **Não existe `br`/`adr` (salto computado) na janela**; nenhum branch direto dentro da janela aponta para a entrada do handler (`0x1c92790`) ou para qualquer pad da tabela — o mecanismo de entrada é UNPROVEN (dispatch de exceção pelo runtime, via tabelas fora do .bin). A região só se conecta de volta ao fluxo principal pelo salto `b #0x1c926dc` em `0x1c92828` (caminho de swallow) e pelo branch `0x1c9278c -> 0x1c928a4` (epílogo). O censo INCLUI o epílogo compartilhado (`0x1c928a4–0x1c92914`, 29 instruções) no conjunto alcançável, mas declara `exception_edges_recovered=false`. Se a região é código de handler do MoveNext ou corpo de método adjacente NÃO está provado por branch direto dentro da janela.
- (A diferença de fallthrough é só modelagem: o censo lista os dois desfechos de cada branch condicional; as 17 arestas fallthrough só no censo são os desfechos não-tomados.)

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the 6 null paths in this machine.

- **U2** — Unidentified no-metadata call targets (parse helper 0x258f6c8, exception-region helpers 0x3f939e0/0x3f939f0/0x3f93aa0/0x3f93ab0, static-slot resolver 0x1b886fc, type-check helper 0x1b88dac, throw/rethrow helpers 0x1b88978/0x1c4d150/0x1914dcc/0x1914dc0) and the identities of the classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return UnityWebRequestAsyncOperation` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (Get, SendWebRequest, get_result, IsError, get_error, get_downloadHandler, get_text, Concat, IsNullOrEmpty, SystemLogError, <>m__Finally1) and of the assign delegate target; in particular whether 0x258f6c8 is JsonUtility.FromJson(string, Type) with typeof(Data), what <>m__Finally1 disposes, and what assign does with the parsed Data.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init, 6 calls) and 0x1b88694 (write barrier, 3 calls). No allocation helper (0x1b88970) is called in this machine.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs, and of <>m__Finally1 beyond its entry; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, how the coroutine is started, and what <>m__Finally1 disposes (the C# iterator convention says the UnityWebRequest, but that is NOT proven from these bytes).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and GOT slot meanings: which string/class each static slot holds (17 adrp sites / 9 distinct slots), including the request URL (candidate: SERVER_DATA_URL, owner.cs:216), the parse-call second argument (candidate: typeof(Data)), and the literal strings used by Concat/SystemLogError.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Divergence D1 (see above): the exception-handler entry/table region is in the linear disassembly but NOT in the census reachable set; entry mechanism, protected ranges and caught type UNPROVEN.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current, Reset e <>m__Finally1 NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs e a entrada do finally por metadado do censo): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui, e o que o finally descarta NÃO está provado.
- A certificação final depende de T024/T025 (U9).
- Três pontos merecem atenção na revisão: (1) a assimetria do cleanup — o caminho de texto vazio chama o finally mas NÃO anula `<request>5__2`, enquanto o cleanup terminal anula; se o finally anula o campo, não foi medido; (2) o handler engole um tipo de exceção (log + `return false`) mas o tipo engolido, os ranges protegidos e o mecanismo de entrada não estão provados (D1/U12) — nenhuma afirmação de "esta exceção é tratada" pode ser feita por callee específico; (3) o parse (`0x258f6c8`) é só um candidato a `JsonUtility.FromJson` — a identidade do callee e do tipo passado não estão provadas.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
