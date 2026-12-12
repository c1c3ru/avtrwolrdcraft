# Notas — T026/STATE_MACHINE/020006f6 (sub-lote 1 do lote 1, T026)

Máquina: `<DestroyParticles>d__20`, typedef 1780, token `0x020006f6`,
dono `Game.Level.LevelParticleSpawnInArea`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (240 bytes, SHA `b64d44772f2cc838fe6eec90f9587dfbbadb9aed802e02c1c38cdde44d358ad6`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `40a26f95170eaad81455f817cd06fccd04abb6c9bf673c9a2ffc075479b661cb`). Cruzamento com o censo: **60/60 endereços alcançáveis, 9/9 calls, 6/6 taken edges idênticos** ao `census.json` (SHA `3f7eccf6bb0b2520995d3fc7779a89ab214ec07636a3b595bafa438307b1548e`; o censo usa kind `taken` para todas as taken edges, mais uma RET de alvo nulo — contagens reconciliadas por pares (site,target), ignorando os rótulos de kind). Janela `0x1dcdb58..0x1dcdc48`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dcdb94`, `cmp #1` → estado 1 (`0x1dcdbec`), `cbnz -> 0x1dcdc30` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1dcdba4`): `state=-1`; `WaitForSeconds(timeout)` criado com o float de `+0x20`; `Current = wait` (direto, sem campo `<wait>` hoisted — não há campo de wait nesta máquina), `state = 1`, `true`.

   - Estado 1 (`0x1dcdbec`): `state=-1`; `get_gameObject` no `<>4__this`; `Object.Destroy(gameObject)`; `false`. O GameObject do host é destruído exatamente uma vez, no primeiro resume do estado 1.

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo em `0x1dcdbf8`) → `BL 0x1b88980` em `0x1dcdc44` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 1 vez (`0x1dcdc20`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 26–40; getters com hint `//Length: 8` nas linhas 16/22 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3746 bytes, SHA `5ebe0c203fd4ebf623b48317f1e62c4a4f8c046f27615e0732649529c9d6ca50`, re-verificado — mesmo arquivo do filho 020006f7): classe `d__20` nas linhas 6–40 (4 campos: `timeout` +0x20, `<>4__this` +0x28), factory `DestroyParticles(float)` na linha 105.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 60 instr., 240 B, arestas, 9 calls | `census.json` + `census.bin` | `3f7eccf6…` / `b64d4477…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `40a26f95…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `5ebe0c20…` |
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

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the body/effects of UnityEngine.Object.Destroy beyond the measured call (the destruction itself is a Unity engine behavior, not measured here).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior); the numeric timeout value.

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.