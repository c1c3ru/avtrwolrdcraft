# Notas — T026/STATE_MACHINE/020001ef (sub-lote 14, grupo C, lote 4 do T026)

Máquina: `<OnBlackFridayProductAvailableInternal>d__17`, typedef 493, token `0x020001ef`,
dono `PazuCore.BlackFridayManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone,
nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (13.083 bytes, SHA
     `6aaaa121eb6a04533d277143019eb97d0899111f85210bd7c0b056f622220336`) — confere com a
     spec em `specs_sub-batch-14.json` (o campo `bytes` da spec, 1212, é o tamanho do `.bin`,
     mesma convenção do modelo).
   - `census.bin` (1.212 bytes, SHA
     `f104e99623bb808efc31dc7818820598b942fcbb0a566de164e40e7cac872b61`) — confere com
     `inspection.sha256` do censo e com o `bytes` da spec.
   - `owner.cs` (SHA `5378b1d840de3f44ecda860da3d9ce9e525050de834e05d09a91cc5244a2555e`) —
     `BlackFridayManager.cs`, baixado da main.

2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em `move-next.asm.txt`
   (SHA `c7bfa6085eab6c3731666b2226e49e9313de558cce426306fe4c3a99ea5a3f54`, desassembly linear
   da janela inteira, 303 instruções). Cruzamento com o censo (ver `_evidence.json`):
   **58/58 endereços alcançáveis, 11/11 calls, 3/3 taken edges idênticas (strict taken; o RET
   em `0x1c93288` é contado separadamente, nunca como taken)** no conjunto alcançável do censo.
   Janela `0x1c92dd4..0x1c93290`, status `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.

3. **O censo é INCOMPLETO para este filho (achado principal).** O conjunto alcançável do censo
   tem só 58 instruções numa janela de 1.212 bytes porque o censo não conseguiu seguir o
   `br x10` indireto (jump table) em `0x1c92ea0` — a aresta desse site tem `target: null,
   inside: false`. O desassembly linear independente do mesmo `.bin` verificado encontra
   **303 instruções**: as 245 além do conjunto do censo são os 6 corpos de `case` do switch
   (estados 0..5), código real (não dados): stores de `state=-1` na entrada de cada corpo,
   5 stores de `Current` com write barrier, 5 saídas de yield (próximos estados 1, 2, 3, 4, 5)
   e 1 corpo de conclusão. Os 37 BLs adicionais e as 27 arestas taken adicionais estão no
   `_evidence.json` (`linear_calls`, `linear_taken_edges`).

4. **Despacho certificado (recorte):** guarda lazy-init com 11 BLs `0x1b886e8` (flag em
   `[x20,#0xc28]`, base `0x44f9000`); `ldr state` em `0x1c92e7c`, `cmp w8,#5`, `b.hi 0x1c93268`
   — estado fora de 0..5 (incluindo -1, unsigned) retorna `false`; estado em 0..5 vai para a
   jump table: `x9 = 0xb32186` (6 entradas uint8 na .rodata de `libil2cpp.so`, ausente),
   `x10 = 0x1c92ea4 + (byte << 2)`, `br x10` em `0x1c92ea0`. O despacho também carrega
   `<>4__this` (+0x28) em `x20`, consumido pelo último corpo em `0x1c93240`
   (`BL 0x1c920ec` com `x0 = <>4__this`). Cauda compartilhada de yield em `0x1c9325c`
   (state = w8, `return true`) e epílogo com `ret` em `0x1c93288`. Sumidouro de null
   `0x1b88980` em `0x1c9328c` (última instrução da janela, fora do conjunto do censo).

5. **Corpos de case SEM atribuição de estado (U12 — lacuna principal).** Os 6 corpos estão em
   `unassigned_case_bodies` no `result.json`, com conteúdo e saídas medidos, mas NENHUM número
   de estado é atribuído a nenhum corpo: a tabela em `0xb32186` vive em `libil2cpp.so` (ausente
   localmente). Entradas: `0x1c92ea4` (índice 0), `0x1c92fb4` (68), `0x1c930b4` (132),
   `0x1c931b4` (196), `0x1c93224` (224), `0x1c93270` (243). Os corpos formam uma cadeia de
   fases: cada um verifica um flag de conclusão e, se já setado, continua sincronicamente para
   a próxima fase (entradas de continuação `0x1c92fbc`, `0x1c930dc`, `0x1c931bc`); se não,
   cria/recupera o objeto assíncrono (helper `0x2b2b114`) e dá yield com o próximo estado
   (1, 2, 3, 4, 5). Essa cadeia é consistente com — mas NÃO prova — o mapeamento sequencial
   estado 0→`0x1c92ea4`, 1→`0x1c92fbc`, 2→`0x1c930dc`, 3→`0x1c931bc`, 4→`0x1c93224`,
   5→`0x1c93270` (bytes da tabela `[0, 68, 132, 196, 224, 243]`). Um revisor com os bytes da
   tabela resolve U12 por `target = 0x1c92ea4 + (table[state] << 2)`.

6. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__17` nas linhas 168–204 (4 campos:
   `<>1__state` +0x10, `<>2__current` +0x18, `<>8__1` +0x20, `<>4__this` +0x28); factory
   `OnBlackFridayProductAvailableInternal` nas linhas 269–270 com `[IteratorStateMachine]`;
   `<>c__DisplayClass17_0` nas linhas 37–44 (`newData` +0x10, `b__3(Data)` linha 43);
   `<>c` nas linhas 6–21 (`Func<bool> <>9__17_0/1/2`, `b__17_0/1/2` linhas 17/19/21).
   `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs,
   linhas 188–202; getters com hint `//Length: 8` — hint, não corpo medido).

7. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

8. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token
   `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads
   StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início
   **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr. (censo), 1212 B, arestas, 11 calls (censo) | `census.json` + `census.bin` | `6aaaa121…` / `f104e996…` |
| Desassembly MoveNext linear, 303 instr. (esta rodada) | `move-next.asm.txt` | `c7bfa608…` (capstone 5.0.7) |
| Classe/campos/factory/display class Cpp2IL | `owner.cs` | `5378b1d8…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | `0c721ad7…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **Censo incompleto (jump table):** o conjunto alcançável do censo (58 instruções) cobre só
  o despacho e a cauda; o desassembly linear do mesmo `.bin` verificado encontra 303
  instruções — os 6 corpos de case estão presentes como bytes, mas fora do conjunto do censo
  porque o censo não seguiu o `br x10` em `0x1c92ea0`. Detalhe em `divergences` no
  `result.json` e em `unassigned_case_bodies` (sem atribuição de estado).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.
- **U2** — Unidentified no-metadata call targets (0x2b2b114, 0x28802a0, 0x3cd1334, 0x3cd1388, 0x1c91fc4, 0x1c920ec, 0x339a46c) and the guard helper 0x1b8885c, plus the identities of the classes initialized by 0x1b886e8 and of the flag-chain objects.
- **U3** — Unity scheduler semantics of the yields and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed/in-binary callees; in particular what the yielded instruction objects wait on and what 0x1c91fc4/0x1c920ec return as Current.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and game-level meanings: which manager objects the flag chains belong to, what the three awaited operations are, and what newData denotes in game terms.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
- **U12** — State-to-case-body mapping of the jump table (main gap): the 6 index bytes at 0xb32186 live in libil2cpp.so (.rodata), absent locally. The yield-next-state chain (1, 2, 3, 4, 5, completion, in entry order) is consistent with the sequential mapping but does NOT prove it.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9) e do mapeamento da jump table (U12).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
