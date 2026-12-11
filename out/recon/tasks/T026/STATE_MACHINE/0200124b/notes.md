# Notas — T026/STATE_MACHINE/0200124b (sub-lote 11 do lote 2, T026)

Máquina: `<Start>d__4`, typedef 4681, token `0x0200124b`,
dono `PWC.AvatarPassChange.AvatarPassChangeWidget`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (384 bytes, SHA `eedb131e…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **96/96 endereços alcançáveis, 10/10 calls, 18/18 taken edges idênticos** ao `census.json` (SHA `413bc68f…`). Janela `0x2196880..0x21969fc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `<>4__this` carregado antes da comparação (`0x21968bc`); `cmp #2` → estado 2 (`0x21968ec`), `cmp #1` → estado 1 (`0x21968f8`), `cbnz -> 0x21969cc` (qualquer outro estado → `false`).

   - Estado 0 (`0x21968d4`): `state=-1`; `PazuCore.Utils.get_IsEditor` em `0x21968e0`: editor → bloco de checagem (`0x2196900`); não editor → bloco SetActive (`0x219695c`) direto.

   - Bloco de checagem (`0x2196900`): objeto estático via cadeia GOT `0x41ac000+0xb88` (identidade não resolvida, U4); `Object.op_Equality(obj, null)` em `0x2196938`: nulo → yield nulo, `state = 1`; não nulo → bloco SetActive.

   - Bloco SetActive (`0x219695c`): segunda guarda de lazy-init (`[0x44fc000,#0x665]`, GOT `0x41c7000+0xa18`); flag byte em `[[static+0x20]+0x50]`: 0 → yield nulo, `state = 2`; diferente de 0 → `GameObject.SetActive(_view, byte!=0)` em `0x21969c8` (`_view` = [+0x20] de `<>4__this`, linha 44 do .cs) e `return false` (término).

   - Sumidouro de nulo: 5 `cbz` convergem para `BL 0x1b88980` em `0x21969fc` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1435 bytes, SHA `4c1dcfe1…`, re-verificado): classe `d__4` nas linhas 6–41 (3 campos), factory `Start` nas linhas 56–57 com `[IteratorStateMachine]`; `_view` (GameObject) em +0x20 do dono, linha 44.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 96 instr., 384 B, arestas, 10 calls | `census.json` + `census.bin` | `413bc68f` / `eedb131e` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `4c404e64` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `4c1dcfe1` |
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

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null static object, null [static+0x20], null <>4__this, null _view).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null yields (one frame each) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Identities of the two GOT-loaded static objects and the meaning of the flag bytes they carry; GameObject.SetActive's body is outside this window.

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
