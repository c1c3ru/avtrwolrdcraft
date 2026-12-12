# Notas — T026/STATE_MACHINE/0200019d (sub-lote 14, grupo A, lote 4 do T026)

Máquina: `<Init>d__16`, typedef 411, token `0x0200019d`,
dono `PazuCore.MoreGamesButton`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (62.793 bytes, SHA
     `ea696e2e99e84dba70e2f811948beb211562418ee78138b309bfb794b2ed43ef`) —
     confere com a spec em `specs_sub-batch-14.json`.
   - `census.bin` (1.136 bytes, SHA
     `03aa47f7dd94bcfe9b1d9a3782b737fab9d71ddb5a06d6a3ca5b63cd12dc6e5b`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.135 bytes, SHA
     `7c15cabd66960d8813341de6e19e6f98ac5b3c0bdf8dfb496fe58531dfdc3d2b`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `594416f62d52624dc5ffb506976325d447d9eb0ffcb39d2c2f1236ad7c71e4b8`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `69c9facf28eac862aae4c8dda1f8b221c225ee81d71af8c88fbebdee0bccfc32`): **284/284 endereços alcançáveis, 47/47 calls,
   42/42 taken edges idênticos** — cobertura total, sem jump table, sem
   instruções fora do censo. Janela `0x23d3c38..0x23d40a8`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho linear por `cmp`: `cmp #2` → estado 2 (`0x23d3d54`), `cmp #1` → estado 1 (`0x23d3d7c`), `cbnz -> 0x23d3d74` (qualquer outro estado → `false`). Guarda lazy-init de 9 classes antes do despacho (`0x23d3c58-0x23d3cc0`).

   - Estado 0 (`0x23d3ce8`): `state=-1`; `get_transform` + `get_localPosition`; `localPosition` deslocada por `animateInOffset` (`+0x30`) e escrita com `set_localPosition`; `LoadIcon()` (`BL 0x23d35f4`, método do dono, token `0x06000daf`, mdi 3502 — a máquina `<LoadIcon>d__17`, filho 0200019e, próximo deste sub-lote); o enumerador retornado vai para `Current` e o estado vira 1 (`return true`).

   - Estado 1 (`0x23d3d7c`): `state=-1`; `get_gameObject`; array de 8 slots (iTween hash) preenchido com cast/length checks e write barriers; `iTween.Hash(array)` + `iTween.MoveTo(gameObject, hash, 0)`; `Current = null`, estado 2, `return true`.

   - Estado 2 (`0x23d3d54`): `state=-1`; `_canvasGroup.set_alpha(1.0)` (`BL 0x3f02bd4`, token `0x06000003`); cai em `0x23d3d74`: `return false` — conclusão.

   - Sumidouros: 7 `cbz` → `BL 0x1b88980` em `0x23d4098`; 7 `b.ls` + 1 `cbz` → `BL 0x1b88988` em `0x23d4094`; 8 `cbz` após `BL 0x1b88860` → `BL 0x1b889a4` em `0x23d409c`; stub final `0x23d40a0/0x23d40a4` (`BL 0x1b8884c`); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 43/49/53/58/61/64/67; getters com hint `//Length: 8` nas linhas 43/49 — hint, não corpo medido).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__16` nas linhas 34–68 (3 campos: `<>1__state` `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`), factory `Init()` com `[IteratorStateMachine]` nas linhas 147–148; máquina irmã `<LoadIcon>d__17` nas linhas 72–107; campos do dono acessados: `animateInOffset` `+0x30` (linha 117), `_canvasGroup` `+0x60` (linha 126).
5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, disposição `conditional_dependency_pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido. Verificado contra o arquivo local nesta rodada (tokens, vaddrs e literais conferem).
7. **Confirmação cruzada com o filho 02000199**: o censo deste filho prova, com `metadata_targets`, as identidades que no contrato parcial de 02000199 estavam apenas como cross-reference de irmãos: `0x3cc84a8` = `Component.get_transform`, `0x3cd3ba4` = `Transform.get_localPosition`, `0x3cd3c30` = `Transform.set_localPosition`, `0x3cc84e4` = `Component.get_gameObject`, `0x3f02bd4` = `CanvasGroup.set_alpha`, `0x1e8e244` = `iTween.Hash`, `0x1e91c38` = `iTween.MoveTo`. O `file_offset` de MoveNext (`0x23cfc38`) foi derivado como `vaddr − 0x4000`, delta provado pelos `metadata_targets` deste mesmo censo (LoadIcon `0x23d35f4 → 0x23cf5f4`); registrado com a ressalva no `result.json`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 284 instr. (censo), 1136 B, arestas, 47 calls (censo) | `census.json` + `census.bin` | `ea696e2e…` / `03aa47f7…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `594416f6…` (capstone 5.0.7) |
| Cross-check 284/284, 47/47, 42/42 | `crosscheck.json` | `69c9facf…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `7c15cabd…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, baixado da main) | `40c16953…` |
| Aceite do filho / escopo do sub-lote 14 | `specs_sub-batch-14.json` | `0c721ad7…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. O censo deste filho ainda confirma identidades que o contrato parcial de 02000199 registrou como cross-reference (ver item 7 acima).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink), 0x1b88988 (bounds-failure sink), 0x1b889a4 (cast-failure sink) e 0x1b8884c (stub final) — exact semantics on the null/bounds/cast paths in this machine.
- **U2** — Static identities and iTween hash meanings: which keys the 8 slots carry and what the guard flag at [x8,#0xe0] denotes.
- **U3** — Unity scheduler semantics of yielding the nested LoadIcon enumerator, the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (get_transform, get_localPosition, set_localPosition, LoadIcon, set_alpha, get_gameObject, iTween.Hash, iTween.MoveTo); in particular what LoadIcon does (see 0200019e) and when the tween completes relative to the state-2 resume.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b8885c (pre-call guard), 0x1b887cc (array allocation), 0x1b88860 (cast/type check), 0x1b88864 (factory).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The started iTween MoveTo tween is left running on every exit path; whether anything cancels it is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and float meanings: which iTween hash keys the 0.25f, 0.5f, Vector2 and bool-true slots fill and what the four static slots denote in game terms.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, espera aninhada, parada e destruição do host vivem fora deste recorte.
- Diferente do filho 02000199, **não há jump table aqui**: o despacho é linear por `cmp` e o censo cobre 100% da janela (284/284). Não há `unassigned_case_bodies`.
- Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- Gate mecânico pré-entrega rodado nesta rodada (ver `gate.py`): endereços citados conferidos contra o desassembly, linhas `.cs` conferidas como declarações, taken estrito 42/42 vs RET 1, ids U<n> únicos, metadados do censo verbatim.
