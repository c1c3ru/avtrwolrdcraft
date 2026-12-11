# Notas — T026/STATE_MACHINE/02001431 (sub-lote 11 do lote 2, T026)

Máquina: `<SolvedPlay>d__16`, typedef 5167, token `0x02001431`,
dono `PWC.Game.LevelCheckPianoSequence`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (304 bytes, SHA `8b15e0aeacfcbb755a6f52a03297ae1a83e9e748462f0d4f27b7e618b21c8092`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **76/76 endereços alcançáveis, 6/6 calls, 10/10 taken edges idênticos** ao `census.json` (SHA `3bb87e0182e939834228177fea430c978fb57f92a955c0b68f3dcc3cc4bf64a4`). Janela `0x223b964..0x223ba94`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Sem guard de init de classe** — a janela começa direto no despacho.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x223b96c`, `cmp #2` → estado 2 (`0x223ba2c`), `cmp #1` → estado 1 (`0x223b9b8`), `cbnz -> 0x223ba60` (qualquer outro estado → `false`).

   - Estado 0 (`0x223b98c`): `state=-1`; `_isSolved` (`+0x48`) = `true`; `TurnOffAllKeys` (`0x223b9a8`); `i` (`+0x28`) = `0`; entra no bloco de yield do loop (T3).

   - Estado 1 (`0x223b9b8`): `state=-1`; bounds check `i` vs tamanho de `_secretCode` (`0x223b9d8`, `b.hs` → sumidouro de bounds); `PlayNote(_secretCode[i])` (`0x223b9ec`); `i++`; entra no bloco de yield do loop (T3).

   - Yield do loop (`0x223b9fc`): `Current = _waitBetweenNotes` (`+0x50`, WaitForSeconds readonly do owner — reutilizado, não criado aqui); se `i < size` → `state = 1`, senão `state = 2`; `return true` nos dois casos. O estado 0 dá yield mesmo com `_secretCode` vazio (`i=0 >= size=0` → estado 2, mas ainda retorna `true` uma vez).

   - Estado 2 (`0x223ba2c`): `state=-1`; `_isSolved = !_isSolveableMultipleTimes` (`+0x20`); se `_solvedEvents` (`+0x40`) não nulo → `UnityEvent.Invoke` (`0x223ba50`); se `_isSolved == 0` → `_currentIndex` (`+0x4c`) = `0`; `return false`.

   - Sumidouros: 7 `cbz` → `0x1b88980` (`0x223ba8c`); 1 bounds → `0x1b88988` (`0x223ba90`); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 16–40; getters com hint `//Length: 8` nas linhas 16/22 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2425 bytes, SHA `cfe1aaa9c98cf36db0cdb9855c0b0b32ede078908dd1ff392fb4609af677286c`, re-verificado): classe `d__16` nas linhas 6–42 (3 campos), `TIME_BETWEEN_NOTES = 0,2` (linha 44, const — hint, não valor medido), `_isSolved` em `+0x48` (linha 56), `_currentIndex` em `+0x4c` (linha 57), `_waitBetweenNotes` em `+0x50` (linha 58, readonly), factory `SolvedPlay` nas linhas 76–77 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 76 instr., 304 B, arestas, 6 calls | `census.json` + `census.bin` | `3bb87e01…` / `8b15e0ae…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `459a4c35…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `cfe1aaa9…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` (rev 2087, baixado da main) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas (contando `blr` como call, como o censo faz).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 / 0x1b88988 — exact semantics on the null/bounds paths in this machine.

- **U2** — NOT APPLICABLE in this window: no 0x1b8885c guard call and no lazy class-init guard are present here.

- **U3** — Unity scheduler semantics of the _waitBetweenNotes yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Side effects and exceptions of LevelPiano.TurnOffAllKeys, LevelPiano.PlayNote and UnityEvent.Invoke beyond their measured arguments.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper write-barrier/sink internals (0x1b88694 write barrier, 0x1b88980 null sink, 0x1b88988 bounds sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The DURATION of the _waitBetweenNotes WaitForSeconds reused by every yield; TIME_BETWEEN_NOTES=0,2 (owner.cs:44) is a hint only, not a measured value.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
