# Notas — T026/STATE_MACHINE/02000690 (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__14`, typedef 1678, token `0x02000690`,
dono `Game.World.HolidayGameModeButton`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (656 bytes, SHA `fb059ab0a45f029a0a08779a52da68075954f13836b99beb8dc637a657fc7869`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **164/164 endereços alcançáveis, 24/24 calls, arestas taken idênticas** ao `census.json` (SHA `f3b9b35668b6b89164adaa6fc692b70ca651eb59eec7addd91339c7581628ceb`). Janela `0x1db3428..0x1db36b8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1db3460`, `cmp #1` → estado 1 (`0x1db34ec`), `cbnz -> 0x1db36a4` (qualquer outro estado → `false`).

   - Estado 0 (`0x1db3474`): `state=-1`, `get_IsEditor()` em `0x1db3480`; se não-editor → finish; se editor → check do objeto estático (`op_Equality` em `0x1db34e0`): nulo → check compartilhado, presente → finish.

   - Estado 1 (`0x1db34ec`): `state=-1`; entra no check compartilhado.

   - Check + yield (`0x1db34f4`): mesmo objeto estático re-carregado; `op_Equality` em `0x1db354c`; se nulo → `Current = null`, `state = 1`, `return true` (um frame por chamada); se presente → finish.

   - Finish (`0x1db3570`): null-checks de `_backgroundImage` (+0x20) e `_buttonImage` (+0x38); `GetExcludeHolidaysValue()` em `0x1db35e8`; `PlayBackgroundMusic(value==0)` em `0x1db35fc`; sprites trocados (ativo vs desabilitado conforme o valor) em `0x1db3614`/`0x1db3634`/`0x1db364c`; se o byte estático estiver setado, `gameObject.SetActive(false)` em `0x1db36a0`; `return false` (término).

   - Sumidouro de nulo: 6 `cbz` convergem para `BL 0x1b88980` em `0x1db36b4` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 39–63; getters com hint `//Length: 8` nas linhas 39/45 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__14` nas linhas 30–65 (3 campos), factory `Start` nas linhas 111–112 com `[IteratorStateMachine]`; a classe dona tem `_holidayWeatherWorlds` (estático, linha 67), `_backgroundImage` (+0x20), `_activeBackgroundHoliday` (+0x28), `_disableBackgroundHoliday` (+0x30), `_buttonImage` (+0x38), `_activeButtonHoliday` (+0x40), `_disabledButtonHoliday` (+0x48), `_eventHunts` (+0x50) e os métodos `PlayBackgroundMusic` (linha 107) e `SetHolidayWeatherOnWorlds` (linha 109, só stubs).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/tasks_main.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 164 instr. (censo), 656 B, arestas, 24 calls (censo) | `census.json` + `census.bin` | `f3b9b356…` / `fb059ab0…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `46c21a33…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `5873b847…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/tasks_main.json` (rev 2087, baixado da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null _backgroundImage, null _buttonImage, null gameObject).

- **U2** — Guard helper 0x1b8885c — exact semantics of the pre-call guard (runs when the flag at [x0,#0xe0] is 0) — and the identities of the five classes initialized in this window.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees get_IsEditor, op_Equality, GetExcludeHolidaysValue and PlayBackgroundMusic; what PlayBackgroundMusic does (track selection, volume, timing) and whether any of them can throw or re-enter this machine.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Identity of the awaited static object (class at 0x41af000+0x3c8, object at [x8,#0x18]) — which singleton or manager is awaited is UNKNOWN — and identity/meaning of the static byte that gates gameObject.SetActive(false).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2087 (`batch-02/tasks_main.json`, SHA `dd1564be…`, baixado da main HEAD `08a0ac61` nesta rodada).