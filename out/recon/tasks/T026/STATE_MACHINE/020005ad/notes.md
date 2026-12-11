# Notas — T026/STATE_MACHINE/020005ad (sub-lote 1 do lote 1, T026)

Máquina: `<SpawnCoinsAndMoveToRandomPositions>d__6`, typedef 1451, token `0x020005ad`,
dono `Game.Store.CoinAnimationUtils`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1440 bytes, SHA `f73b1b0b9e5137a82eda1d3492849aa29e56ddd916ce5cfc5b7e0b2b1b705bd9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `d1fbb81d9713e273f9e2eeb64003461855a7ae567f6d5a5fe87dd86511af3b07`). Cruzamento com o censo: **360/360 endereços alcançáveis, 51/51 calls, 30/30 taken edges idênticos** ao `census.json` (SHA `00cba9f9fb37279f952b473be29d1675f59875ebcef7a9ec1d11f1b06feb07e5`). Janela `0x1d6e7fc..0x1d6ed9c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d6e8d8`, `cmp #2` → estado 2 (`0x1d6e9f0`), `cmp #1` → estado 1 (`0x1d6ea18`), `cbnz -> 0x1d6ea10` (qualquer outro estado → `false`).

   - Estado 0 (`0x1d6e8f0`): `state=-1` em `0x1d6e8f4` **antes** de qualquer alocação/chamada; `<>c__DisplayClass6_0` alocado e guardado em `+0x38` com `idleMoveAmount`/`idleAnimationDuration` copiados em uma palavra de 64 bits (`+0x10`/`+0x14`); `List<Vector3>` novo em `+0x78`; `SoundManager.Play` em `0x1d6e9ac`; `animationGameObjectInstanse.transform.SetAsLastSibling`; **ajuste da contagem embutido**: `spawnedCoinAmount = (min(amount,30) > 1) ? min(amount,30)+1 : 0` (`cmp #0x1e` + `csel` + `cmp #1` + `csinc`, `0x1d6e9d8–0x1d6e9e8`), `i = 0`; cai direto no corpo do loop **sem yield**.

   - Estado 1 (`0x1d6ea18`): `state=-1`; `i++`; `i>=count` → yield pós-loop (estado 2); senão → corpo do loop.

   - Corpo do loop por moeda (`0x1d6ea38`): `<>c__DisplayClass6_1` novo por moeda; moeda instanciada pelo helper `0x25bb5d4` (forma de Instantiate, não certificada); `transform.set_localScale` com Vector3 estático (valor não medido); `FindValidRandomPosition(...)` e `List<Vector3>.Add` embutido (stride 12, `_version++`); `LeanTween.move(coin, finalPosition, lit 0xb30110).setEase(2)`; `Action` (alvo = display class, método via GOT `0x41b6000+0x1c0`) → `LTDescr.setOnComplete`; `List<GameObject>.Add(coin)` embutido (stride 8, `_version++`, write barrier); `WaitForSeconds` #1 (literal em `0xb2ff08`, valor não medido), `Current = wait`, `state = 1`, `return true`.

   - Pós-loop (`0x1d6ed38`): `WaitForSeconds` #2 (literal em `0xb30018`, valor não medido), `Current = wait`, `state = 2`, `return true`.

   - Estado 2 (`0x1d6e9f0`): `state=-1`; `OnEndAction` nulo → `return false` sem callback; não nulo → invoke por `BLR` em `0x1d6ea0c`, `return false`.

   - Sumidouro de nulo: `cbz` convergem para `BL 0x1b88980` em `0x1d6ed98` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 162–176; getters com hint `//Length: 8` nas linhas 152/158 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (7046 bytes, SHA `f3b60ce1fee4762d06f911a857e03cea777e4cdd40e5c76838113fc25c226614`, re-verificado — mesmo arquivo do filho anterior): classe `d__6` nas linhas 130–178 (15 campos), `<>c__DisplayClass6_0` nas linhas 34–40 (2 campos), `<>c__DisplayClass6_1` nas linhas 44–52 (2 campos + `b__0` na linha 51), `FindValidRandomPosition` na linha 189, factory `SpawnCoinsAndMoveToRandomPositions` nas linhas 198–199 com `[IteratorStateMachine]` e defaults `idleMoveAmount = 1`, `idleAnimationDuration = 1`, `spawnRadius = 1`, `minSpawnDistance = 1`, `OnEndAction = null`.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 360 instr., 1440 B, arestas, 51 calls | `census.json` + `census.bin` | `00cba9f9…` / `f73b1b0b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d1fbb81d…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f3b60ce1…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine.

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the instantiate-shape helper and before LeanTween.move (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the two WaitForSeconds yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback targets, side effects, exceptions and thread behavior for OnEndAction and for the per-coin Action (probable b__0 target, NOT certified); which sound SoundManager.Play plays; LeanTween onComplete dispatch and reentrancy unobserved.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation), the List<Vector3> init helper 0x2d49ce8, the instantiate-shape helper 0x25bb5d4, and the two List grow-path helpers 0x2d4a57c (Vector3) and 0x2cf071c (GameObject).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The two WaitForSeconds durations (float32 at 0xb2ff08 and 0xb30018), the LeanTween.move duration (float32 at 0xb30110), and the identity/value of the static Vector3 used for set_localScale.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.