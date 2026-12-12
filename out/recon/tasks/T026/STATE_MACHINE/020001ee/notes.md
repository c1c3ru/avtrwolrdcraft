# Notas — T026/STATE_MACHINE/020001ee (sub-lote 14 do lote 4, T026)

Máquina: `<DownloadTexture>d__19`, typedef 492, token `0x020001ee`,
dono `PazuCore.BlackFridayManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (224 bytes, SHA `d5b3fe5cf17078f2d094556da04b1c887350cca77a4b19e5a3971ee398a553c4`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **56/56 endereços alcançáveis, 6/6 calls, arestas taken idênticas (8/8), RET idêntico (1/1)** ao `census.json` (SHA `21507d76f3dc0fe659e64cf603199b41ea376b54d916fa9637d3be11766126f9`). Janela `0x1c92c1c..0x1c92cfc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Nenhuma divergência** de endereços, calls ou arestas.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 1 classe antes do despacho (`0x1c92c3c`, slot `0x778`, byte `[0x44f9000+0xc27]`); `ldr state` em `0x1c92c48`, `cmp #1` → estado 1 (`0x1c92ca8`), `cbnz -> 0x1c92ca0` (qualquer outro estado → `false`).

   - Estado 0 (`0x1c92c58`): `state=-1`; cadeia estática de 3 loads pelo slot `[0x41ae000+0x778]` (o mesmo slot do class-init) resolve o receptor em `0x1c92c60–0x1c92c70`; receptor nulo → sumidouro; `FileManager.SharedTextureExists(textureName)` em `0x1c92c7c` (corpo em `0x1c92cfc`, fora da janela — NÃO medido); bit 0 claro (não existe) → caminho de download (`0x1c92cb8`); bit 0 setado (existe) → caminho de cache (`0x1c92c84`).

   - Cache (`0x1c92c84`): `onFinish` nulo → sumidouro; delegate `onFinish` invocado indiretamente (`blr x9` em `0x1c92c9c`: `x1` = textureName); `return false` — a máquina COMPLETA na primeira chamada, sem yield, sem retomada no estado 1.

   - Download (`0x1c92cb8`): `Utils.DownloadTextureAndSave` em `0x1c92cd0` (`x0` = textureName, `x1` = onFinish, `x2` = url, `x3` = null, `w4` = 1, `x5` = null) → `Current` = resultado, com write barrier; `state=1` em `0x1c92ce4`, `return true`. O tipo do valor yieldado é desconhecido (corpo não medido); `onFinish` é PASSADO ao download como argumento — se o download o invoca ao concluir, NÃO está provado pelos bytes.

   - Estado 1 (`0x1c92ca8`, terminal): `state=-1`, `return false`. Sem callback, sem limpeza. Em particular, `onFinish` NÃO é invocado neste caminho — se ele for invocado após um download, isso acontece dentro de `DownloadTextureAndSave`, não aqui.

   - Sumidouros: 2 `cbz` → `BL 0x1b88980` em `0x1c92cf8` — que é a ÚLTIMA instrução da janela (`exclusive_stop 0x1c92cfc` = `next_metadata_start` = vaddr de `SharedTextureExists`): se o helper retornar, o fluxo continua dentro do corpo de `SharedTextureExists` — não medido.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 149–163).

3. **Cpp2IL** — `owner.cs` (re-verificado, mesmo arquivo dos filhos 020001ec/020001ed): classe `d__19` nas linhas 128–166 (5 campos: `<>1__state` +0x10, `<>2__current` +0x18, `textureName` +0x20, `onFinish` +0x28, `url` +0x30), factory `DownloadTexture` nas linhas 256–257 com `[IteratorStateMachine]`. Esta é a máquina aninhada que o filho 020001ed (`<DownloadOrLoadTextures>d__18`) yielda nos estados 0 e 1 — o vínculo entre os dois contratos é só a identidade do factory (`DownloadTexture`, token `0x06000eec`, mdi 3819); o contrato do 020001ed não depende dos internos deste.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 56 instr. (censo), 224 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `21507d76…` / `d5b3fe5c…` |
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

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the 2 null paths in this machine.

- **U2** — Unidentified no-metadata call targets and the static access chain: the identity of the class initialized by 0x1b886e8 (slot 0x778), and what the 3-load chain at 0x1c92c60–0x1c92c70 resolves (the SharedTextureExists receiver — candidate: a FileManager singleton/static instance, NOT proven).

- **U3** — Unity scheduler semantics of the `yield return` (DownloadTextureAndSave result) and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (FileManager.SharedTextureExists, Utils.DownloadTextureAndSave) and of the onFinish delegate target; in particular what DownloadTextureAndSave returns (the yield value's type), whether it invokes onFinish upon completion, the meaning of its w4=1 / x5=null arguments, and what the static chain resolves. Note: the census metadata says parameter_count 5 while 6 registers are set (x0–x2, x3, w4, x5).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init, 1 call) and 0x1b88694 (write barrier, 1 call). No allocation helper (0x1b88970) is called in this machine.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and GOT slot meanings: which string/class the single static slot holds (3 adrp sites / 1 distinct slot + guard page) — slot [0x41ae000+0x778], used both for the class-init and for the SharedTextureExists receiver chain — and the delegate-invoke slot offsets (+0x18/+0x28/+0x40 of the onFinish delegate).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, conclusão do download, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- Dois pontos merecem atenção na revisão: (1) o caminho de cache completa a máquina na primeira chamada sem yield, enquanto o caminho de download yielda e termina no estado 1 sem invocar `onFinish` — a assimetria de quem invoca `onFinish` (a máquina no cache, `DownloadTextureAndSave` no download — não provado) é o ponto central deste contrato; (2) o sumidouro é a última instrução da janela, então o comportamento de retorno dele é completamente fora do recorte.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
