# Notas — T026/STATE_MACHINE/0200116d (sub-lote 11 do lote 2, T026)

Máquina: `<Start>d__16`, typedef 4459, token `0x0200116d`,
dono `PWC.Inventory.InventoryManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (164 bytes, SHA `e211a66c…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **41/41 endereços alcançáveis, 6/6 calls, 6/6 taken edges idênticos** ao `census.json` (SHA `9a2db354…`). Janela `0x213c1c0..0x213c264`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x213c1ec`, `cmp #2` → `b.hs 0x213c234` (qualquer estado ≥ 2 sem sinal, incluindo −1 → `false`); estados 0 e 1 compartilham o mesmo corpo.

   - Estados 0/1 (`0x213c1f8`): `state=-1` em `0x213c1fc` **antes** de qualquer chamada; guarda de tipo via GOT `0x41ae000+0x550` (flag em `[type,#0xe0]`, helper `0x1b8885c` em `0x213c218` quando limpa); `KeychainManager.IsReady` em `0x213c220`.

   - IsReady falso (`tbz w0,#0`, `0x213c224` → `0x213c23c`): `Current = null`, write barrier, `state = 1`, `return true` — um frame de espera por retomada, sem `WaitForSeconds`.

   - IsReady verdadeiro: `<>4__this` nulo → sumidouro `0x213c260`; senão `InventoryManager.LoadData` em `0x213c230` e `return false` (término, sem yield).

   - Sumidouro de nulo: 1 `cbz` converge para `BL 0x1b88980` em `0x213c260` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3940 bytes, SHA `b617a776…`, re-verificado): classe `d__16` nas linhas 6–41 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20), factory `Start` nas linhas 147–148 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 41 instr., 164 B, arestas, 6 calls | `census.json` + `census.bin` | `9a2db354` / `e211a66c` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f011ab60` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `b617a776` |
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

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this on the IsReady-true path).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the two null yields (one per poll) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — LoadData target, side effects and exceptions — LoadData is a method of the owner type whose body was NOT measured; whether it can throw, and what it loads, is outside this recut.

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
