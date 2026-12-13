# T026/STATE_MACHINE/0200014a — <UpdateDistanceDelay>d__3 (SimpleUI.ScrollExtensions.DynamicScrollPoint)

Contrato temporal local (worker batch-03-sub-batch-12, 2026-12-12). Base: main HEAD d59ef7f3, tasks.json rev 2210, estado pending verificado por download fresco.

## Veredicto do worker

**Done-candidato** (aguardando revisão independente antes de done): dispatch totalmente resolvido a partir dos bytes — só 2 estados (0 e 1), sem jump table, sem branch indireto no dispatch, nenhum case body sem atribuição. MoveNext: 46 instruções, 184 bytes, janela 0x23bcfa8..0x23bd060 (184 bytes), file_offset 0x23b8fa8 (delta 0x4000, verificado 2x: metadata_targets do próprio censo + ELF do libil2cpp.so). Taken estrito: 6; RET: 0x23bd058 (contado separadamente). Calls: 7 (censo: 7). Padrão de lacunas idêntico ao do done merged 0200019d (Dispose/Reset/get_Current/.ctor/fábrica não medidos, unknowns explícitos).

## Resumo
- Máquina `<UpdateDistanceDelay>d__3` (SimpleUI.ScrollExtensions.DynamicScrollPoint): dispatch TOTALMENTE resolvido a partir dos bytes — só 2 estados (0 e 1), sem jump table, sem branch indireto no dispatch. Nenhum case body sem atribuição.
- Lazy method-init guard precede o dispatch (medido): flag byte em [x20,#0x6de] (x20 = 0x44fe000), helper BL 0x1b886e8 só na primeira chamada.
- Estado 0: aloca um WaitForEndOfFrame novo, yield (Current escrito + write barrier + estado=1), retorna true.
- Estado 1: lê `<>4__this`, chama `ScrollRect.get_normalizedPosition` e `DynamicScrollPoint.UpdateDistance`, retorna false (completa, estado -1). Sem re-arm nesta máquina.
- Assimetria medida: `<>4__this` nulo ou o campo ScrollRect (+0x40) nulo → sink de falha (BL 0x1b88980).
- Lacunas (como nos done merged): Dispose/Reset/get_Current/.ctor e corpos da fábrica e dos callees NÃO medidos (só assinaturas); semântica dos helpers 0x1b886e8/0x1b88970/0x1b88694/0x1b88980 inferida, não provada; nenhum StartCoroutine medido para esta máquina (quem inicia é desconhecido); T024/T025 pendentes.
- file_offset do MoveNext (0x23b8fa8) provado DUAS vezes: delta 0x4000 pinado pelos 3 metadata_targets do próprio censo E pelos program headers ELF do libil2cpp.so (segmento RX 0x1914d6c..0x3f95d80), com bytes no file_offset idênticos ao census.bin.
- Divergência vs spec guardada: a spec dizia libil2cpp.so "404 on main"; ele ESTÁ na main agora (il2cpp_in/libil2cpp.so, commit d59ef7f3) — usado somente-leitura neste run.

## Dispatch (medido)

- Guard: `ldrb flag [x20,#0x6de]` → `tbnz` pula a init quando setada; senão BL 0x1b886e8 e flag=1.
- `ldr w8,[x19,#0x10]` (estado) → `cmp #1` → `b.eq` estado 1; `cbnz` qualquer outro estado (incl. -1) → retorna false.
- Estado 0: yield (Current escrito + write barrier + estado=1), retorna true.
- Estado 1: trabalho + decisão (completion / sink de falha em nulo).
- Estado é gravado como -1 na entrada do estado 1 (antes de qualquer call) e transitoriamente -1 no estado 0 (antes da alocação).

## Unknowns (11)

- **U1** — Helpers 0x1b886e8 (method-init guard), 0x1b88970 (allocation), 0x1b88694 (write barrier) e 0x1b88980 (failure sink) — exact semantics on the paths of this machine.
- **U2** — Bodies of the managed callees (WaitForEndOfFrame..ctor, ScrollRect.get_normalizedPosition, DynamicScrollPoint.UpdateDistance).
- **U3** — Unity scheduler semantics of yielding (WaitForEndOfFrame) and of the (unmeasured) start call — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Factory body: what the factory stores into the fresh instance (in particular <>4__this) and when the instance is first resumed.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Dispose / Reset / get_Current (both) / .ctor bodies — NOT measured in this run (signatures only, from the owner .cs).
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is pending with 0 children (unreconciled); T025 is pending (7 done, 9 ready, 1 rejected); T022/T023 are pending and were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U8** — Window completeness: the MoveNext body beyond the inspection window (if any) is unproven.
- **U9** — Caller / start provenance: who calls the private factory, with which arguments, and how the coroutine is started (StartCoroutine call site not measured).
- **U10** — Declared name/type of the receiver field at <>4__this+0x40 (used as the ScrollRect for get_normalizedPosition).
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 event declarations or the 1,147 closure candidates.

## Gate pré-entrega (neste run)

- Endereços citados: todos instruções reais (re-desmontagem capstone 5.0.7, 46/46).
- Linhas .cs citadas: todas declarações (classe, campos, assinaturas, fábrica).
- Taken estrito 6 == censo; RET 0x23bd058 == censo; ids U<n> únicos.
- file_offset: delta 0x4000 re-derivado dos 3 metadata_targets DO PRÓPRIO censo + provado pelos program headers ELF; bytes no file_offset == census.bin.
- Metadados do censo (method + inspection) copiados verbatim para result.json.
- Nenhuma escrita no GitHub; nenhum clone; nenhum código do repo executado.
