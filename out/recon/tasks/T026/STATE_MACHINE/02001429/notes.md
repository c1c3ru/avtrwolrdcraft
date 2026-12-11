# Notas — T026/STATE_MACHINE/02001429 (sub-lote 11 do lote 2, T026)

Máquina: `<ParticlesCoroutine>d__9`, typedef 5159, token `0x02001429`,
dono `PWC.Game.LevelConfettiMachineItemHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (412 bytes, SHA `03f1dce5a6916af856787c748299a32e7e315e895fadd5b18ca5a6d4e1502767`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **103/103 endereços alcançáveis, 13/13 calls, 9/9 taken edges idênticos** ao `census.json` (SHA `d42f74f08770beb35be6c209b20a162db5e3a787220bd8a7ab544824b5bc0854`). Janela `0x2238d28..0x2238ec4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2238d64`, `cmp #1` → estado 1 (`0x2238e3c`), `cbnz -> 0x2238eac` (qualquer outro estado → `false`).

   - Estado 0 (`0x2238d78`): `state=-1`; `_isOn` (`+0x58`) = `true`; `set_sprite(_onSprite)` (`0x2238d9c`); se `!IsNullOrEmpty(_onSoundName)` → `SoundManager.Play` (`0x2238de8`, `1.0`/`1.0`); `ParticleSystem.Play` (`0x2238df8`); `WaitForSeconds(_waitTime)` (`0x2238e0c`/`0x2238e1c`, duração = campo `+0x38`, valor não medido — U10) → `Current`, `state = 1`, `return true`. **Único store de `Current` na janela.**

   - Estado 1 (`0x2238e3c`): `state=-1`; `_isOn` = `false`; `set_sprite(_offSprite)` (`0x2238e5c`); se `!IsNullOrEmpty(_offSoundName)` → `SoundManager.Play` (`0x2238ea8`, `1.0`/`1.0`); `return false`.

   - Sumidouro de nulo: 7 `cbz` (`0x2238d80`, `0x2238d90`, `0x2238dc4`, `0x2238df0`, `0x2238e44`, `0x2238e50`, `0x2238e84`) → `BL 0x1b88980` em `0x2238ec0` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2042 bytes, SHA `93e90e06b95f0b097e9797936e19edc5d65011a6b166be4cb38ecc157a569f87`, re-verificado): classe `d__9` nas linhas 6–41 (3 campos), `_waitTime` em `+0x38` (linha 50), factory `ParticlesCoroutine` nas linhas 65–66 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 103 instr., 412 B, arestas, 13 calls | `census.json` + `census.bin` | `d42f74f0…` / `03f1dce5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `e9151ea3…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `93e90e06…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null paths in this machine (null <>4__this, _spriteRenderer, SoundManager singleton, _particleSystem).

- **U2** — NOT APPLICABLE in this window: no 0x1b8885c guard call is present here.

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Side effects and exceptions of SoundManager.Play (both call sites) and ParticleSystem.Play beyond their measured arguments.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier/sink internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation, 0x1b88980 sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The VALUE of _waitTime (+0x38) used as the WaitForSeconds duration.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
