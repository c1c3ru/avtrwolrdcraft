# T026/STATE_MACHINE/02000147 — <WatchTask>d__17 (SimpleUI.Scheduler)

Contrato temporal local (worker batch-03-sub-batch-12, 2026-12-12). Base: main HEAD d59ef7f3, tasks.json rev 2210, estado pending verificado por download fresco.

## Veredicto do worker

**Done-candidato** (aguardando revisão independente antes de done): dispatch totalmente resolvido a partir dos bytes — só 2 estados (0 e 1), sem jump table, sem branch indireto no dispatch, nenhum case body sem atribuição. MoveNext: 48 instruções, 192 bytes, janela 0x23bcb50..0x23bcc10 (192 bytes), file_offset 0x23b8b50 (delta 0x4000, verificado 2x: metadata_targets do próprio censo + ELF do libil2cpp.so). Taken estrito: 8; RET: 0x23bcc08 (contado separadamente). Calls: 6 (censo: 6). Padrão de lacunas idêntico ao do done merged 0200019d (Dispose/Reset/get_Current/.ctor/fábrica não medidos, unknowns explícitos).

## Resumo
- Máquina `<WatchTask>d__17` (SimpleUI.Scheduler): dispatch TOTALMENTE resolvido — só 2 estados, sem jump table. Nenhum case body sem atribuição.
- Estado 0: yield de `wait`, estado 1, true.
- Estado 1: avalia `condition`; se false → re-arma nova instância (`WatchTask` + `StartCoroutine`, repassando `endWhenTrue`) e retorna false; se true → roda `callbackWhenTrue` e retorna false SEM re-armar e SEM consultar `endWhenTrue`.
- ACHADO (U12): pelos bytes, condição verdadeira SEMPRE encerra o watcher, mesmo com endWhenTrue=false — o comportamento de repetição do `DoWhen(DoOnlyOnce=false)` NÃO está evidenciado nesta janela (pode viver no wrapper, não medido). Não inventado: registrado como unknown.
- Lacunas (como nos done merged): Dispose/Reset/get_Current/.ctor e corpos da fábrica e do StartCoroutine NÃO medidos; alvos dos 2 BLR não resolvidos; helpers inferidos; T024/T025 pendentes.
- file_offset do MoveNext (0x23b8b50): delta 0x4000 pinado pelos 2 metadata_targets do próprio censo E provado pelos program headers ELF do libil2cpp.so, bytes idênticos ao census.bin.
- Divergência vs spec guardada: libil2cpp.so "404 on main" na spec — ESTÁ na main agora (il2cpp_in/libil2cpp.so, commit d59ef7f3), usado somente-leitura.

## Dispatch (medido)

- `ldr w8,[x0,#0x10]` (estado) → `cmp #1` → `b.eq` estado 1; `cbnz` qualquer outro estado (incl. -1) → retorna false.
- Estado 0: yield (Current escrito + write barrier + estado=1), retorna true.
- Estado 1: trabalho + decisão (completion / re-arm via fábrica + StartCoroutine / sink de falha em nulo).
- Estado é gravado como -1 na entrada do estado 1 (antes de qualquer call) e transitoriamente -1 no estado 0 (antes da write barrier).

## Unknowns (12)

- **U1** — Helpers 0x1b88694 (write barrier) and 0x1b88980 (failure sink) — exact semantics on the paths of this machine.
- **U2** — Concrete target methods of the dynamic delegate invocations (BLR x9).
- **U3** — Unity scheduler semantics of yielding (YieldInstruction / null / WaitForSeconds) and of StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (factory WatchTask and StartCoroutine); in particular what the factory stores into the fresh instance and when StartCoroutine first resumes it.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Dispose / Reset / get_Current (both) / .ctor bodies — NOT measured in this run (signatures only, from the owner .cs).
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is pending with 0 children (unreconciled); T025 is pending (7 done, 9 ready, 1 rejected); T022/T023 are pending and were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U8** — Window completeness: the MoveNext body beyond the inspection window (if any) is unproven.
- **U9** — Caller / argument provenance: who calls the public wrapper with which arguments, and the concrete values of the factory arguments.
- **U10** — EndTask / external-stop path: how this coroutine is stopped, and whether the discarded StartCoroutine return value (Coroutine handle) is tracked anywhere.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 event declarations or the 1,147 closure candidates.
- **U12** — endWhenTrue is NOT consulted on the condition-true path: a true condition always ends this watcher, even when endWhenTrue=false — so the DoWhen(DoOnlyOnce=false) repetition behavior is NOT evidenced in this window.

## Gate pré-entrega (neste run)

- Endereços citados: todos instruções reais (re-desmontagem capstone 5.0.7 idêntica ao move-next.asm.txt guardado, 48/48).
- Linhas .cs citadas: todas declarações (classe, campos, assinaturas, fábrica).
- Taken estrito 8 == censo; RET 0x23bcc08 == censo; ids U<n> únicos.
- file_offset: delta 0x4000 re-derivado dos 2 metadata_targets DO PRÓPRIO censo + provado pelos program headers ELF; bytes no file_offset == census.bin.
- Metadados do censo (method + inspection) copiados verbatim para result.json.
- Nenhuma escrita no GitHub; nenhum clone; nenhum código do repo executado.
