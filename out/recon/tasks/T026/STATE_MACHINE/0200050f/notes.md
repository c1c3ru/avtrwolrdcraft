# 0200050f — `<RotateCarouselLoop>d__32` (StarsPass.PacksWidgetsAnimator)

**Verdict: done-candidate** (temporal contract complete for the measured MoveNext window; awaiting independent review before done).

## Summary
- Machine: `<RotateCarouselLoop>d__32`, type_definition_index 1293, type_token `0x0200050f`, mdi 7539, token `0x06001d74`, vaddr `0x1d40e54`.
- MoveNext window `0x1d40e54..0x1d40f7c` (296 bytes), 74 instructions; file_offset `0x1d3ce54` (delta 0x4000, re-derived from this child's own 3 census metadata_targets and proven independently from the ELF program headers of the verified libil2cpp.so copy; .so bytes at the offset are byte-identical to the census .bin).
- Dispatch fully resolved: 2 states (0, 1), `cmp #1`, no jump table, no indirect branch, no unassigned case bodies. A lazy method-init guard precedes dispatch (flag byte `[x20,#0x3c5]`, x20 = 0x44fa000; BL 0x1b886e8).
- Taken strict 13 (RET 0x1d40f74 named separately, never counted as taken). Calls 8 (3 with census metadata_targets, 1 init guard, 1 allocation helper, 2 write barriers, 1 failure sink). Crosscheck clean: 74/74 addresses, 8/8 calls, 13/13 taken edges.
- Evidence: no stored evidence existed for this child — census.json/.bin + owner.cs downloaded fresh from main in this run and SHA-verified against the spec (census.json `396899023e13bfec164f194d7b7fc1c240ffd02e109f560421df26752f117daf`).

## Dispatch / semantics
- **State 0 (setup):** state = −1; if `_rotateDelay` (+0xd8) is null, create `WaitForSeconds(_timeBetweenAnims)` (duration from `_timeBetweenAnims`, +0x68, owner.cs line 109) and cache it in the OWNER's `_rotateDelay` field (with write barrier). Then the shared yield block.
- **State 1 (rotate):** state = −1; if `_isCarouselRunning` (+0xd5, line 134) is clear → return false (loop ends). If `_isRotateCarousel` (+0xd4, line 133) is clear → skip the rotation work but still yield (paused, not stopped). Otherwise `_currentDotIndex` (+0x98, line 125)++ , wrapped to 0 when it equals `_dots.Length` (array +0x50, line 101), then `SyncDots()` (0x1d3f9a0) and `WidgetsCarouselAnim()` (0x1d4026c), then the yield block.
- **Yield block (shared, T7):** if `_isCarouselRunning` is clear → return false (the loop can stop even mid-yield); else Current = the cached `_rotateDelay` (the SAME WaitForSeconds instance is re-yielded every frame — it is created once and cached in the owner), state = 1, return true.
- **Other states** → return false, no side effects.
- **Null checks (3 cbz):** `<>4__this` null (0x1d40ea4 state 0, 0x1d40ef4 state 1) and `_dots` null (0x1d40f18) → failure sink BL 0x1b88980 at 0x1d40f78 (last instruction of the window; no RET follows it in-window; whether it throws or returns is UNKNOWN, U1).
- No StartCoroutine call site measured for this child (the private factory `RotateCarouselLoop()` lines 164–165 has no measured caller; the owner field `_rotateCoroutine` +0xe0, line 136, is the likely handle storage, but no write to it was measured here).

## Unknowns (U1–U11, see result.json)
- U1 helpers 0x1b886e8 / 0x1b88970 / 0x1b88694 / 0x1b88980.
- U2 loop-control provenance (who clears `_isCarouselRunning`; `SetIsRotateCarousel` body unmeasured).
- U3 Unity scheduler semantics (yield, stop, host destruction — unobserved).
- U4 bodies of WaitForSeconds..ctor, SyncDots, WidgetsCarouselAnim.
- U5 full exception regions / complete method bodies.
- U6 Dispose / Reset / get_Current (both) / .ctor — NOT measured (signatures only).
- U7 dependencies T022/T023/T024/T025 all pending (T025: 7 done / 9 ready / 1 rejected; T024: 0 children).
- U8 window completeness. U9 caller/start provenance. U10 `_rotateCoroutine` handle tracking / OnDestroy. U11 global coverage.

## Divergences
- Spec claim "libil2cpp.so 404 on main" is STALE: it is present at `il2cpp_in/libil2cpp.so` (main HEAD d59ef7f3); the verified local copy was used read-only for the file_offset/ELF cross-check in this run (see `result.json → divergences[]`).

## Gate
- Run: `sed 's/TOKENS =.*/TOKENS = ["0200050f"]/' _my5/gate_my5.py > _my5/gate_one.py && python3 _my5/gate_one.py` (from `batch-03/sub-batch-12/`).
- Result: **PASS** (70 cited in-window addresses, all real instructions; 8 call targets; .cs lines [54, 55, 56, 133, 134, 136, 160, 164, 165, 171] all declarations; linear taken=13, RET match; U-ids unique; census metadata verbatim; crosscheck clean 74/74, 8/8, 13/13; file_offset 0x1d3ce54 delta 0x4000 with .so bytes == census.bin; claim SHAs match; 9 transitions, unassigned=[]).
