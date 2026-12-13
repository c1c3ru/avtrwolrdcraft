# T026/STATE_MACHINE/02000175 — <Chain>d__4 (SimpleEasing.TweenManager)

Contrato temporal local (worker batch-03-sub-batch-12, 2026-12-12). Base: main HEAD d59ef7f3, tasks.json rev 2210, estado pending verificado por download fresco.

## Veredicto do worker

**Done-candidato** (aguardando revisão independente antes de done): dispatch totalmente resolvido a partir dos bytes — só 2 estados (0 e 1), sem jump table, sem branch indireto no dispatch, nenhum case body sem atribuição. MoveNext: 45 instruções, 180 bytes, janela 0x23c5c28..0x23c5cdc (180 bytes), file_offset 0x23c1c28 (delta 0x4000, verificado 2x: metadata_target do próprio censo + ELF do libil2cpp.so). Taken estrito: 9; RET: 0x23c5cd0 (contado separadamente). Calls: 4 (censo: 4). Padrão de lacunas idêntico ao do done merged 0200019d (Dispose/Reset/get_Current/.ctor/fábrica não medidos, unknowns explícitos).

## Resumo
- Máquina `<Chain>d__4` (SimpleEasing.TweenManager): encadeia N enumeradores em sequência, um por vez.
- Estado 0: j=0, enumeratorsLength = array.Length; se vazio, retorna false sem yield.
- Estado 1: j++ (retomada após o inner coroutine terminar).
- Loop: se j >= length → completa (false); senão `StartCoroutine(enumerators[j])` e yield do Coroutine retornado (Current), estado 1. O outer espera o inner terminar (semântica Unity documentada, não observada — U3).
- Dois sinks de falha distintos (medido): BL 0x1b88980 para nulos (3 cbz) e BL 0x1b88988 para o bounds check do indexer (b.hs) — o segundo é redundante com o loop-head check no caminho normal.
- Sem lazy method-init guard nesta janela (medido — ao contrário do irmão 02000174).
- StartCoroutine medido com call site próprio (0x23c5ca8, metadata_target no censo) — entry KNOWN_IDENTITY_MEASURED_CALL_SITE.
- Lacunas (como nos done merged): Dispose/Reset/get_Current/.ctor e corpos da fábrica e do StartCoroutine NÃO medidos (só assinaturas); semântica dos helpers 0x1b88694/0x1b88980/0x1b88988 inferida, não provada; quem monta o IEnumerator[] (provável ChainTweens) não medido; T024/T025 pendentes.
- file_offset do MoveNext (0x23c1c28) provado DUAS vezes: delta 0x4000 pinado pelo metadata_target do próprio censo (StartCoroutine) E pelos program headers ELF do libil2cpp.so (segmento RX 0x1914d6c..0x3f95d80), com bytes no file_offset idênticos ao census.bin.
- Divergência vs spec guardada: a spec dizia libil2cpp.so "404 on main"; ele ESTÁ na main agora (il2cpp_in/libil2cpp.so, commit d59ef7f3) — usado somente-leitura neste run.
- Evidência: não havia diretório guardado para este filho; censo + owner.cs baixados frescos da main neste run (SHAs conferem com a spec).

## Dispatch (medido)

- `ldr w8,[x0,#0x10]` (estado) + `ldr x0,[x0,#0x28]` (<>4__this) → `cmp #1` → `b.eq` estado 1; `cbnz` qualquer outro estado (incl. -1) → retorna false.
- Estado 0: init (j=0, length) → loop head.
- Estado 1: j++ → loop head.
- Loop head: `cmp j,length` → `b.ge` completa; senão corpo (bounds check redundante + StartCoroutine + yield, estado 1, true).
- Estado é gravado como -1 na entrada dos estados 0 e 1 (antes de qualquer call).

## Unknowns (11)

- **U1** — Helpers 0x1b88694 (write barrier), 0x1b88980 (failure sink) e 0x1b88988 (bounds sink) — exact semantics on the paths of this machine.
- **U2** — Inner enumerators: which IEnumerator instances the array holds, and their individual lifecycles (each is started via StartCoroutine, but what each one does is outside this machine).
- **U3** — Unity scheduler semantics of yielding a Coroutine (outer waits until the inner coroutine finishes) and of StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (StartCoroutine) and of the factory Chain; in particular what the factory stores into the fresh instance and when StartCoroutine first resumes the chain.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Dispose / Reset / get_Current (both) / .ctor bodies — NOT measured in this run (signatures only, from the owner .cs).
- **U7** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is pending with 0 children (unreconciled); T025 is pending (7 done, 9 ready, 1 rejected); T022/T023 are pending and were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U8** — Window completeness: the MoveNext body beyond the inspection window (if any) is unproven.
- **U9** — Caller / argument provenance: who calls the private factory, with which arguments, and how the IEnumerator[] array is built.
- **U10** — Stop path: how this chain coroutine (and the inner coroutine it is currently waiting on) is stopped, and whether the yielded Coroutine handle is tracked anywhere besides Current.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 event declarations or the 1,147 closure candidates.

## Gate pré-entrega (neste run)

- Endereços citados: todos instruções reais (re-desmontagem capstone 5.0.7, 45/45).
- Linhas .cs citadas: todas declarações (classe, campos, assinaturas, fábrica, ChainTweens).
- Taken estrito 9 == censo; RET 0x23c5cd0 == censo; ids U<n> únicos.
- file_offset: delta 0x4000 re-derivado do metadata_target DO PRÓPRIO censo + provado pelos program headers ELF; bytes no file_offset == census.bin.
- Metadados do censo (method + inspection) copiados verbatim para result.json.
- Nenhuma escrita no GitHub; nenhum clone; nenhum código do repo executado.
