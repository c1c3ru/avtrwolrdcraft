# Notas — T026/STATE_MACHINE/020005da (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__2`, typedef 1496, token `0x020005da`,
dono `Game.Store.StoreAvatarPassPurchaseButton`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (232 bytes, SHA `a4a98ebf166aee0512a1a148e1ddf81809232b1975c240d20f3a800fd06f6bee`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `7784bb99087ecf0761b731f7f20217c193e6e98352ac302a7a7657232c895a82`). Cruzamento com o censo: **58/58 endereços alcançáveis, 8/8 calls, 6/6 taken edges idênticos** ao `census.json` (SHA `5fe77b75f8a575fa226185189d1dc01389249757a98bb92041558f74931bdc15`). Janela `0x1d76b0c..0x1d76bf4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d76b44`, `cmp #1` → estado 1 (`0x1d76b70`), `cbnz -> 0x1d76be0` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d76b58`): `state=-1`; `PazuCore.Utils.get_IsEditor`; se NÃO editor → completude direta (T3), pulando a checagem do objeto estático; se editor → checagem do objeto estático (T2).

   - Checagem do objeto estático (`0x1d76b78`, estados 0-editor e 1): objeto estático de GOT `0x41ac000+0xbb8` (tipo não resolvido) vs null (`Object.op_Equality`); se não-nulo → completude (T3: `SyncView` no `<>4__this`, `false`); se nulo → yield null estado 1 (`Current = null`, `true`). O estado 1 NÃO re-checa `get_IsEditor` — enquanto o objeto ficar nulo, o yield null se repete a cada frame, sem limite temporal.

   - Não há `StoreManager.IsDataReady`/`GetStoreData` nem `WaitForSeconds` nesta máquina — diferente dos irmãos 020005b2/020005c0/020005c3/020005cd.

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo em `0x1d76bd4`) → `BL 0x1b88980` em `0x1d76bf0` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 1 vez (`0x1d76ba0`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1454 bytes, SHA `414afaec9215abbbd55c8803c338fbc9cb1a7c7b1b982f2deaafb304dfd74832`, re-verificado): classe `d__2` nas linhas 6–39 (3 campos), factory `Start()` na linha 53. Campos do dono: `_getButton` +0x20, `_activeBadge` +0x28.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr., 232 B, arestas, 8 calls | `census.json` + `census.bin` | `5fe77b75…` / `a4a98ebf…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `7784bb99…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `414afaec…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this path.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the yield-return-null resumes and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the type of the static object checked in editor mode (GOT 0x41ac000+0xbb8) and the body/effects of StoreAvatarPassPurchaseButton.SyncView.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).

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