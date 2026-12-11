# Notas — T026/STATE_MACHINE/0200127c (sub-lote 11 do lote 2, T026)

Máquina: `<Start>d__39`, typedef 4730, token `0x0200127c`,
dono `PWC.AvatarMaker.AvatarMakerManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (312 bytes, SHA `38cc317af2f8169e2b50afcdb377dee41a08d81688c70ae4eba52fa48f812c28`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **78/78 endereços alcançáveis, 12/12 calls (contando `bl` e `blr`, como o censo faz — o `blr x9` em `0x21a9f60` é a 12ª call), 9/9 taken edges idênticos** ao `census.json` (SHA `59eeab5f59bf9decce5569e21ed9a84923b8b9afc890e34ba448643eaf4117b9`). Janela `0x21a9e44..0x21a9f7c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x21a9e94`, `ldr <>4__this` em `0x21a9e98`, `cmp #1` → estado 1 (`0x21a9f48`), `cbnz -> 0x21a9f64` (qualquer outro estado → `false`).

   - Estado 0 (`0x21a9ea8`): `state=-1` em `0x21a9eb0` **antes** de qualquer chamada; `get_IsEditor` em `0x21a9eb4` (falso → bloco compartilhado); `op_Equality` em `0x21a9ef4` (objeto nulo → bloco compartilhado); `SceneManager.LoadScene(1, Single)` em `0x21a9f2c`; `Current = null` (`0x21a9f30`), `state = 1`, `return true` (yield de um frame).

   - Estado 1 (`0x21a9f48`): `state=-1`, entra no bloco compartilhado (T3).

   - Bloco compartilhado (`0x21a9f50`): `cbz <>4__this` → sumidouro; senão chamada virtual via slot de vtable `[x8,#0x1a8]` (`blr x9`, `0x21a9f60`, alvo desconhecido — U4); `return false`.

   - Sumidouro de nulo: 1 `cbz` (`0x21a9f50`) → `BL 0x1b88980` em `0x21a9f78` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (7086 bytes, SHA `5a0136c71e27b6abbb5484680f6177bce72b46434c1e27310c4334a069bfb633`, re-verificado): classe `d__39` nas linhas 6–41 (3 campos), factory `Start` nas linhas 239–240 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 78 instr., 312 B, arestas, 12 calls | `census.json` + `census.bin` | `59eeab5f…` / `38cc317a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `032a6906…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `5a0136c7…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null path in this machine (null <>4__this in the shared continuation block).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the null check and before SceneManager.LoadScene (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the single null yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Virtual-call target, side effects, exceptions and thread behavior for the BLR x9 call on <>4__this (vtable slot 0x1a8/8 = 53). Which AvatarMakerManager virtual method occupies that slot, and what it does, is outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier/guard internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard, 0x1b88980 sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Identity of scene build index 1 passed to SceneManager.LoadScene — which scene is loaded is not measured in this window.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
