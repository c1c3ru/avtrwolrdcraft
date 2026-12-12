# Notas — T026/STATE_MACHINE/020003b1 (sub-lote 17 do lote 4, T026)

Máquina: `<InvisibleCheck>d__19`, typedef 943, token `0x020003b1`,
dono `PazuCore.AF.MyGames.MyGamesTextureComponent`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (128 bytes, SHA `d665e6f13945da57681556d10e5819b7e0a90f2844f44999097e25814b6dcd2a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **32/32 endereços alcançáveis, 3/3 calls, arestas taken idênticas (7/7)** ao `census.json` (SHA `18df167700807bb8313bbd61b08ec8e7876ceb9a975734b9fe75ea925e6ca653`), RET em `0x1cfd8f8`. Janela `0x1cfd880..0x1cfd900`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly: despacho: `ldr state` em `0x1cfd884`, `cmp #1` → estado 1 (`0x1cfd8ac`), `cbnz -> 0x1cfd8f0` (qualquer outro estado → `false`); `<>4__this` carregado em `x0` antes do despacho (`0x1cfd88c`). Estado 0 (`0x1cfd89c`): `state=-1`, `loopsCounter=0`; bloco de yield compartilhado (`0x1cfd8c8`): `Current = _invisbileCheckWaitInterval` (+0x58 do dono), `state=1`, `return true`. Estado 1 (`0x1cfd8ac`): `state=-1`, `loopsCounter++`, `>= 2` → `ReleaseTexture` em `0x1cfd8ec` e `return false`; senão yield de novo. Total: exatamente 2 yields; conclusão na 3ª chamada de MoveNext. Sem guarda lazy-init e sem alocação nesta janela. Achado: a janela medida **não contém nenhum teste de visibilidade** — o nome é `InvisibleCheck`, mas o MoveNext só conta voltas, espera e libera a textura; o que observa invisibilidade vive fora deste recorte (U4/U10). Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cfd8fc` (última instrução da janela); efeitos desconhecidos (U1). `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 26–40; getters com hint `//Length: 8` nas linhas 16/22 — hint, não corpo medido).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__19` nas linhas 6–42 (4 campos: `<>4__this` +0x20, `<loopsCounter>5__2` +0x28), factory `InvisibleCheck` nas linhas 57–58 com `[IteratorStateMachine]`; `_invisbileCheckWaitInterval` readonly WaitForSeconds +0x58 (linha 52, grafia `invisbile` no .cs); `INVISIBLE_CHECK_INTERVAL = 1` (linha 44); `ReleaseTexture` linha 70.
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 32 instr. (censo), 128 B, arestas, 3 calls (censo) | `census.json` + `census.bin` | `18df1677…` / `d665e6f1…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `406b77a7…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a0e3424c…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, baixado da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `specs_sub-batch-17.json` | `e7329342…` |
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
- **U2** — Unidentified no-metadata call targets: none in this window. The guard helper 0x1b8885c is NOT called here, and no lazy class-init guard (0x1b886e8) appears either. Open identity: the _invisbileCheckWaitInterval object itself — where it is constructed and what duration it carries (see U10).
- **U3** — Unity scheduler semantics of the `yield return WaitForSeconds` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Body of the managed callee ReleaseTexture; the duration of the yielded _invisbileCheckWaitInterval; and where the actual invisibility check happens — the measured MoveNext window contains no visibility test at all (only the loop counter, the wait yield and the release), so whatever observes invisibility between yields lives outside this window.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b88694 (write barrier). The absence of the lazy class-init and allocation helpers from this window is measured; why they are absent is not proven.
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The shared WaitForSeconds object is a field of the owner (not owned by this machine); whether anything stops the coroutine when the host is destroyed is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and values: the duration of _invisbileCheckWaitInterval and whether it equals INVISIBLE_CHECK_INTERVAL (1); and what, if anything, observes invisibility — the owner fields that would carry that state are never read in this window.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
