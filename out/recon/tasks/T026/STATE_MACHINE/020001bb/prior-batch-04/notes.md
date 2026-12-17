# Notas — T026/STATE_MACHINE/020001bb (sub-lote 14, grupo A, lote 4 do T026)

Máquina: `<Start>d__15`, typedef 441, token `0x020001bb`,
dono `PazuCore.HomeLayout`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (13.461 bytes, SHA
     `7df0fddb534c90a03e1f40fe5a80ab97eed245a161a218b250a8996f4075bf7e`) —
     confere com a spec em `specs_sub-batch-14.json`.
   - `census.bin` (1.004 bytes, SHA
     `acb331dd62d4fa2b7c964bcc2d4d4600a71f452ce2fb60b00a32d0fb1db3cee8`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (3.086 bytes, SHA
     `071e955431e46c0250ce531b1de042a18170508cfa2167ad4de6ed22e07320d5`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`): **61/61 endereços alcançáveis, 11/11 calls,
   3/3 taken edges idênticos** no conjunto do censo — mas o censo é INCOMPLETO para este filho: cobre só a guarda de entrada, o despacho e o caminho out-of-range/epílogo. O desassembly linear da mesma janela encontra **251 instruções**; as **190 fora do censo** são os 4 corpos de case + continuações compartilhadas + sumidouro, descritas SEM atribuição de estado em `unassigned_case_bodies`. Janela `0x23d69bc..0x23d6da8`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Despacho por jump table ilegível** — `cmp w8,#3; b.hi 0x23d6d68` (estado > 3 → `false`) + `br x10` em `0x23d6a8c` com tabela de 4 entradas byte em `0xb56a1f` (em `libil2cpp.so`, ausente); base `0x23d6a90`, alvo = `0x23d6a90 + (table[state] << 2)`. O mapeamento estado→corpo NÃO foi resolvido (U13): nenhum número de estado é atribuído a nenhum corpo. Os 4 candidatos de entrada são `0x23d6a90`, `0x23d6b30`, `0x23d6c3c` e `0x23d6c8c` — cada um só alcançável pela tabela (cada um precedido por um branch). As caudas de yield MEDEM o próximo estado (1, 2, 3), mas nunca o estado de entrada.
4. **Corpos descritos SEM atribuição de estado** (detalhe em `unassigned_case_bodies`):
   - A (`0x23d6a90`): `state=-1`; `BL 0x1ca6610`; `tbz` → continuação E; senão cadeia estática + `BL 0x3ccb8d8`; `tbz` → E; senão `BL 0x3cdc214` (w1=1, w20=1); yield `Current=null`, próximo estado 1, `return true`.
   - B (`0x23d6b30`): `state=-1`; `BL 0x3cdc65c`; cai na continuação E.
   - E — continuação compartilhada (`0x23d6b64`): cadeia `[0x41ae000+0xe28]` com byte `[x8,#0x20]`; se 0 → bloco de flag `0x23d6c44`; senão constrói o delegado `Func<Boolean>` (`BL 0x2b2b114`, cache em `[x0,#8]!`) e o objeto de yield (`BL 0x3cd1388`); yield objeto, próximo estado 2, `return true`.
   - C (`0x23d6c3c`): `state=-1`; bloco de flag `[0x41ae000+0x780]` com byte `[x8,#0x88]`; se setado → bloco de conclusão F; senão `safeTimer = 0.0`; re-checa a flag: se 0 → yield `Current=null`, próximo estado 3; senão → F.
   - D (`0x23d6c8c`): `safeTimer += BL 0x3cd1b3c` (float em s0); compara com 3.0f; se ≤ 3.0 → re-checa a flag; senão `SystemLogError` (string `[0x41dd000+0xc38]`) e → F.
   - F — conclusão compartilhada (`0x23d6d10`): `BL 0x25bb278` (owner, `[0x41ae000+0xe18]`); `BL 0x2573f38` (x1 = `[0x41dd000+0xc28]`); `owner._homeButtonsCanvas (+0x28)` = resultado; `return false`.
   - G (`0x23d6d70`): yield `Current=null`, próximo estado 3, `return true`.
   - Sumidouro: 5 `cbz` → `BL 0x1b88980` em `0x23d6da4` (última instrução da janela, fora do censo). Sem sumidouros de bounds/cast.
5. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__15` nas linhas 20–55 (4 campos: `<>1__state` `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<safeTimer>5__2` float `+0x28` linha 25), classe `<>c` linhas 6–18 (predicado `<Start>b__15_0` linha 15, campo estático `<>9__15_0` linha 9), factory `Start()` com `[IteratorStateMachine]` nas linhas 128–129; campos do dono acessados: `_homeButtonsCanvas` `+0x28` (linha 62). O prólogo salva `d8` (`str d8,[sp,#-0x30]!`) — registrador float callee-saved usado por `<safeTimer>5__2` (s8).
6. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, disposição `conditional_dependency_pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
7. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido. Verificado contra o arquivo local na rodada do filho 2 (tokens, vaddrs e literais conferem). `Start` é um método de lifecycle do Unity: o engine inicia esta coroutine.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 61 instr. (censo), 1004 B, arestas, 11 calls (censo) | `census.json` + `census.bin` | `7df0fddb…` / `acb331dd…` |
| Desassembly MoveNext (esta rodada, 251 instr. lineares) | `move-next.asm.txt` | ver `result.json` (capstone 5.0.7) |
| Cross-check 61/61, 11/11, 3/3 (+190 lineares) | `crosscheck.json` | ver `result.json` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `071e9554…` |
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

Nenhuma no conjunto do censo: censo == desassembly em endereços, calls e arestas (61/61, 11/11, 3/3); offsets Cpp2IL == uso no MoveNext. A divergência estrutural é o censo incompleto: 190 instruções lineares fora do conjunto alcançável, todas descritas em `unassigned_case_bodies` sem atribuição de estado.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.
- **U2** — Static identities: which managed statics the GOT slots denote, what the [x8,#0x20] and [x8,#0x88] flag bytes mean.
- **U3** — Unity scheduler semantics of the null yields, the heap-object yield and Start — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees in the case bodies (0x1ca6610, 0x3ccb8d8, 0x3cdc214, 0x3cdc65c, 0x3cd1388, 0x3cd1b3c, 0x25bb278, 0x2573f38, 0x1ca5714); in particular what 0x3cd1388 constructs and what 0x3cd1b3c returns.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window; the case bodies are linear disassembly, not census-reachable).
- **U6** — Helper internals: 0x1b886e8 (13× linear), 0x1b88694 (5×), 0x1b8885c (6×), 0x1b88970 (2×), 0x2b2b114 (1×).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior). Start is a Unity lifecycle method.
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and float meanings: the [x8,#0x20] and [x8,#0x88] flag bytes, what BL 0x3cd1b3c returns, what the 3.0f comparison on <safeTimer>5__2 means in game terms, and what the error string [0x41dd000+0xc38] says.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
- **U12** — Helper 0x1b8885c — exact semantics (flag==0 guard before a call).
- **U13** — STATE-TO-BODY MAPPING UNRESOLVED (key gap for this child): which case body runs for each state 0, 1, 2, 3. The 4 table bytes at 0xb56a1f live in libil2cpp.so (absent locally).
- **U14** — Callee identities for case-body calls are NOT in this child's census. Sibling-pinned only: SystemLogError 0x1ca5714 (0200019e census) and the delegate helper 0x2b2b114. The yield callee 0x3cd1388 is 0x54 past the proven WaitUntil..ctor 0x3cd1334 (0200019e census) but that proximity proves NOTHING about its identity.
- **U15** — Whether 0x23d6d70 (yield tail G) or any other address is also a jump-table target, and the exact reachability of the shared blocks E/F/G from each body.

## Ressalvas para a revisão

- Este contrato é **PARCIAL** e o filho permanece **pending documentado**: o mapeamento estado→corpo (U13) não foi resolvido porque a jump table vive em `libil2cpp.so`, ausente localmente. Não forçar: o motivo está registrado.
- Este contrato **passou por revisão independente** (review_sub-batch-14, 2026-12-12): rejeitado por dois erros numéricos estreitos (delta do file_offset e o site do store de body D), ambos corrigidos no fix-up; a re-revisão das linhas corrigidas ainda está pendente. O filho permanece **pending documentado** (accept-partial, não done).
- A função de início sozinha **não** certifica a coroutine: agendamento, espera aninhada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- O registro do método no censo **não traz `image` nem `file_offset`**; o `file_offset` `0x23d29bc` foi derivado como `vaddr − 0x4000` (delta provado pelo censo do filho 0200019d).
- A certificação final depende de T024/T025 (U9).
- Gate mecânico pré-entrega rodado nesta rodada (ver `gate.py`): endereços citados conferidos contra o desassembly, linhas `.cs` conferidas como declarações, taken estrito 3/3 vs RET 1, ids U<n> únicos, metadados do censo verbatim.
