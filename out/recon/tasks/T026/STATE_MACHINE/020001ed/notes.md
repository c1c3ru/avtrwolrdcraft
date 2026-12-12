# Notas — T026/STATE_MACHINE/020001ed (sub-lote 14 do lote 4, T026)

Máquina: `<DownloadOrLoadTextures>d__18`, typedef 491, token `0x020001ed`,
dono `PazuCore.BlackFridayManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (444 bytes, SHA `e359bd3036b342fa7b10d9946f39abd80601e4d1ef6810236b1c42692e5644cf`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **111/111 endereços alcançáveis, 15/15 calls, arestas taken idênticas (12/12), RET idêntico (1/1)** ao `census.json` (SHA `67f41e4a7a421cb5d051740e9f5606b3bde16862c088f82bd60fcb2b58fe3da9`). Janela `0x1c92a14..0x1c92bd0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Nenhuma divergência** de endereços, calls ou arestas.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 5 classes antes do despacho (`0x1c92a38-0x1c92a68`, byte `[0x44f9000+0xc26]`); `w0` é pré-ajustado para 0 em `0x1c92a78` (todo caminho que chega ao epílogo sem ajustar `w0=1` retorna `false`); `ldr state` em `0x1c92a74`, `cmp #2` → estado 2 (`0x1c92b20`), `cmp #1` → estado 1 (`0x1c92b28`), `cbnz -> 0x1c92bbc` (qualquer outro estado → `false`). `<>4__this` (+0x20) só é carregado em `0x1c92a84` — o caminho do estado 2 desvia antes desse load.

   - Estado 0 (`0x1c92a94`, textura do botão): `state=-1`; `data` nulo → sumidouro; `String.Concat` em `0x1c92ab8` (prefixo literal de `[[0x41ae000+0x7d8]]` + `data.version`) → nome da textura; `data.buyButtonTextureUrl` (+0x18); delegate onFinish alocado em `0x1c92ad8` e construído em `0x1c92af4` (helper `0x28802a0`, ponteiro de método de `[[0x41ae000+0x7c0]]`, candidato `<DownloadOrLoadTextures>b__18_0`, owner.cs:243); `<>4__this` nulo → sumidouro; `DownloadTexture(nome, buyButtonTextureUrl, delegate)` em `0x1c92b08` → `Current` = IEnumerator aninhado; `state=1`, `return true` (cauda compartilhada em `0x1c92bb0–0x1c92bb8`: write barrier, `w0=1`, `state = w20`).

   - Estado 1 (`0x1c92b28`, textura de fundo): idêntico em estrutura — `state=-1`; `Concat` em `0x1c92b4c` (prefixo de `[[0x41ae000+0x7d0]]` + `data.version`); `data.backgroundTextureUrl` (+0x20); delegate em `0x1c92b6c`/`0x1c92b88` (ponteiro de `[[0x41ae000+0x7c8]]`, candidato `b__18_1`, owner.cs:246); `DownloadTexture` em `0x1c92b9c` → `Current`; `state=2`, `return true`.

   - Estado 2 (`0x1c92b20`, terminal): `w20 = -1`, salto direto para o store de estado em `0x1c92bb8` — **pula** o write barrier em `0x1c92bb0` (correto: nenhum store de objeto aconteceu neste caminho); `return false`. `Current` continua segurando o último enumerador aninhado; `data` fica no lugar.

   - Sumidouros: 6 `cbz` → `BL 0x1b88980` em `0x1c92bcc` — que é a ÚLTIMA instrução da janela (`exclusive_stop 0x1c92bd0` = `next_metadata_start`): se o helper retornar, o fluxo continua além do fim da janela, em bytes não medidos.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 109–123).

3. **Cpp2IL** — `owner.cs` (re-verificado, mesmo arquivo dos filhos 020001ec/020001ee): classe `d__18` nas linhas 89–127 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `data` +0x28), factory `DownloadOrLoadTextures` nas linhas 253–254 com `[IteratorStateMachine]`; callbacks `<DownloadOrLoadTextures>b__18_0` na linha 243 e `b__18_1` na linha 246; classe `Data` nas linhas 206–212 (`version` +0x10, `buyButtonTextureUrl` +0x18, `backgroundTextureUrl` +0x20).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 111 instr. (censo), 444 B, arestas, 15 calls (censo) | `census.json` + `census.bin` | `67f41e4a…` / `e359bd30…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. (A diferença de fallthrough é só modelagem: o censo lista os dois desfechos de cada branch condicional.)

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the 6 null paths in this machine.

- **U2** — Unidentified no-metadata call target (delegate-constructor helper 0x28802a0, 2 calls) and the identities of the classes initialized by 0x1b886e8. The delegate method pointers come from slots [0x41ae000+0x7c0]/[0x41ae000+0x7c8]; the only Action<string>-shaped candidates are b__18_0 (owner.cs:243) and b__18_1 (owner.cs:246), NOT proven from the bytes.

- **U3** — Unity scheduler semantics of the `yield return IEnumerator` (nested coroutine) and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved. In particular, whether Unity drives the nested DownloadTexture enumerator to completion before resuming this machine (the standard nested-coroutine behavior) was NOT observed in the original APK.

- **U4** — Bodies of the managed callees (String.Concat, BlackFridayManager.DownloadTexture) and of the delegate targets b__18_0/b__18_1; in particular what the nested DownloadTexture machine does, what the texture-name prefixes are, and what the onFinish callbacks do with the texture names. Note: the nested machine is T026/STATE_MACHINE/020001ee, whose own contract is built separately in this sub-batch — this contract does not depend on its internals (the yield only requires the IEnumerator identity).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init, 5 calls), 0x1b88970 (allocation, 2 calls) and 0x1b88694 (write barrier, 1 call, shared by both yield paths).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and GOT slot meanings: which string/class each static slot holds (12 adrp sites / 5 distinct slots + guard page), including the two Concat prefix literals, the delegate class (candidate: System.Action<string>) and the two delegate method pointers (candidates: b__18_0/b__18_1).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, condução da coroutine aninhada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- Dois pontos merecem atenção na revisão: (1) o caminho do estado 2 pula o write barrier — correto pelos bytes (nenhum store de objeto no caminho), mas vale confirmar que nenhum outro store precede o salto; (2) o sumidouro é a última instrução da janela, então o comportamento de retorno dele é completamente fora do recorte — se ele retornar, a execução sai da janela medida.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
