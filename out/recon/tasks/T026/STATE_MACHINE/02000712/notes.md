# Notas — T026/STATE_MACHINE/02000712 (sub-lote 1 do lote 1, T026)

Máquina: `<CountdownRoutine>d__40`, typedef 1808, token `0x02000712`,
dono `Game.Level.LevelCheckObjectPositionForDuration`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (220 bytes, SHA `7d932578afbab1fe8ab466b7c2aee86ee7fa61c2069a4aba5769d7fa76285134`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `29fef7e197702dd96abc3191750390afcea605d1ca5aea6d4e04ae5e5b0b62d0`). Cruzamento com o censo: **55/55 endereços alcançáveis, 8/8 calls, 7/7 taken edges idênticos** ao `census.json` (SHA `cea0862c3b68aa63dac1be99b12d3f73b79e382126b30c83dbd86190e4d2cd9c`; o censo usa kind `taken` para todas as taken edges, mais uma RET de alvo nulo — contagens reconciliadas por pares (site,target), ignorando os rótulos de kind). Janela `0x1dd6578..0x1dd6654`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dd65a8`, `cmp #1` → estado 1 (`0x1dd65bc`), `cbnz -> 0x1dd663c` (qualquer outro estado → `false`). Estados 0 e 1 rodam o MESMO corpo (o despacho do estado 1 salta para `0x1dd65bc`, o mesmo endereço do estado 0).

   - Corpo compartilhado: `state=-1`; `remaining = _countdownEndTime - Time.time` (`fsub` em `0x1dd65d4`, `fcmp #0.0` em `0x1dd65d8`); `remaining > 0` → `WaitForSeconds(remaining)` (a duração do wait é o próprio tempo restante), `Current = wait`, `state = 1`, `true`; `remaining <= 0` → `_countdownRoutine = null` (store pré-indexado em `0x1dd661c`), `UnityEvent.Invoke(_onInRangeForDurationEvent)` se não nulo, `false`.

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo em `0x1dd65c4`) → `BL 0x1b88980` em `0x1dd6650` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` NÃO aparece nesta máquina; init `0x1b886e8` ×1.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (5214 bytes, SHA `591c9702b653be184314c493abf693d2e69951bcc771e83c1336952e36a3dd3a`, re-verificado): classe `d__40` nas linhas 6–41 (3 campos: `<>4__this` +0x20), factory `CountdownRoutine()` (sem argumentos) na linha 119. Campos do dono medidos nas linhas 44–92: `_target` +0x20, `_duration` +0x40, `_onInRangeForDurationEvent` +0x58, `_onExitRangeEvent` +0x60, `_gameCamera` +0x68, `_countdownRoutine` +0x70, `_countdownEndTime` +0x78, `_isInRange` +0x7C. A checagem de posição (dentro do range X/Y, câmera parada, pré-requisito) NÃO está neste MoveNext — ela vive no dono (CheckNow e outros métodos) e só define `_countdownEndTime`; este MoveNext só mede o tempo restante.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 55 instr., 220 B, arestas, 8 calls | `census.json` + `census.bin` | `cea0862c…` / `7d932578…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `29fef7e1…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `591c9702…` |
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

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). It is not called by this machine, so this unknown is recorded only for consistency with the batch's helper inventory; no branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the body/effects of UnityEvent.Invoke beyond the measured call (the listeners' effects are not measured here); how _countdownEndTime is set and reset by the owner's CheckNow/other methods; the numeric _duration and _countdownEndTime values.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior, who stores the Coroutine handle into _countdownRoutine).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.