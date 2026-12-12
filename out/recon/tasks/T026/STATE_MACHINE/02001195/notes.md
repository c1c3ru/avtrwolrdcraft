# Notas — T026/STATE_MACHINE/02001195 (sub-lote 11 do lote 2, T026)

Máquina: `<TimeCheckCoroutine>d__17`, typedef 4499, token `0x02001195`,
dono `PWC.FTUE.FTUEUIButton`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (196 bytes, SHA `f3057924…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **49/49 endereços alcançáveis, 5/5 calls, 9/9 taken edges idênticos** ao `census.json` (SHA `27913cef…`), incluindo o `blr x9` em `0x2146ec4` (chamada indireta, alvo nulo no censo). Janela `0x2146e60..0x2146f24`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2146e6c`, `cmp #1` → estado 1 (`0x2146e8c`), `cbnz -> 0x2146ef8` (qualquer outro estado → `false`). **Sem guarda de lazy class-init na entrada** (diferente dos demais filhos deste sub-lote).

   - Estado 0 (`0x2146e80`): `state=-1` e yield nulo imediato, `state = 1` — nenhum trabalho de timer no primeiro passo.

   - Estado 1 (`0x2146e8c`): `state=-1`; `_timer` (+0x2c, linha 55 do .cs) += `Time.deltaTime` (`0x2146ea4`/`0x2146eb0`); `TrySpecificTimerConditionAction` (+0x50, `Func<Boolean>`, linha 61) invocado via `blr` quando não nulo — retorno falso desvia direto para o yield **sem comparar o timer**; nulo ou verdadeiro compara `_timer` com `_ftueTime` (+0x20, linha 47): abaixo → yield nulo, `state = 1`; maior ou igual → `OnTimeReached` (`0x2146f04`), `_isTimerRunning = false` (`strb wzr`, `0x2146f0c`), `return false` (término).

   - Sumidouro de nulo: 1 `cbz` converge para `BL 0x1b88980` em `0x2146f20` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 26–40; getters com hint `//Length: 8` nas linhas 16/22 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2999 bytes, SHA `d3f62659…`, re-verificado): classe `d__17` nas linhas 7–42 (3 campos), factory `TimeCheckCoroutine` nas linhas 109–110 com `[IteratorStateMachine]`; campos do dono usados no MoveNext confirmados: `_ftueTime` +0x20 (linha 47), `_timer` +0x2C (linha 55), `_isTimerRunning` +0x34 (linha 56), `TrySpecificTimerConditionAction` +0x50 (linha 61).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 49 instr., 196 B, arestas, 5 calls | `census.json` + `census.bin` | `27913cef` / `f3057924` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `5e3d89ee` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d3f62659` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 2087, cópia em batch-02/inputs/tasks_rev2087.json, baixada da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this on the state-1 path).

- **U3** — Unity scheduler semantics of the null yields (one frame each) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — TrySpecificTimerConditionAction target, side effects and exceptions; whether it is ever non-null, and when, is outside this window. OnTimeReached's body is also outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
