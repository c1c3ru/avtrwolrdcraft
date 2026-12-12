# Notas — T026/STATE_MACHINE/02000275 (sub-lote 15 do lote 4, T026)

Máquina: `<DownloadTextureAndSave>d__51`, typedef 627, token `0x02000275`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (564 bytes, SHA `63f1710c3803f6278e97fa437d8057f4436ac22ba8a63d0a1439ec6ec3c6c1f9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **141/141 endereços alcançáveis, 20/20 calls, arestas taken idênticas (19/19)** ao `census.json` (SHA `c6d4a48dfc69b5e41c4fb0f857e1791fe0487f840918eed9376912ded471b65a`), mais 1 RET em `0x1cbead4`. Janela `0x1cbe988..0x1cbebbc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbe9dc`, `cmp #2` → estado 2 (`0x1cbeaa0`), `cmp #1` → estado 1 (`0x1cbead8`), `cbnz -> 0x1cbeac4` (qualquer outro estado → `false`). Guarda lazy-init de 4 classes antes do despacho (`0x1cbe9ac-0x1cbe9d0`).

   - Estado 0 (`0x1cbe9f4`): `state=-1`; aloca o closure `<>c__DisplayClass51_0` (com `data` inicializado em null), constrói o delegate `Action<Byte[]>` (`b__0`); chama `PazuCore.Utils.DownloadTexture(url, null, delegate)` em `0x1cbea80`; o `IEnumerator` interno vai para `Current`; `state=1` (via `stur [x19,#-8]`, pois `x19` é `this+0x18` após o store com writeback); `return true`.

   - Estado 1 (`0x1cbead8`): `state=-1`; `closure.data` nulo → `onFailed()` (se não-nulo) e `return false` (T3). Com dados: `isSharedTexture` e `IsAndroidBuild()` decidem o save — compartilhado + Android → `SaveSharedTextureAsync`, resultado em `Current`, `state=2`, `return true` (T4); compartilhado + não-Android → `SaveSharedTexture` síncrono e salto direto para o corpo do estado 2 (T5); não-compartilhado → `SaveTexture` síncrono e salto direto para o corpo do estado 2 (T6).

   - Estado 2 (`0x1cbeaa0`): `state=-1`; `assign(name)` via `blr` (nulo → sumidouro); `return false` (T7). Os caminhos síncronos de save reutilizam esse corpo sem passar pelo despacho de estado.

   - Sumidouro: 6 `cbz` → `BL 0x1b88980` em `0x1cbebb8` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 279–293). Esta máquina não tem `<>m__Finally1` (sem try/finally na classe .cs).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__51` nas linhas 255–295 (8 campos: `url` +0x20, `<>8__1` +0x28, `isSharedTexture` +0x30, `name` +0x38, `assign` +0x40, `onFailed` +0x48), display class `<>c__DisplayClass51_0` nas linhas 67–75 (`data` +0x10, `b__0` linha 73), factory `DownloadTextureAndSave` nas linhas 701–702 com `[IteratorStateMachine]`.
4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 141 instr. (censo), 564 B, arestas, 20 calls (censo) | `census.json` + `census.bin` | `c6d4a48d…` / `63f1710c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f40ee714…` (capstone 5.0.7) |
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

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified no-metadata call target (delegate-constructor helper 0x28802a0) plus the identities of the 4 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return <IEnumerator>` (nested coroutine) and `yield return <async-save result>` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (PazuCore.Utils.DownloadTexture, IsAndroidBuild, FileManager.SaveSharedTextureAsync/SaveSharedTexture/SaveTexture, <DownloadTextureAndSave>b__0, the assign/onFailed delegate targets) — in particular what b__0 does with the bytes (presumed from the field/method names to store them into closure.data, NOT proven), what the save calls write to disk, and what the async save result yielded in Current is.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier) and 0x1b88970 (allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The inner IEnumerator and the async save result in Current are never observed or disposed by this machine; whether Unity disposes them on stop/completion is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and literal meanings: the FileManager receiver identity (presumably the FileManager instance, NOT proven), the class/method pointers in the static slots (identified by shape/context only), and the meanings of the extra SaveTexture/SaveSharedTexture arguments.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
