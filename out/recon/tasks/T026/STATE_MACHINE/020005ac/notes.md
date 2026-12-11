# Notas — T026/STATE_MACHINE/020005ac (sub-lote 1 do lote 1, T026)

Máquina: `<MoveAllCoinsToEnd>d__9`, typedef 1450, token `0x020005ac`,
dono `Game.Store.CoinAnimationUtils`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1048 bytes, SHA `c2588a89e6b03ca8b2dbd7aea510eafe2a32586b041e127460692b993b284a31`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `ed66fca94e2a8943c4bf820e1b254c5f7a115e923d27bc2dbf0e59f5962cac79`). Cruzamento com o censo: **262/262 endereços alcançáveis, 45/45 calls, 27/27 taken edges idênticos** ao `census.json` (SHA `cd298d7e75dd08dbe37fa3b430129c12781b6768634862a0145f73fac85abad3`). Janela `0x1d6e398..0x1d6e7b0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d6e440`, `cmp #2` → estado 2 (`0x1d6e538`), `cmp #1` → estado 1 (`0x1d6e544`), `cbnz -> 0x1d6e650` (qualquer outro estado → `false`).

   - Estado 0 (`0x1d6e458`): `state=-1` em `0x1d6e45c` **antes** de qualquer alocação/chamada; `<>c__DisplayClass9_0` alocado e guardado em `+0x40`; `parentGameObject`/`currencyViewerText`/`coinsEarned`/`onComplete` copiados para a display class (`+0x18`/`+0x20`/`+0x28`/`+0x30`, offsets confirmados no .cs, linhas 57–63); `SoundManager.Stop` em `0x1d6e4f4` **antes** do primeiro yield; `WaitForSeconds` #1 criado (literal de duração em `0xb30110`, valor não medido), `Current = wait`, `state = 1`, `return true`.

   - Estado 1 (`0x1d6e544`): `state=-1`; `isCoinCountAnimated = false` (`strb wzr`, `0x1d6e558`); `targetWorldPosition` = `currencyViewerText.rectTransform.position` (`0x1d6e564`/`0x1d6e570`); `count = spawnedCoins.Count`, `i = 0`; sem yield neste caminho (lista vazia termina com `false` direto).

   - Corpo do loop por moeda (`0x1d6e5ac`): `<>c__DisplayClass9_1` novo por moeda, `animatedCoin = coin[i]` (helper `0x2cf044c`, não certificado); moeda nula (`op_Equality`, `0x1d6e634`) → pula para o incremento sem tween e sem yield; senão `LeanTween.cancel`, `LeanTween.move(coin, target, 1.0f).setEase(26)`, `Action` (alvo = display class, método via GOT `0x41b6000+0x198`) → `LTDescr.setOnComplete`, `LeanTween.scale(coin, 0.5*Vector3-estático, 1.0f).setEase(3)`, `WaitForSeconds` #2 (literal em `0xb30084`, valor não medido), `Current = wait`, `state = 2`, `return true`.

   - Estado 2 (`0x1d6e538`): `state=-1`, `i++`, `i<count` → próxima moeda; `i>=count` → `return false` (término). O `onComplete` (+0x38) **nunca** é invocado dentro do MoveNext.

   - Sumidouro de nulo: 14 `cbz` convergem para `BL 0x1b88980` em `0x1d6e7ac` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 111–125; getters com hint `//Length: 8` nas linhas 101/107 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (7046 bytes, SHA `f3b60ce1fee4762d06f911a857e03cea777e4cdd40e5c76838113fc25c226614`, re-verificado): classe `d__9` nas linhas 84–127 (11 campos), `<>c__DisplayClass9_0` nas linhas 56–69 (6 campos, inclui `isCoinCountAnimated` +0x10 e `<>9__1` +0x38), `<>c__DisplayClass9_1` nas linhas 72–80 (2 campos), factory `MoveAllCoinsToEnd` nas linhas 193–194 com `[IteratorStateMachine]` e default `onComplete = null`.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 262 instr., 1048 B, arestas, 45 calls | `census.json` + `census.bin` | `cd298d7e…` / `c2588a89…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ed66fca9…` (capstone 5.0.7) |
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

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null display class, null spawnedCoins, null currencyViewerText, null rectTransform, null LTDescr results, null setOnComplete target).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the null check and before LeanTween.cancel (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the two WaitForSeconds yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback targets, side effects, exceptions and thread behavior for onComplete and for the per-coin Action (probable b__0/b__1 targets, NOT certified); LeanTween onComplete dispatch and reentrancy unobserved; whether onComplete is invoked at all, and when, is outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the two unidentified helpers 0x2cf20e8 (return unused) and 0x2cf044c (returns the value stored as animatedCoin).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The two WaitForSeconds durations (float32 at 0xb30110 and 0xb30084) and the identity/value of the static Vector3 halved for LeanTween.scale.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.