# Notas — T026/STATE_MACHINE/02000644 (sub-lote 10 do lote 2, T026)

Máquina: `<PlayItemsFlyingAway>d__0`, typedef 1602, token `0x02000644`,
dono `Game.ScavengerHunt.Level.Treetop.SHTreetopAnimator`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2484 bytes, SHA `2f922623d7d2a4c0f4fe2a2c41dc3dc1280591a238c293743aa531e57d3f357a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **621/621 endereços alcançáveis, 98/98 calls, arestas taken idênticas (74/74)** ao `census.json` (SHA `f167b02242c1a57e77b153209384eaa5120281420d85296b6f3821478c53dd56`). Janela `0x1daf8e0..0x1db0294`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dafa58`, `cmp #2` → estado 2 (`0x1dafcb0`), `cmp #1` → estado 1 (`0x1dafcbc`), `cbnz -> 0x1db0268` (qualquer outro estado → `false`). Guarda lazy-init de 26 classes antes do despacho (`0x1daf914-0x1dafa48`).

   - Estado 0, parte 1 (`0x1dafa74`): `state=-1`; aloca `<>8__1` (+0x30) e uma lista local; itera o array do handler (`GetPDPrefab` em `0x1dafb30`): prefab nulo → pula; helper `0x24f0964` nulo → `LogError`; sprite nulo → adiciona à lista; sprite presente → `LogError`.

   - Estado 0, parte 2 (`0x1dafef4`): aloca `<flyingItems>5__2` (+0x40); por sprite: `GameObject` nomeado (`Concat` + índice), pai `dropArea`, `SpriteRenderer` com o sprite, `sortingOrder=50`, `localPosition` (x = base - 1 + índice*passo da .rodata `0xb2f0e24`); transform adicionado à lista.

   - Estado 0, parte 3 (`0x1db0134`): `finishCounter = 0`; por item, `LeanTween.moveLocalY(go, 2.0, 1.0).setEaseOutExpo().setOnComplete(b__0)` (ação cacheada em `<>9__0`); check compartilhado: `finishCounter != count` → yield estado 1; `count == 0` → conclusão.

   - Estado 1 (`0x1dafcbc`): `state=-1`; re-check: `!=` → yield estado 1; `==` e `< 1` → conclusão; `==` e `>= 1` → loop de animação (`0x1dafcf0`): por item, closure `<>c__DisplayClass0_1` (`xEnd = pos.x + (((i+1)/count) - 0.5) * 40.0`) e `LeanTween.value(go, 0.0, 1.0, .rodata 0xb2fd3c).setEaseInExpo().setOnUpdate(b__1).setOnComplete(b__2)`; depois conclusão.

   - Estado 2 (`0x1dafcb0`): `state=-1`; re-check da conclusão: `!=` → yield estado 2; `==` → `onFinish()` via `blr` em `0x1dafee8`, `return false`.

   - Sumidouros: 36 `cbz` → `BL 0x1b88980` em `0x1db022c`; 1 `b.hs` (cheque de limite do loop 1, `0x1dafb1c`) → `BL 0x1b88988` em `0x1db0290` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 49–73; getters com hint `//Length: 8` nas linhas 49/55 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__0` nas linhas 36–75 (7 campos: `handler` +0x20, `dropArea` +0x28, `<>8__1` +0x30, `onFinish` +0x38, `<flyingItems>5__2` +0x40), factory `PlayItemsFlyingAway` nas linhas 78–79 com `[IteratorStateMachine]`; display classes `<>c__DisplayClass0_0` (linhas 6–18: `finishCounter` +0x10, `<>9__0` +0x18, `<>9__2` +0x20; `b__0` linha 14, `b__2` linha 16) e `<>c__DisplayClass0_1` (linhas 21–33: `position` +0x10, `xStart` +0x18, `xEnd` +0x1c, `startPosition` +0x20, `obj` +0x28; `b__1` linha 31).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/tasks_main.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 621 instr. (censo), 2484 B, arestas, 98 calls (censo) | `census.json` + `census.bin` | `f167b022…` / `2f922623…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d2d21923…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `8a82127b…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/tasks_main.json` (rev 2087, baixado da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified no-metadata call targets (constructor/factory, list index/grow, component fetch, delegate constructor, prefab helper) and the guard helper 0x1b8885c (exact semantics of the pre-call guard), plus the identities of the classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (GetPDPrefab, LeanTween.moveLocalY/value, LTDescr setters, onFinish delegate target) and of the b__0/b__1/b__2 callbacks; in particular what increments finishCounter — the wait loop terminates only if those callbacks increment it, which is presumed from the field name and the wait logic, NOT proven.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The created GameObjects and running tweens are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata float meanings: which list is iterated, what the LogError suffixes and the name prefix say, and what the two static floats and the two .rodata floats (0xb2fd3c, 0xb2f0e24) and the 40.0f factor (0x42200000) denote in game terms.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2087 (`batch-02/tasks_main.json`, SHA `dd1564be…`, baixado da main HEAD `08a0ac61` nesta rodada).