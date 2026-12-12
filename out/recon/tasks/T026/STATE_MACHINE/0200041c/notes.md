# Notas — T026/STATE_MACHINE/0200041c (sub-lote 17 do lote 4, T026)

Máquina: `<DownloadDataFromServerIfNeeded>d__33`, typedef 1050, token `0x0200041c`,
dono `PazuCore.AF.Feed.FeedDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (404 bytes, SHA `cd35085232ed76a5cc3799d8dfa7d6c300f1c742950a3c6f228ea45968f15954`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **101/101 endereços alcançáveis, 12/12 calls, arestas taken idênticas (18/18, strict; RET separado, 1/1)** ao `census.json` (SHA `a2cc74a0acde29830dd87b5cf3a353747e3dfbb7f0f9cc833ac37c8966dcf9ea`). Janela `0x1d19280..0x1d19414`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly (3 estados):

   - Entrada + guarda lazy-init (`0x1d19280`–`0x1d192bc`): flag em `[0x44fa000+0x204]`; se limpa, 2 `BL 0x1b886e8` (GOT `0x41b1000+0x278`, `0x41ae000+0xf98`).

   - Despacho: `cmp #2` → estado 2 (`0x1d192f4`), `cmp #1` → estado 1 (`0x1d19338`), `cbnz -> 0x1d192ec` (qualquer outro estado, incluindo -1, → `false`).

   - Estado 0 (`0x1d192d8`): `state=-1`; se `IsGettingDataFromServer` (`+0x88`) já setado → conclui sem iniciar; senão seta a flag; se `lastFeedId` tem valor, pula o timestamp; senão grava `Time.realtimeSinceStartup` em `_lastGettingDataFromServerCallTime` (`+0x8c`); segue para o corpo compartilhado.

   - Corpo compartilhado (estado 0 e estado 1, `0x1d19340`): segunda guarda lazy-init (flag `[0x44f9000+0xf11]`); byte estático `[x8,#0x20]` setado → chama `DownloadJson(lastFeedId)` (`0x1d18cb0`) e yield do enumerador aninhado (`Current`, próximo estado 2); byte limpo → yield null (próximo estado 1, re-loop).

   - Estado 2 (`0x1d192f4`): `state=-1`; se `_currentFeedData` (`+0x78`) não nulo, `AddTorequiredTexturesIfNeeded([feed+0x10])` e `UpdateRemoteTexturesGC()`; `IsReady = (_currentFeedData != null)`; limpa `IsGettingDataFromServer`; `return false`.

   - Sumidouro: 3 `cbz` → `BL 0x1b88980` em `0x1d19410` (última instrução da janela); efeito desconhecido (U1). O caso `_currentFeedData` nulo (`cbz` em `0x1d19304`) NÃO vai ao sumidouro: pula as chamadas e computa `IsReady` a partir do teste de null.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/factory: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__33`, owner.cs line 21 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `lastFeedId` Nullable<Int32> +0x28), classe irmã `d__37`, owner.cs line 60, factory `DownloadDataFromServerIfNeeded` com `[IteratorStateMachine]`, owner.cs lines 165-166; `<IsReady>` +0x75, owner.cs line 113; `_currentFeedData` +0x78, owner.cs line 114; `<IsGettingDataFromServer>` +0x88, owner.cs line 117; `_lastGettingDataFromServerCallTime` +0x8c, owner.cs line 118; constante `ALLOW_GETTING_DATA_AGAIN_AFTER_DURATION = 60`, owner.cs line 111 (nunca lida nesta janela, U10).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 101 instr. (censo), 404 B, arestas, 12 calls (censo) | `census.json` + `census.bin` | `a2cc74a0…` / `cd350852…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `505c8768…` (capstone 5.0.7) |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Observação (não é divergência): esta máquina entrega como `Current` o enumerador da máquina irmã `0200041d` (`<DownloadJson>d__37`) e retoma no estado 2 quando ele termina — o handoff é registrado como dependência explícita (U12), sem afirmar nada do ciclo de vida do irmão, que tem contrato próprio neste mesmo sub-lote.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 3 caminhos this-null.
- **U2** — Guard helper 0x1b8885c sem metadados, identidades das classes do lazy-init e do byte estático que controla o yield de download.
- **U3** — Semântica do scheduler Unity (`yield return IEnumerator` aninhado, `yield return null`, StartCoroutine) — sem duração medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (AddTorequiredTexturesIfNeeded, UpdateRemoteTexturesGC, DownloadJson, Time.get_realtimeSinceStartup).
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b8885c (guard), 0x1b88980 (null sink).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. Em particular, se uma parada/destruição limpa `IsGettingDataFromServer`, desconhecido.
- **U8** — Estrutura interna de factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; como a coroutine é iniciada (call site de StartCoroutine, comportamento host-null).
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada.
- **U10** — Identidades estáticas e constantes: o campo `+0x10` de FeedData, o byte estático do gate de download, e se/como o intervalo de 60 s é aplicado (a constante não é lida nesta janela).
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina.
- **U12** — Dependência da máquina irmã 0200041d (`<DownloadJson>d__37`): esta máquina entrega o enumerador dela como `Current` e retoma no estado 2 só quando ele termina, mas o ciclo de vida do irmão não é certificado aqui.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9) e do handoff com a irmã 0200041d (U12).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, main HEAD `91983211`).
