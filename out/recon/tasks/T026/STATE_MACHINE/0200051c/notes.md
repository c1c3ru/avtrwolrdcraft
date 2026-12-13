# 0200051c — `<MoveAllStarsToStarsPassBar>d__7` (StarsPass.StarsAnimationUtils)

**Verdict: done-candidate** (temporal contract complete for the measured MoveNext window; awaiting independent review before done).

## Summary
- Machine: `<MoveAllStarsToStarsPassBar>d__7`, type_definition_index 1306, type_token `0x0200051c`, mdi 7607, token `0x06001db8`, vaddr `0x1d44a40`.
- MoveNext window `0x1d44a40..0x1d44dcc` (908 bytes), 227 instructions; file_offset `0x1d40a40` (delta 0x4000, re-derived from this child's own 11 census metadata_targets and proven independently from the ELF program headers of the verified libil2cpp.so copy; .so bytes at the offset are byte-identical to the census .bin).
- Dispatch fully resolved: 3 states (0, 1, 2), `cmp #2` / `cmp #1`, no jump table, no indirect branch, no unassigned case bodies. A lazy method-init guard with TEN call sites precedes dispatch (flag byte `[x20,#0x3e4]`, x20 = 0x44fa000; BL 0x1b886e8).
- Taken strict 24 (RET 0x1d44dc4 named separately, never counted as taken). Calls 39 (11 with census metadata_targets, 10 method-init guards, 5 allocation helpers, 8 write barriers, 2 class-init helpers, 1 failure sink, 2 callees without metadata targets). Crosscheck clean: 227/227 addresses, 39/39 calls, 24/24 taken edges.
- Evidence: no stored evidence existed for this child — census.json/.bin + owner.cs downloaded fresh from main in this run and SHA-verified against the spec (census.json `a29d245e300e64ec2b3bbef5bc0ae8927e2d1bd1b55a799f26c1f2de82dc2158`).

## Dispatch / semantics
- **State 0 (closure setup):** state = −1; allocate `<>c__DisplayClass7_0`, copy starsBarManager/onComplete/releaseStar from the machine fields (+0x20/+0x28/+0x30), set shouldUpdateBarAmount = 1, store into `<>8__1` (+0x48); then yield a fresh WaitForSeconds(**0.35s**, measured from .rodata 0xb2fcfc), state = 1, return true.
- **State 1 (capture target + start loop):** state = −1; `goToRectTransform.position` → `<targetWorldPosition>5__2` (+0x50/+0x58); call unidentified 0x2cf20e8 on spawnedStars (return ignored); `i = 0`; enter the loop.
- **State 2 (between-stars resume):** state = −1; `i++`; loop head.
- **Loop (per star):** while `i < spawnedStars.Count`: allocate `<>c__DisplayClass7_1`, link `<>8__1`, `animatedStar = spawnedStars[i]` (indexer call 0x2cf044c, identified by prologue disassembly); if the star is null (op_Equality) → skip it with NO tween and NO yield; else set `isLastStar = (i == Count − 1)`, `LeanTween.cancel(animatedStar)`, `LeanTween.move(animatedStar, target, 1.0s).setEase(26 = easeInBack).setOnComplete(Action → b__0)`, then yield a fresh WaitForSeconds(**0.05s** = DURATION_BETWEEN_STARS), state = 2, return true.
- **Loop exhausted** (or any state except 0/1/2) → return false, no side effects (Current keeps the last WaitForSeconds, never cleared).
- **Null checks (12 cbz)** → failure sink BL 0x1b88980 at 0x1d44dc8 (last instruction of the window; no RET follows it in-window; whether it throws or returns is UNKNOWN, U1).
- No StartCoroutine call site measured for this child (the factory `MoveAllStarsToStarsPassBar()` lines 146–147 is public static with no measured caller).

## Resolved by .so read-only probes (this run)
- `.rodata` floats: 0xb2fcfc = **0.35f** (first wait), 0xb2ff00 = **0.05f** (per-star wait). The 1.0f tween duration matches ANIMATION_DURATION.
- `0x2cf044c` = List<GameObject> indexer (bounds-checked element load, 8-byte stride, array data at +0x20; out-of-range helper BL 0x33786d8). Its x2 argument's role is NOT proven (U2).
- `0x2cf20e8` remains **unidentified** (U2/U4): prologue reads the list count and a type/delegate chain, does range arithmetic; return ignored; shape consistent with a list-ordering operation, but NOT proven; whether it reorders spawnedStars is UNKNOWN.
- `0x1b8885c` = class-init stub (first 5 words are unconditional branches, real body at +0x14), called only when the `[type+0xe0]` flag is clear.
- `setEase` code 26 = **easeInBack** (LeanTweenType enum, `out/cpp2il/DiffableCs/Assembly-CSharp/LeanTweenType.cs`, read from main in this run).
- The onComplete Action is bound to `<>c__DisplayClass7_1.<MoveAllStarsToStarsPassBar>b__0` (owner.cs line 29) — inferred, not proven from the slot value: it is the ONLY instance method on that class and the delegate target is a DisplayClass7_1 instance; the GOT slot value is runtime-relocated (U2).

## Unknowns (U1–U11, see result.json)
- U1 helpers 0x1b886e8 / 0x1b88970 / 0x1b88694 / 0x1b8885c / 0x1b88980; the guard for GOT slot 0x41b4000+0xc88 has no measured use in the window.
- U2 unidentified callee 0x2cf20e8; indexer's x2 role; Action bound-method inference.
- U3 Unity scheduler semantics (yield, stop, host destruction — unobserved).
- U4 bodies of Object..ctor, WaitForSeconds..ctor, get_position, op_Equality, LeanTween.cancel/move, setEase/setOnComplete, Action..ctor, and the b__0/b__1 callback bodies.
- U5 full exception regions / complete method bodies.
- U6 Dispose / Reset / get_Current (both) / .ctor — NOT measured (signatures only).
- U7 dependencies T022/T023/T024/T025 all pending (T025: 7 done / 9 ready / 1 rejected; T024: 0 children).
- U8 window completeness. U9 caller/start provenance. U10 callback chain (b__0/b__1, cached `<>9__1` delegate, releaseStar/onComplete order). U11 global coverage.

## Divergences
- Spec claim "libil2cpp.so 404 on main" is STALE: it is present at `il2cpp_in/libil2cpp.so` (main HEAD d59ef7f3); the verified local copy was used read-only for the file_offset/ELF cross-check, the .rodata float reads and the callee-prologue reads in this run.
- **Measured first-wait 0.35s vs .cs constant INITIAL_MOVEMENT_DURATION = 0.3** (owner.cs line 139): the binary's .rodata float at 0xb2fcfc is 0.35f; the contract uses the measured 0.35s (bytes win over the decompiled constant). The second wait (0.05s) matches DURATION_BETWEEN_STARS exactly.

## Gate
- Run: `sed 's/TOKENS =.*/TOKENS = ["0200051c"]/' _my5/gate_my5.py > _my5/gate_one.py && python3 _my5/gate_one.py` (from `batch-03/sub-batch-12/`).
- Result: **PASS** (227 cited in-window addresses, all real instructions; 39 call targets; .cs lines [8, 9, 10, 11, 12, 16, 23, 24, 25, 29, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 138, 139, 142, 146, 147] all declarations; linear taken=24, RET match; U-ids unique; census metadata verbatim; crosscheck clean 227/227, 39/39, 24/24; file_offset 0x1d40a40 delta 0x4000 with .so bytes == census.bin; claim SHAs match; 10 transitions, unassigned=[]). Note: the first gate run failed only on blank lines (13, 15, 26, 28) inside the "lines 6-16 / 21-29" ranges written in evidence_provenance; the ranges were corrected to cite declaration lines only (6, 8-12, 14, 16 and 21, 23-25, 27, 29) and the gate passed with no content change.
