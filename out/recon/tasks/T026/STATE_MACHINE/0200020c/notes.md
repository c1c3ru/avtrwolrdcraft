# Notas — T026/STATE_MACHINE/0200020c (sub-lote 14 do lote 4, T026, grupo D)

Máquina: `<RestoreAllProducts>d__40`, typedef 522, token `0x0200020c`,
dono `PazuCore.PazuUnityPurchaser`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1312 bytes, SHA `0dad672fa1cac90939d19af7b3bb54c89a1ec7722817f46a84c1b9900d4b5852`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **328/328 endereços alcançáveis, 48/48 calls, arestas taken idênticas (37/37)** ao `census.json` (SHA `75515faa9d2ba37f0be4bb0e2795f644d88cd8407b01d3677c41dfe1881934c1`). Janela `0x1ca3a1c..0x1ca3f3c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. RET único em `0x1ca3f30` (nomeado separadamente, nunca contado como taken).

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ca3b00`, `cmp #1` → estado 1 (`0x1ca3b9c`), `cbnz -> 0x1ca3f14` (qualquer outro estado, incl. -1 → `false`). Guarda lazy-init de 15 classes antes do despacho (`0x1ca3a4c-0x1ca3af4`, flag `[0x44f9000,#0xce4]`).

   - Estado 0 (`0x1ca3b10`): `state=-1`; aloca `<>8__1` (+0x28, `<>c__DisplayClass40_0`) e copia `<>4__this`; aloca `WaitForSeconds` (float da .rodata `0xb2fdfc`); `Current` = WaitForSeconds, estado 1, `return true`. Único yield da máquina.

   - Estado 1 (`0x1ca3b9c`): `state=-1`; aloca a lista `allReceiptsProducts` (closure+0x10, construtor via helper `0x2cefee8`); resolve um método virtual/de interface caminhando a tabela de dispatch da interface (0x1ca3c08–0x1ca3c54; fallback helper `0x1b7ba44`) e o invoca via `blr` em `0x1ca3c60`; `+0x28` do resultado é a coleção de produtos, `[+0x18]` o count; count < 1 → caminho sem receipts (T6).

   - Loop de produtos (`0x1ca3c7c`): índice com cheque de limite (`b.hs` em `0x1ca3c98` → sumidouro de bounds `0x1ca3f38`); por produto com `hasReceipt`: `GetReceiptPayload`, pula se vazio, `Concat` (prefixo estático + payload) e acumula em `x21`, `List.Add` do produto em `allReceiptsProducts` (fast path ou grow helper `0x2cf071c`); flag `w28=1`.

   - Com receipts (`0x1ca3d84`): `Substring(0, length-1)` + `Concat` (prefixo `0x41ae000+0xf0`) → payload; delegate via helper `0x28802a0` (slot `0x41af000+0x428`, callback `b__1`); `VerifyReceipt` (`0x1cea828`, w1=1, payload, delegate) e `return false`.

   - Sem receipts (`0x1ca3e2c`): byte `[<>4__this]+0x3a = 0`; delegate do cache `<>c.<>9__40_0` (owner.cs linha 9) ou construído (slot `0x41af000+0x420`, callback `b__40_0`) e cacheado em `<>c+0x8`; `VerifyReceipt` e `return false`.

   - Sumidouros: 13 `cbz` + 1 `b` → `BL 0x1b88980` em `0x1ca3f34`; 1 `b.hs` → `BL 0x1b88988` em `0x1ca3f38` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 116–130; getters com hint `//Length: 8` nas linhas 106/112 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__40` nas linhas 96–132 (4 campos: `<>4__this` +0x20, `<>8__1` +0x28), factory `RestoreAllProducts` nas linhas 279–280 com `[IteratorStateMachine]`, wrapper público `RestorePurchases` na linha 282; display class `<>c__DisplayClass40_0` (linhas 67–76: `allReceiptsProducts` +0x10, `<>4__this` +0x18; `b__1` linha 74); classe `<>c` (linhas 6–17: `<>9__40_0` +0x8, `b__40_0` linha 15).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA da fila `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, main HEAD `91983211`.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 328 instr. (censo), 1312 B, arestas, 48 calls (censo) | `census.json` + `census.bin` | `75515faa…` / `0dad672f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `46cb9d65…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c508d2ae…` |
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

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified no-metadata call targets (constructor/factory helper 0x2cefee8, interface-fallback helper 0x1b7ba44, list-grow helper 0x2cf071c, delegate-constructor helper 0x28802a0 x2, guard helper 0x1b8885c x2), the virtual/interface callee invoked via blr at 0x1ca3c60, and the identities of the classes initialized by 0x1b886e8 (17 calls).

- **U3** — Unity scheduler semantics of the `yield return new WaitForSeconds(...)` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (Product.get_hasReceipt, GetReceiptPayload, PazuCloudManager.VerifyReceipt, WaitForSeconds..ctor, String helpers) and of the b__1/b__40_0 callbacks and the virtual/interface callee at 0x1ca3c60; in particular what the enumeration returns and what VerifyReceipt does with the payload.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The created closure, list and WaitForSeconds are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: the WaitForSeconds duration (.rodata float at 0xb2fdfc), what the static strings at slots 0x41af000+0x348, +0x158 and 0x41ae000+0xf0 say, what the byte at [<>4__this]+0x3a is, which interface is looked up at slot 0x41af000+0x98, and which object the receiver chain from slot 0x41ae000+0x708 resolves to.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
