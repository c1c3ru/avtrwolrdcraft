# Notas — T026/STATE_MACHINE/0200041d (sub-lote 17 do lote 4, T026)

Máquina: `<DownloadJson>d__37`, typedef 1051, token `0x0200041d`,
dono `PazuCore.AF.Feed.FeedDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1168 bytes, SHA `e99b4b867cd5a22d4a0d9c458bc51095375bc935efb8193471c05867965cc88a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **292/292 endereços alcançáveis, 49/49 calls, arestas taken idênticas (26/26, strict; RET separado, 1/1)** ao `census.json` (SHA `2bf519acb844647c58da44eed702b2b0e150a7ffbc9bdac5c24a046e6524fea4`). Janela `0x1d19460..0x1d198f0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly (2 estados):

   - Entrada + guarda lazy-init (`0x1d19460`–`0x1d19580`): flag em `[0x44fa000+0x205]`; se setada, `tbnz` em `0x1d19484` pula para o despacho; se limpa, 20 `BL 0x1b886e8` (GOT `0x41ae000+0x6d8`, `0x41ad000+0x930`, `0x41ae000+0xd48`, `0x41ad000+0x938`, `0x41ad000+0xb78`, `0x41b1000+0x7b8`, `0x41b1000+0x278`, `0x41b1000+0x280`, `0x41b3000+0xa28`, `0x41b3000+0xa30`, `0x41b3000+0xa38`, `0x41b3000+0xa40`, `0x41b3000+0x978`, `0x41b2000+0x168`, `0x41ac000+0xba0`, `0x41b3000+0xa48`, `0x41b3000+0xa18`, `0x41b0000+0xa50`, `0x41b2000+0xfe0`, `0x41b3000+0xa50`), depois flag = 1.

   - Despacho (`0x1d19580`–`0x1d19590`): `cmp #1` → estado 1 (`0x1d19898`); `cbnz -> 0x1d198b0` (qualquer outro estado, incluindo -1, → `false`); fallthrough é o estado 0.

   - Estado 0, parte 1 — closure (`0x1d19594`–`0x1d1960c`): `state=-1`; aloca `<>c__DisplayClass37_0` (`BL 0x1b88970` em `0x1d195ac`), `Object..ctor` em `0x1d195b8`, guarda em `<>8__1` (`+0x30`); `closure.lastFeedId` (`+0x18`) = `lastFeedId` (`+0x20`); `closure.<>4__this` (`+0x20`) = `<>4__this` (`+0x28`); `closure.op` (`+0x10`) = string estática de GOT `0x41b3000+0xa40`.

   - Estado 0, parte 2 — idioma (`0x1d19610`–`0x1d196c8`): aloca o objeto construtor de URL (`BL 0x1b88970` em `0x1d1961c`), helper não identificado `0x28f8fa8` em `0x1d19630`; `PlayerPrefs.GetString` (`0x3cc5a70`) em `0x1d19650`; `LocalizationInfo.GetLanguageCodeAndCountryCode` (`0x23d76bc`) em `0x1d1966c` preenche `closure.languageCode` (`+0x28`); `String.IsNullOrEmpty` (`0x31dffdc`) em `0x1d19678` e `String.op_Inequality` (`0x31df55c`) em `0x1d19694`; se a string do PlayerPrefs for nula/vazia ou igual ao idioma, o bloco de idioma é pulado (`tbnz` em `0x1d1967c`, `tbz` em `0x1d19698` → `0x1d196cc`); senão helper não identificado `0x28f9d50` em `0x1d196c8` anexa a parte de idioma.

   - Estado 0, parte 3 — argumentos da URL (`0x1d196cc`–`0x1d19774`): helper `0x28f9d50` em `0x1d196f8` anexa o idioma; helper de factory `0x1b88864` em `0x1d19714` constrói um valor a partir do literal 1 e `0x28f9d50` em `0x1d19730` o anexa; se `_currentFeedData` (`+0x78`) não for nulo, seu campo `+0x18` alimenta `0x1b88864` em `0x1d19758` e `0x28f9d50` em `0x1d19774` anexa o resultado (o campo `+0x18` de FeedData não tem nome neste owner.cs — U10).

   - Estado 0, parte 4 — feed id + URL final (`0x1d19778`–`0x1d19804`): se `closure.lastFeedId.HasValue`, helpers `0x2e5c4fc` (`0x1d19794`), `0x1b88864` (`0x1d197a8`) e `0x28f9d50` (`0x1d197c4`) anexam a parte do feed id; URL final alocada (`BL 0x1b88970` em `0x1d197cc`), helpers `0x28f8fa8` (`0x1d197d8`) e `0x28f9d50` (`0x1d197f8`) combinam o construtor nela; `closure.isDone` (`+0x30`) = false em `0x1d19804`.

   - Estado 0, parte 5 — envio (`0x1d19808`–`0x1d19894`): segunda guarda lazy-init (flag `[0x44f9000+0xcd2]`, GOT `0x41ae000+0xe80`, um `BL 0x1b886e8` em `0x1d1981c`); delegate alocado (`BL 0x1b88970` em `0x1d19854`) e construído por helper `0x28802a0` em `0x1d19870` (x1 = closure, x2 = estático GOT `0x41b3000+0xa28` — plausivelmente `<DownloadJson>b__0`, owner.cs line 16, NÃO provado); `PazuCloudManager.SendOperation` (`0x1cde9e0`) em `0x1d19890` (x1 = `closure.op`, x2 = URL final, x3 = delegate, w4 = 1, x5 = null).

   - Estado 1 (`0x1d19898`–`0x1d198b4`): `state=-1`; se `closure.isDone` (`+0x30`) → `return false` (completa); senão yield null (`Current = null`, próximo estado 1) em `0x1d198b8`–`0x1d198cc` e `return true` (`ret` em `0x1d198e8`).

   - Sumidouro: 15 `cbz` → `BL 0x1b88980` em `0x1d198ec` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/factory: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado, mesmo arquivo da irmã 0200041c): classe `d__37`, owner.cs line 60 (5 campos: `<>1__state` +0x10, owner.cs line 62; `<>2__current` +0x18, owner.cs line 63; `lastFeedId` Nullable<Int32> +0x20, owner.cs line 64; `<>4__this` +0x28, owner.cs line 65; `<>8__1` +0x30, owner.cs line 66); display class `<>c__DisplayClass37_0`, owner.cs line 6 (`op` +0x10, owner.cs line 8; `lastFeedId` +0x18, owner.cs line 9; `<>4__this` +0x20, owner.cs line 10; `languageCode` +0x28, owner.cs line 11; `isDone` +0x30, owner.cs line 12; callback `<DownloadJson>b__0`, owner.cs line 16); factory `DownloadJson` com `[IteratorStateMachine]`, owner.cs lines 168-169; `.ctor`, owner.cs line 81; `MoveNext`, owner.cs line 83; `get_Current`, owner.cs line 86 e owner.cs line 89; `Reset`, owner.cs line 92; `Dispose`, owner.cs line 95; hints `//Length: 8`, owner.cs line 71 e owner.cs line 77.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 292 instr. (censo), 1168 B, arestas, 49 calls (censo) | `census.json` + `census.bin` | `2bf519ac…` / `e99b4b86…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `14fb9027…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a94fa6b0…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Observação (não é divergência): esta máquina é o enumerador aninhado que a irmã `0200041c` (`<DownloadDataFromServerIfNeeded>d__33`) entrega como `Current` e aguarda — o handoff é registrado como dependência explícita (U12), sem afirmar nada do ciclo de vida da irmã, que tem contrato próprio neste mesmo sub-lote. Segunda observação: o texto exato da URL montada não foi recuperado (helpers não identificados `0x28f8fa8`/`0x28f9d50` e strings estáticas sem valores) — registrado em U10, não como divergência.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 15 caminhos null.
- **U2** — Helpers sem metadados 0x28f8fa8, 0x28f9d50, 0x1b88864, 0x2e5c4fc, 0x28802a0; identidades das classes do lazy-init, do receptor de SendOperation e do método do delegate de callback (plausivelmente `<DownloadJson>b__0`, não provado).
- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — sem duração medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (PlayerPrefs.GetString, GetLanguageCodeAndCountryCode, String.IsNullOrEmpty/op_Inequality, PazuCloudManager.SendOperation) e do callback `<DownloadJson>b__0` — em particular o que define `closure.isDone`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b88980 (null sink).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. Em particular, se o callback ainda roda após parada/destruição do host, desconhecido.
- **U8** — Estrutura interna de factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; como a coroutine é iniciada (call site de StartCoroutine, comportamento host-null).
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada.
- **U10** — Identidades estáticas e valores de strings: o campo `+0x18` de FeedData, o texto exato da URL e os valores das strings estáticas (op, chave/default do PlayerPrefs, partes da URL), e o mapeamento de argumentos de SendOperation.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina.
- **U12** — Dependência da máquina irmã 0200041c (`<DownloadDataFromServerIfNeeded>d__33`): esta máquina é conduzida como enumerador aninhado pela irmã, mas a condução dela (wrapper StartCoroutine, comportamento de parada) não é certificada aqui.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9) e do handoff com a irmã 0200041c (U12).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, main HEAD `91983211`).
