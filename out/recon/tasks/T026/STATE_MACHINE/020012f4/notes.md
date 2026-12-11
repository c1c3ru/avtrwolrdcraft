# Notas — T026/STATE_MACHINE/020012f4 (sub-lote 11 do lote 2, T026)

Máquina: `<AfterThumbsScaleDownAnimation>d__40`, typedef 4850, token `0x020012f4`,
dono `PWC.AvatarMaker.AvatarMakerThumbsManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (7788 bytes, SHA `890dfd747772db88e1499175da12a9521c6bdcb36e06b9b56b48b5304b491874`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`.

2. **DIVERGÊNCIA D1 — censo incompleto (reescrito a partir do desassembly)**: censo `1817` instruções alcançáveis / `316` calls / `212` taken edges vs desassembly linear `1947` palavras decodificadas / `322` BL + `2` BLR / `305` taken edges. As `130` palavras extras são 3 tabelas de branch (`0x21d01c0–0x21d024c`, `0x21d055c–0x21d06cc`, `0x21d0710`): `87` entradas cujas palavras brutas decrescem de 1 em 1 (ex.: `0x14000018`, `0x14000017`…) e decodificam como `b` para um alvo comum (`0x21d0220`, `0x21d05bc`, `0x21d06c8`), mais `43` instruções reais nos blocos-alvo das tabelas, com `8` BLs extras (`0x21d0234→0x3f939e0`, `0x21d023c→0x3f939f0`, `0x21d05cc→0x3f939e0`, `0x21d05d4→0x3f939f0`, `0x21d05e8→0x29bb668`, `0x21d05fc→0x1b88978`, `0x21d061c→0x29bb668`, `0x21d0628→0x1b88978`). Não há `br` nem `adr` para as tabelas em nenhuma parte da janela; nenhuma aresta do censo entra nessas regiões; os blocos-alvo voltam para código alcançável pelo censo (`0x21d0084`, `0x21cfa0c`, `0x21d0264`). As 2 calls do censo que o scan linear de BL não contou (`0x21d00c8`, `0x21d037c`) são `blr x9` — presentes no desassembly, alvos desconhecidos (U4). **Contrato: `calls[]` = 324** (316 do censo + 8 do desassembly); crosscheck reescrito a partir do desassembly. Janela `0x21ce8d4..0x21d0740`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

3. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x21cec8c`, `cmp #1` → estado 1 (`0x21ced40`), `cbnz -> 0x21d047c` (qualquer outro estado → epílogo com `w8=0` → `false`).

   - Estado 0 (`0x21ceca0`): `state=-1`; alloc + `Object..ctor` de `<>c__DisplayClass40_0` (`0x21cecb8`/`0x21cecc4`), guardado em `<>8__1` (`+0x30`); `<>4__this` ligado em `+0x10` e `currentCategoryType` (`+0x28`) copiado em `+0x18` da display class; `WaitForSeconds(animationTime)` (`0x21ced10`/`0x21ced20`, duração = campo `+0x2c`, valor não medido — U10) → `Current`, `state = 1`, `return true`. **Único store de `Current` na janela.**

   - Estado 1 (`0x21ced40`, nível de bloco): `state=-1`; `BeginThumbsRefresh` (`0x21cef08`), `GetPooledSection`, `Init` de seções, `DeactivateSectionsFrom`, `set_verticalNormalizedPosition`, `g__InitThumbs|0` (×3), loops de `Init`/`AddProperty`, utils de categoria, ops de `SpriteAtlas`, `FillSections` (`0x21d0360`), `EndThumbsRefresh` (`0x21d0388`), `ScaleThumbs` (`0x21d0394`), `LeanTween.delayedCall` (`0x21d0408`, `s0=0.25` medido), `GetMarkedThumbCategoryType` (`0x21d0464`), `AnimateColorsInIfNeeded` (`0x21d0474`); sai com `w8=0` → `false`, sem yield.

   - Tabelas + blocos pós-epílogo (T3): regiões de tabela e blocos em `0x21d04a4..0x21d0740`, incluindo os sumidouros compartilhados (`0x21d04bc` e as séries `0x21d04e0..0x21d054c`) e o bloco de 1 instrução em `0x21d0710` (`mov x26,x0`), pulado por `b #0x21d0714` em `0x21d070c`.

   - Sumidouros: `31` sites `cbz` → `0x1b88980`; `6` sites → `0x1b88988` (bounds); `6` sites → `0x1b88978` (2 deles nos blocos-alvo das tabelas); efeito desconhecido (U1).

   - CUIDADO: stores de int em `+0x10` de objetos recém-alocados (`0x21cf1dc`, `0x21cf768`, `0x21cf7b4`) são campos de estado de iteradores aninhados, **não** o estado desta máquina.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 147–171; getters com hint `//Length: 8` nas linhas 147/153 — hint, não corpo medido).

4. **Cpp2IL** — `owner.cs` (11220 bytes, SHA `c354fe5ab4eddaa73d0ae2681550e6f993ecc2b03bc053c082ed1176144f4bc5`, re-verificado): classe `d__40` nas linhas 137–173 (6 campos), factory `AfterThumbsScaleDownAnimation` nas linhas 235–236 com `[IteratorStateMachine]`.

5. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 1817 instr., 7788 B, arestas, 316 calls | `census.json` + `census.bin` | `dc17e8e9…` / `890dfd74…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c08777f3…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c354fe5a…` |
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

- {'census_calls': 316, 'census_instructions': 1817, 'census_taken_edges': 212, 'common_targets': ['0x21d0220', '0x21d05bc', '0x21d06c8'], 'description': "The census is INCOMPLETE for this child (D1): the linear capstone disassembly of the same 7788-byte window decodes 1947 words (130 more than the census's 1817 reachable instructions), 322 BL calls plus 2 BLR calls (the census lists 316 calls: 314 BL + 2 BLR), and 305 taken edges (93 more than the census's 212). The 130 extra decoded words are 3 branch-table regions whose raw words decrease by 1 per entry (e.g. 0x14000018, 0x14000017, ...) so each decodes as an unconditional branch to a common target, plus 43 real instructions in the table-target blocks. No 'br' and no 'adr' to the tables exists anywhere in the window; no census edge enters these regions; the table-target blocks branch back into census-reachable code (0x21d0084, 0x21cfa0c, 0x21d0264), so they are treated as part of the MoveNext flow with the dispatch itself recorded as unknown (U4/U5). The contract's calls[] (324) and crosscheck are rewritten from the disassembly, not inherited from the census.", 'disassembly_calls_bl': 322, 'disassembly_instructions': 1947, 'disassembly_taken_edges': 305, 'extra_bl_calls': 8, 'extra_taken_edges': 93, 'extra_words': 130, 'id': 'D1', 'table_entries': 87, 'table_ranges': ['0x21d01c0..0x21d024c (36 words: 24 entries + 12 target-block instructions)', '0x21d055c..0x21d06cc (93 words: 24 entries + 28 target-block instructions + 39 entries + 2 target-block instructions)', "0x21d0710 (1 word: single-instruction block, branched over by 'b #0x21d0714' at 0x21d070c)"], 'table_target_block_instructions': 43, 'total_calls_in_contract': 324}

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 / 0x1b88988 / 0x1b88978 — exact semantics on the null/bounds paths in this machine.

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls in the state-1 body (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Indirect-call targets and side effects (2 BLR calls), the LeanTween.delayedCall callback identity, the branch-table dispatch mechanism, and the 8 table-target-block BL callees (0x3f939e0, 0x3f939f0, 0x29bb668, 0x1b88978).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window; the census gaps in D1 show the window itself contains unmodeled control flow).

- **U6** — Helper initialization/allocation/write-barrier/guard/sink internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard, 0x1b88970 allocation, 0x1b88978/0x1b88980/0x1b88988 sinks).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0 and stores currentCategoryType/animationTime, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The VALUE of animationTime (+0x2c) used as the WaitForSeconds duration; the class const SCALE_ANIMATION_TIME=0,25 (if present in owner.cs) is a hint only, not a measured value.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
