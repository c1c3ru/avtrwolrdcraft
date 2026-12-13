# T026/STATE_MACHINE/02000174 — <Animate>d__3 (SimpleEasing.TweenManager)

Contrato temporal local (worker batch-03-sub-batch-12, 2026-12-12). Base: main HEAD d59ef7f3, tasks.json rev 2210, estado pending verificado por download fresco.

## Veredicto do worker

**Done-candidato** (aguardando revisão independente antes de done): dispatch de estados totalmente resolvido a partir dos bytes — 3 estados (0, 1, 2), sem branch indireto no dispatch de estados — E o dispatch de kind por jump table totalmente resolvido a partir do libil2cpp.so: 6 casos, todos os corpos dentro da janela, nenhum case body sem atribuição. MoveNext: 226 instruções lineares, 904 bytes, janela 0x23c5854..0x23c5bdc (904 bytes), file_offset 0x23c1854 (delta 0x4000, verificado 2x: metadata_targets do próprio censo + ELF do libil2cpp.so). Taken estrito: 31; RET: 0x23c5ba0 (contado separadamente); br indireto único 0x23c5980 (o dispatch da jump table). Calls: 36 lineares (censo: 26). Padrão de lacunas idêntico ao do done merged 0200019d (Dispose/Reset/get_Current/.ctor/fábrica não medidos, unknowns explícitos).

## Resumo
- Máquina `<Animate>d__3` (SimpleEasing.TweenManager): anima um Tween por frames.
- Estado 0: aloca o display class `<>c__DisplayClass3_0` (guarda o Tween em +0x10), lê o kind `[t+0xd0]` e despacha por jump table.
- Kind 0: yield de um WaitForSeconds novo (duração `[t+0x1c]`), próximo estado 1 — e na retomada em estado 1 a iteração TERMINA (retorna false, sem trabalho). Assimetria medida, registrada em T4/T9.
- Kinds 1-5: criam um Action distinto (métodos `<Animate>b__0`..`b__4` do display class; QUAL caso liga a QUAL método é desconhecido — U2) em `<easeCall>5__2` e caem no work loop NA MESMA chamada.
- Work loop (estado 2): enquanto remaining `[t+0x18]` > 0, invoca o delegate de update (retorna float subtraído do remaining), calcula progress `1 - remaining/total` em `[t+0x20]`, invoca o ease Action e yield do `wait` compartilhado do manager (WaitForEndOfFrame, +0x20), estado 2. Quando remaining <= 0: invoca o on-complete (se não nulo), depois CheckRepeat (se repeat) ou Release, retorna false.
- Kind > 5: ArgumentOutOfRangeException (tipo provado por metadata_target; o throw helper em si não provado — U1).
- Lacunas (como nos done merged): Dispose/Reset/get_Current/.ctor e corpos da fábrica e dos callees NÃO medidos (só assinaturas); alvos dos BLR não resolvidos; semântica dos helpers inferida, não provada; nenhum StartCoroutine medido para esta máquina (PlayTween é o provável entry, corpo não medido); T024/T025 pendentes.
- file_offset do MoveNext (0x23c1854) provado DUAS vezes: delta 0x4000 pinado pelos 4 metadata_targets do próprio censo E pelos program headers ELF do libil2cpp.so (segmento RX 0x1914d6c..0x3f95d80), com bytes no file_offset idênticos ao census.bin. Os 2 alvos cross-referenciados (WaitForSeconds..ctor, Action..ctor) também têm delta 0x4000.
- Divergências vs spec guardada: (1) a spec dizia libil2cpp.so "404 on main"; ele ESTÁ na main agora (il2cpp_in/libil2cpp.so, commit d59ef7f3) — usado somente-leitura neste run, inclusive para resolver a jump table. (2) O censo desta criança é INCOMPLETO: 167 instruções alcançáveis vs 226 lineares; o gap de 59 é EXATAMENTE os 6 corpos da jump table, resolvidos a partir do .so (tabela em 0xb569cf, bytes 00171e252c33). calls[] e crosscheck foram re-derivados do desassembly, não herdados do censo.

## Dispatch (medido)

- Guard: `ldrb flag [x20,#0x728]` → `tbnz` pula a init quando setada; senão 9× BL 0x1b886e8 e flag=1.
- Estados: `ldr w8,[x19,#0x10]` → `cmp #2` → `b.eq` estado 2; `cmp #1` → `b.eq` estado 1; `cbnz` qualquer outro estado (incl. -1) → retorna false.
- Kind (só estado 0): `ldr w9,[x8,#0xd0]` → `cmp #5` → `b.hi` throw path; jump table `br x11` com base 0x23c5984 + 4×byte da tabela em 0xb569cf.
- Estado 0: setup + kind dispatch; estado 1: retorna false imediatamente; estado 2: re-entra no work loop.
- Estado é gravado como -1 na entrada dos estados 0, 1 e 2 (antes de qualquer call).

## Unknowns (11)

- **U1** — Helpers 0x1b886e8 (method-init guard), 0x1b88970 (allocation), 0x1b88694 (write barrier), 0x1b88980 (failure sink), 0x1b886fc (throw path), 0x1b8884c (throw helper) e 0x1b8885c (release path) — exact semantics on the paths of this machine.
- **U2** — Concrete target methods of the dynamic delegate invocations (BLR x9/x8), and the case-to-method assignment of the 5 ease Actions (which of <Animate>b__0..b__4 each kind 1-5 binds).
- **U3** — Unity scheduler semantics of yielding (WaitForSeconds / WaitForEndOfFrame) and of the (unmeasured) start call — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (Object..ctor, WaitForSeconds..ctor, Action..ctor, CheckRepeat, Tween.Release, ArgumentOutOfRangeException..ctor).
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Dispose / Reset / get_Current (both) / .ctor bodies — NOT measured in this run (signatures only, from the owner .cs).
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is pending with 0 children (unreconciled); T025 is pending (7 done, 9 ready, 1 rejected); T022/T023 are pending and were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U8** — Window completeness: the MoveNext body beyond the inspection window (if any) is unproven.
- **U9** — Caller / start / stop provenance: who calls the private factory, with which arguments, how the coroutine is started (StartCoroutine call site not measured), and how it is stopped.
- **U10** — Declared names/types of the Tween fields read and written by this machine (+0x18, +0x1c, +0x20, +0xc0, +0xc8, +0xd0, +0xd4) and the body of Tween.Release.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 event declarations or the 1,147 closure candidates.

## Gate pré-entrega (neste run)

- Endereços citados: todos instruções reais (re-desmontagem capstone 5.0.7, 226/226; conjunto resolvido == linear).
- Linhas .cs citadas: todas declarações (classe, campos, display class + métodos b__0..b__4, assinaturas, fábrica, PlayTween/CheckRepeat).
- Taken estrito 31 (censo 26 + 5 nos corpos da jump table); RET 0x23c5ba0 == censo; ids U<n> únicos.
- Jump table: 6 bytes lidos do libil2cpp.so verificado (0xb569cf, 00171e252c33); todos os 6 alvos são instruções reais; os 59 endereços só-no-desassembly são exatamente os corpos + tail compartilhado.
- file_offset: delta 0x4000 re-derivado dos 4 metadata_targets DO PRÓPRIO censo + provado pelos program headers ELF; bytes no file_offset == census.bin.
- Metadados do censo (method + inspection) copiados verbatim para result.json.
- Nenhuma escrita no GitHub; nenhum clone; nenhum código do repo executado.
