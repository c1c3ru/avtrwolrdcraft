# Notas — T026/STATE_MACHINE/0200060f (sub-lote 1 do lote 1, T026)

Máquina: `<SyncAvailableInDurationTimer>d__31`, typedef 1549, token `0x0200060f`,
dono `Game.Store.StorePackItem`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (444 bytes, SHA `be748e2228297f9410b3f7d4f068b21a6ca32b43c26407b503f86707e8c1958c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `16079916daaa16a636ef00fde9ba3c49677932060e6be735aa5b9c93e80fa7e6`). Cruzamento com o censo: **111/111 endereços alcançáveis, 17/17 calls, 7/7 taken edges idênticos** ao `census.json` (SHA `0ef7a1a431c1195fc34c53501889fa413468ebc72c26a73aee6d5030e405503b`). Janela `0x1d9ca90..0x1d9cc4c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly (variante mais trabalhosa do 020005b8 — mesmo padrão de timer, mas com campo `TimeSpan` no dono, `Subtract`/`get_TotalSeconds` e um caminho de completude com `SetActive` + escrita em campos + call virtual):

   - Despacho: `ldr state` em `0x1d9cad0`, `cmp #1` → estado 1 (`0x1d9cb2c`), `cbnz -> 0x1d9cc34` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d9cae4`): `state=-1`; `g__SyncText|31_0` no `<>4__this`; `WaitForSeconds(1.0f)` criado e guardado em `+0x28`; cai no yield compartilhado.

   - Estado 1 (`0x1d9cb2c`): `state=-1`; `elapsed = realtimeSinceStartup - <timeBefore>5__3`; `new TimeSpan(0,0,0,0,(int)(elapsed*1000))` com saturação `+Inf -> INT_MIN` (fcmp/csel, mesmo padrão do 020005b8); `[<>4__this,#0xb0] -= elapsed` (`TimeSpan.Subtract`); `g__SyncText|31_0` de novo; `TotalSeconds <= 0` → completude (T4); senão → yield compartilhado.

   - Yield compartilhado (T3, `0x1d9cbd4`): `Current = wait`, `<timeBefore>5__3 = realtimeSinceStartup`, `state = 1`, `true`. O wait é único, criado no estado 0.

   - Completude (T4, `0x1d9cbfc`): `SetActive(_comingSoon, false)`; escritas no objeto em `[<>4__this,#0x28]` (`+0x48 = 0`, `+0x20 = antigo +0x50` — significado não resolvido); call virtual via vtable `+0x178`/`+0x180` (método exato não resolvido); `false`. `Current` NÃO é limpo na completude.

   - Sumidouro de nulo: 4 `cbz` convergem para `BL 0x1b88980` em `0x1d9cc48` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 1 vez (`0x1d9cb58`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/função local `g__SyncText|31_0`: **não medidos** nesta rodada (só stubs no .cs, linhas 39–53 e 102; getters com hint `//Length: 8` nas linhas 29/35 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (4630 bytes, SHA `397be2f29ccaba050b282a14b097d9883aad00889550036962be7b8a10c5ffce`, re-verificado): classe `d__31` nas linhas 18–53 (5 campos: `<wait>5__2` +0x28, `<timeBefore>5__3` +0x30), factory `SyncAvailableInDurationTimer()` na linha 147, função local `g__SyncText|31_0` na linha 102. Campos do dono: `_priceViewer` +0x38, `_offerViewer` +0x40, `_starsViewer` +0x48, `_comingSoon` +0x50, `_comingSoonText` +0x58, `_avatarPassBadge` +0x60, `_ownedBadge` +0x68, `_resetPackButton` +0x70, `_bundleImage` +0x78, `_comgingSoonBubble` +0x80, `_giftBadge` +0x88, `_coverForReveal` +0x90.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 111 instr., 444 B, arestas, 17 calls | `census.json` + `census.bin` | `0ef7a1a4…` / `be748e22…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `16079916…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `397be2f2…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918, cópia local) | lido, não modificado |
| Aceite do filho / escopo do lote 1 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this / null-_comingSoon / null-[<>4__this,#0x28] paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitForSeconds(1.0f) yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the body/effects of g__SyncText|31_0; the name of the TimeSpan field at [<>4__this,#0xb0]; the type/fields of the object at [<>4__this,#0x28] and the meaning of its field writes (+0x48 = 0, +0x20 = old +0x50); the exact virtual method behind the vtable +0x178/+0x180 call.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.