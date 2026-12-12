# Notas — T026/STATE_MACHINE/020005c3 (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__12`, typedef 1473, token `0x020005c3`,
dono `Game.Store.StoreClaimableItemsWidget`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `46bae91284659251f70d3a9c21891badaae0e41ffe234b3da32f2b2371dc36a7`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `21a06c0861f3180b42c7fc3359ba1754873f1a0197de552af603d9ad09e72d27`). Cruzamento com o censo: **131/131 endereços alcançáveis, 19/19 calls, 10/10 taken edges idênticos** ao `census.json` (SHA `0bcc6eedfad5bdfe227f6d7ff43ed7c160641b7a0c5f210c25e615ad9489acf4`). Janela `0x1d72ee8..0x1d730f4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d72f24`, `cmp #1` → estado 1 (`0x1d73034`), `cbnz -> 0x1d730c0` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d72f38`): `state=-1`; `StoreManager.IsDataReady`; se pronto → completude rápida (T5) sem buscar CanvasGroup nem criar o wait; se não pronto → `GetStoreData` (salvo se o flag `[instance,#0x40]` estiver setado), fetch do CanvasGroup (call não resolvida `0x24f0700`), `set_alpha(0.0f)`, `WaitForSeconds` criado (duração = literal em `0xb30110`, valor não medido) e guardado em `+0x30`; cai na checagem compartilhada.

   - Estado 1 (`0x1d73034`): `state=-1`; cai na checagem compartilhada.

   - Checagem compartilhada (`0x1d7303c`): `IsDataReady` de novo; se não pronto → yield (T4: `Current = wait`, `state = 1`, `true`); se pronto → completude (T5): `set_alpha(1.0f)`, limpa `+0x28` e `+0x30` para null, `Init` no `<>4__this`, `false`. `Current` NÃO é limpo na completude.

   - Sumidouro de nulo: 7 `cbz` convergem para `BL 0x1b88980` em `0x1d730f0` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 41–55; getters com hint `//Length: 8` nas linhas 31/37 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2461 bytes, SHA `31a5906c50c6c0bb01dd491959fc13c1f6446a370191892bd501fe1c9f466931`, re-verificado): classe `d__12` nas linhas 6–41 (4 campos), factory `Start()` na linha 93.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr., 524 B, arestas, 20 calls | `census.json` + `census.bin` | `0bcc6eed…` / `46bae912…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `21a06c08…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `31a5906c…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null-static-instance / null-<>4__this / null-canvasGroup / null-wait paths.

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the exact method behind the 0x24f0700 GetComponent call and its type argument, the name/meaning of the bool flag at [StoreManager instance,#0x40], and the body/effects of StoreClaimableItemsWidget.InitWidget.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The numeric value of the WaitForSeconds duration literal at 0xb30110, and the exact method/type argument of the 0x24f0700 GetComponent call.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.