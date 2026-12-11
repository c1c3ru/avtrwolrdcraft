# Notas — T026/STATE_MACHINE/02001435 (sub-lote 11 do lote 2, T026)

Máquina: `<OpenDoor>d__17`, typedef 5171, token `0x02001435`,
dono `PWC.Game.LevelTowerDoorPianoUnlocker`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (488 bytes, SHA `af198448eba8c03a49fa07e20d715ec44296dbcd3f3fa9fb2fd651ec96a140c9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **122/122 endereços alcançáveis, 15/15 calls, 14/14 taken edges idênticos** ao `census.json` (SHA `d5fe445c3457efe009d91567de2cee0606149dd0ac1cb8025db77c2f784bab33`). Janela `0x223cb70..0x223cd58`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x223cbc4`, `cmp #2` → estado 2 (`0x223cc80`), `cmp #1` → estado 1 (`0x223cc0c`), `cbnz -> 0x223cd2c` (qualquer outro estado → `false`).

   - Estado 0 (`0x223cbe0`): `state=-1`; `_isUnlocked` (`+0x60`) = `true`; `TurnOffAllKeys` (`0x223cbfc`); `i` (`+0x28`) = `0`; entra no bloco de yield do loop (T3). Espelha `02001431`, com `_isUnlocked` a mais.

   - Estado 1 (`0x223cc0c`): `state=-1`; bounds check `i` vs tamanho de `_secretCode` (`0x223cc2c`, `b.hs` → sumidouro de bounds); `PlayNote(_secretCode[i])` (`0x223cc40`); `i++`; entra no bloco de yield do loop (T3).

   - Yield do loop (`0x223cc50`): `Current = _waitBetweenNotes` (`+0x68`, WaitForSeconds readonly do owner — reutilizado, não criado aqui); se `i < size` → `state = 1`, senão `state = 2`; `return true` nos dois casos. O estado 0 dá yield mesmo com `_secretCode` vazio (`i=0 >= size=0` → estado 2, mas ainda retorna `true` uma vez).

   - Estado 2 (`0x223cc80`): `state=-1`; `GameSoundPlayer.Play` (`0x223ccac`, `s0=1.0`); `LeanTween.moveLocalY(_door, _openHeight, 1.0)` (`0x223cce0`); Action criada com ponteiro de método da célula GOT `0x41d5000+0x658` (`0x223cd10`) — consistente com `<OpenDoor>b__17_0` (owner.cs:69), **não certificada** (U4) — registrada via `LTDescr.setOnComplete` (`0x223cd28`); `return false`.

   - Sumidouros: 9 `cbz` → `0x1b88980` (`0x223cd50`); 1 bounds → `0x1b88988` (`0x223cd54`); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 16–40; getters com hint `//Length: 8` nas linhas 16/22 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2711 bytes, SHA `e2f4acadc69a5485e9058064239226f77f78d02da141a0f8cd902c6936f88fd3`, re-verificado): classe `d__17` nas linhas 6–42 (3 campos), `TIME_BETWEEN_NOTES = 0,2` (linha 44, const — hint, não valor medido), `_isUnlocked` em `+0x60` (linha 62), `_currentIndex` em `+0x64` (linha 63, **nunca escrito** neste MoveNext), `_waitBetweenNotes` em `+0x68` (linha 64, readonly), `<OpenDoor>b__17_0` na linha 69, factory `OpenDoor` nas linhas 83–84 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 122 instr., 488 B, arestas, 15 calls | `census.json` + `census.bin` | `d5fe445c…` / `af198448…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `803662c4…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `e2f4acad…` |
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

- **U2** — Helper 0x1b8885c — exact semantics of the guard call before LeanTween.moveLocalY (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the _waitBetweenNotes yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Identity of the on-complete Action target (consistent with <OpenDoor>b__17_0, owner.cs:69, NOT certified) and the side effects/exceptions of GameSoundPlayer.Play, LeanTween.moveLocalY and LTDescr.setOnComplete beyond their measured arguments.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier/guard/sink internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard, 0x1b88970 allocation, 0x1b88980 null sink, 0x1b88988 bounds sink).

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
