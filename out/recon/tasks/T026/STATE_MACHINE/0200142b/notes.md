# Notas — T026/STATE_MACHINE/0200142b (sub-lote 11 do lote 2, T026)

Máquina: `<LookAtPiniata>d__4`, typedef 5161, token `0x0200142b`,
dono `PWC.Game.LevelDragActionPinataSwordItemHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (680 bytes, SHA `02777fb3396cb4887f98f2fedd7406228e73b68eb232d98ddf8da47f3b257450`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **170/170 endereços alcançáveis, 22/22 calls, 17/17 taken edges idênticos** ao `census.json` (SHA `e4da4cdd6423b78f52be597c00b2234f4095e91a011453ea905716b6811e137d`). Janela `0x2239388..0x2239630`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x22393d4`, `sub w9,w8,#1; cmp #2; b.hs -> 0x2239478` (estados 1/2 compartilham o corpo; estado 0 e >=3/-1 vão para `0x2239478`, onde `cbnz -> 0x2239608` retorna `false` para estado != 0).

   - Estados 1/2 — loop (`0x22393e8`): `state=-1`; se `!_isInAreaOfPinata` (`+0xb0`) → `return false` **direto, sem ResetSword** (`0x2239608`); se `!_currentPinata.isActiveAndEnabled` (`0x2239408`) → `ResetSword` (`0x2239604`) e `return false`; senão `get_transform` (×2), `get_position`, direção = `_piniataPos` (`+0xa8`) − posição (`z=0`), `Transform.set_up` (`0x2239454`); yield null, `state = 2`, `return true` — repete a cada frame enquanto as condições valerem.

   - Estado 0 (`0x2239478`): `state=-1`; guardas secundários `[0x44f9000,#0xad3]` e `[0x44f9000,#0xbbf]`; `get_transform`/`get_position`; direção; chamada sem nome `0x224a844` (`0x2239538`, forma consistente com `Quaternion.LookRotation`, **não certificada** — U4); `get_gameObject`; `LeanTween.rotate` (`0x22395c0`); `WaitForSeconds` com duração = float32 em `0xb30054` (valor não medido — U10) → `Current`, `state = 1`, `return true`.

   - Sumidouro de nulo: 6 `cbz` (`0x22393f0`, `0x2239400`, `0x2239430`, `0x223943c`, `0x22394a4`, `0x22394d0`) → `BL 0x1b88980` em `0x223962c` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1745 bytes, SHA `c1075eee471381bf4f95305221b40a78998c0c4e84a98174d2e1df42b92b66a8`, re-verificado): classe `d__4` nas linhas 6–41 (3 campos), `_currentPinata` em `+0xa0` (linha 43), `_piniataPos` em `+0xa8` (linha 44), `_isInAreaOfPinata` em `+0xb0` (linha 45), factory `LookAtPiniata` nas linhas 51–52 com `[IteratorStateMachine]`, `ResetSword` na linha 58.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 170 instr., 680 B, arestas, 22 calls | `census.json` + `census.bin` | `e4da4cdd…` / `02777fb3…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `712ef682…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c1075eee…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null paths in this machine (null <>4__this, _currentPinata, get_transform results).

- **U2** — Helper 0x1b8885c — exact semantics of the guard call before LeanTween.rotate (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null/WaitForSeconds yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Identity, side effects and exceptions of the unnamed call 0x224a844 (shape consistent with Quaternion.LookRotation, NOT certified) and of LeanTween.rotate / ResetSword beyond their measured arguments.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier/guard/sink internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard, 0x1b88970 allocation, 0x1b88980 sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The VALUE of the float32 at 0xb30054 used as the state-0 WaitForSeconds duration.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
