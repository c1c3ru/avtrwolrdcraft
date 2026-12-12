# Notas — T026/STATE_MACHINE/020001fc (sub-lote 14 do lote 4, T026, grupo D)

Máquina: `<TryLoadSharedTextureAsyncInternal>d__50`, typedef 506, token `0x020001fc`,
dono `PazuCore.FileManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1400 bytes, SHA `26b27c1c467606e4268bec93f92abedc60e568914b098e66a52b9166a4b2b04d`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **350/350 endereços alcançáveis, 51/51 calls, arestas taken idênticas (58/58)** ao `census.json` (SHA `a2fdfe94fd33e17b085a97f0dfd166f3d756b678700467cf38c3ccd34c21ada7`). Janela `0x1c98e18..0x1c99390`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. RET único em `0x1c99160` (nomeado separadamente, nunca contado como taken).

2. **Tabela de transições T0–T11** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1c98eec`, `sub #1 / cmp #2 / b.lo` → estados 1 ou 2 (`0x1c98f7c`), `sub #3 / cmp #2 / b.hs` → estado 0 ou outro (`0x1c98fdc`), `cbnz -> 0x1c9914c` (qualquer outro estado, incl. -1 → `false`). Guarda lazy-init de 14 classes antes do despacho (`0x1c98e40-0x1c98edc`, flag `[0x44f9000,#0xc64]`).

   - Estado 0, parte 1 (`0x1c98fe0`): `state=-1`; aloca `<>8__1` (+0x38, `<>c__DisplayClass50_0`) e copia `textureName`, `<>4__this`, `assign`; `IsNullOrEmpty(textureName)` → `SystemLogError` (slot `0x41ae000+0xa18`) + `assign(null)` via `blr` em `0x1c99148` + `return false`.

   - Estado 0, parte 2 (`0x1c990c8`): `IsAndroidBuild`; Android exige `<>4__this` não-nulo; não-Android exige `[<>4__this]+0x30` não-vazio (senão `SystemLogError` slot `+0xa40` + `assign(null)` + `false`). Lookup de request concluída via helper `0x28fb570` (out em `sp+8`): achou → `assign(texture)` + `false`. Lookup de request existente (out em `&<existingRequest>5__2`): pendente → `Current=null`, estado 1, `return true`.

   - Estado 0, parte 3 (`0x1c991ac`): `SharedTextureExists` falso → `assign(null)` + `false`. Verdadeiro → aloca `<newRequest>5__3` (+0x48), registra via helper `0x28f9d64`, resolve o caminho via `GetSharedTexturePathFromName`, `success=0`; Android → `GetTexture2DAsync` (delegate via helper `0x28802a0`, slot `+0xc10`), `Current` = IEnumerator aninhado, estado 3; não-Android → URL via `StartsWith`+`Concat`, `DownloadTexture` (delegate slot `+0xc18`), `Current` = IEnumerator aninhado, estado 4.

   - Estados 1/2 (`0x1c98f7c`): `state=-1`; `<existingRequest>5__2.isDone` (`AsyncTextureRequest+0x10`): não → `Current=null`, estado 2, `return true`; sim → helper `0x28fb570` (out em `sp`) e `assign(texture)` ou `assign(null)` via `blr` em `0x1c99148`, `return false`.

   - Estados 3/4 (`0x1c98f0c`): `state=-1`; `closure.success` (`+0x28`): 0 → `assign(null)` via `blr` em `0x1c98f3c`, `false`; != 0 → `<newRequest>5__3.isDone=1` + helper `0x28fb260`, `false`. Quem seta `success` não foi medido (U4).

   - Sumidouro: 33 `cbz` + 1 `b` → `BL 0x1b88980` em `0x1c9938c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 202–216; getters com hint `//Length: 8` nas linhas 192/198 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__50` nas linhas 178–218 (8 campos: `textureName` +0x20, `<>4__this` +0x28, `assign` +0x30, `<>8__1` +0x38, `<existingRequest>5__2` +0x40, `<newRequest>5__3` +0x48), factory `TryLoadSharedTextureAsyncInternal` nas linhas 370–371 com `[IteratorStateMachine]`, wrapper público `TryLoadSharedTextureAsync` na linha 368; display class `<>c__DisplayClass50_0` (linhas 14–27: `textureName` +0x10, `<>4__this` +0x18, `assign` +0x20, `success` +0x28; `b__0` linha 24, `b__1` linha 26); `AsyncTextureRequest` (linhas 220–226: `isDone` +0x10).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA da fila `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, main HEAD `91983211`.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 350 instr. (censo), 1400 B, arestas, 51 calls (censo) | `census.json` + `census.bin` | `a2fdfe94…` / `26b27c1c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `658fc452…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `572b9289…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | ver result.json |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified no-metadata call targets (request-lookup helper 0x28fb570 x3, completion helper 0x28fb260, request-register helper 0x28f9d64, delegate-constructor helper 0x28802a0 x2) and the identities of the classes initialized by 0x1b886e8 (15 calls).

- **U3** — Unity scheduler semantics of the `yield return null` and the nested-IEnumerator yields and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (SharedTextureExists, GetSharedTexturePathFromName, AndroidFileManager.GetTexture2DAsync, Utils.DownloadTexture, String helpers, Utils helpers) and of the assign delegate target and the b__0/b__1 callbacks; in particular what sets closure.success (+0x28) and what the request-lookup helpers return in their out-params. Note: GetTexture2DAsync is the factory of the sibling child T026/STATE_MACHINE/020001e0, not certified here.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The created AsyncTextureRequest objects and the nested IEnumerators are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and string meanings: what the LogError strings at static slots 0x41ae000+0xa18 and +0xa40 say, what the StartsWith prefix at 0x41ac000+0xf30 is, what the Concat prefixes at 0x41ae000+0x430 and +0x8c0 are, and what the FileManager fields +0x30, +0x48 and +0x68 hold.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
