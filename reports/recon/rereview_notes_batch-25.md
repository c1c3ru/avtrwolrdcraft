# Re-review notes — T026 lote 25 (batch-25), fix-up round

**Reviewer:** independent-rereview-batch-25 (did not build the package, did not perform the first review)
**Date:** 2026-12-16
**Base:** main HEAD `ccad28e0`, queue rev 2289 (`reports/recon/tasks/T026.json`)
**Scope:** ONLY the 2 children the first review rated accept-partial (02000199, 02000396). The other 18 children were not re-reviewed here.
**Re-review of:** `review/review_batch-25.json` + `review/review_notes_batch-25.md` (first independent review, 2026-12-16)

## Final tally

| Verdict | Count |
|---|---|
| accept | 2 |
| accept-partial | 0 |
| reject | 0 |
| **total** | **2** |

Mechanical re-derivation: **72 checks, 72 PASS, 0 FAIL** (36 per child). Both defects found by the first review are fixed; nothing else changed.

## Verdicts per child

### accept (2)

#### 02000199 — `<Init>d__19`, PazuCore.FullGamePackButton (sub-batch 14, blocking U13)

- **Fix verified in all three files:**
  - `result.json`: `prior_work.reviewer = "independent-review-sub-batch-14"`; established[4] now reads "…independently reviewed: verdict accept-partial, blocking unknown U13. Carried verbatim into prior-batch-04/02000199/."
  - `claim.json`: "…was independently reviewed as accept-partial with blocking unknown U13…"
  - `notes.md` prior-work line: "Independent review (independent-review-sub-batch-14): verdict **accept-partial**, blocking unknown **U13**."
- **No residue:** `grep -rniE 're-reviewed|independent-rereview'` and `'rereview|re-review'` over the whole child directory (result.json, claim.json, notes.md, _evidence.json): 0 hits.
- **Citation now matches the source, read directly:** `review_sub-batch-14.json`, `verdicts[0]`, child 02000199, machine `<Init>d__19`, verdict **accept-partial**, reviewer field `independent-review-sub-batch-14`, base main 91983211 / queue rev 2124, date 2026-12-12. U13 is attested twice in that entry ("transitions T3/T7 state the mapping is unresolved (U13)"; claim status "partial contract for scope (jump table unresolved, U13)").
- **Everything else still holds:** DiffableCs re-derived from `evidence/PazuCore_FullGamePackButton.cs` — class lines 20–56 (brace-matched), interfaces `IEnumerator<Object>, IEnumerator, IDisposable`, all 4 fields verbatim with no unquoted field line left over, MoveNext stub line 42, `[IteratorStateMachine(typeof(<Init>d__19))]` line 103 with declaring method `private IEnumerator Init() { }` line 104, owner `FullGamePackButton` (lines 3–121) in namespace `PazuCore`; file sha256/size/blob match result.json. Queue facts (title, pending, typedef 407, token 0x02000199, owner, machine, kind, disposition, dependencies T022–T025) match `T026.json`. Claim stays `pending_candidate`, no lifecycle asserted.
- **Nothing else changed:** current result.json matches every value recorded in `review_batch-25.json` except the reviewer (the only diffablecs difference is the review JSON omitting the `movenext_body` key — a recording-shape difference, not a file change). All 10 carried files in `prior-batch-04/02000199/` recomputed: sha256+size match both the `prior_work.files` hashes and the batch-04 `sub-batch-14/02000199/` sources; file lists identical.

#### 02000396 — `<Timer>d__52`, PazuCore.AF.TimeLimit.TimeLimitDataManager (sub-batch 17, blocking U1)

- **Fix verified in all three files:**
  - `result.json`: `prior_work.reviewer = "independent-review-sub-batch-17"`; established[4] now reads "…independently reviewed: verdict accept-partial, blocking unknown U1. Carried verbatim into prior-batch-04/02000396/."
  - `claim.json`: "…was independently reviewed as accept-partial with blocking unknown U1…"
  - `notes.md` prior-work line: "Independent review (independent-review-sub-batch-17): verdict **accept-partial**, blocking unknown **U1**."
- **No residue:** same two greps over the whole child directory: 0 hits.
- **Citation now matches the source, read directly:** `review_sub-batch-17.json`, `verdicts[0]`, child 02000396, machine `<Timer>d__52`, verdict **accept-partial**, reviewer field `independent-review-sub-batch-17`, base main 91983211 / queue rev 2124, date 2026-12-12. U1 is attested 6 times in that entry, including "pending_candidate declared in result.json and claim.json (blocking U1)" and scope note "state->case mapping unassigned, U1".
- **Everything else still holds:** DiffableCs re-derived from `evidence/PazuCore_AF_TimeLimit_TimeLimitDataManager.cs` — class lines 224–260 (brace-matched), interfaces `IEnumerator<Object>, IEnumerator, IDisposable`, all 4 fields verbatim with no unquoted field line left over, MoveNext stub line 246, `[IteratorStateMachine(typeof(<Timer>d__52))]` line 437 with declaring method `private IEnumerator Timer() { }` line 438, owner `TimeLimitDataManager` (lines 3–442) in namespace `PazuCore.AF.TimeLimit`; file sha256/size/blob match result.json. Queue facts (title, pending, typedef 916, token 0x02000396, owner, machine, kind, disposition, dependencies T022–T025) match `T026.json`. Claim stays `pending_candidate`, no lifecycle asserted.
- **Nothing else changed:** current result.json matches every value recorded in `review_batch-25.json` except the reviewer (same `movenext_body` recording-shape note as above). All 9 carried files in `prior-batch-04/02000396/` recomputed: sha256+size match both the `prior_work.files` hashes and the batch-04 `sub-batch-17/02000396/` sources; file lists identical.

## What was verified (method)

Re-derived from raw sources, never trusting the builder's extraction:

1. **Citation fix** — all three citation sites per child read in full; whole child directory grepped for `re-reviewed`, `independent-rereview`, `rereview`, `re-review` (0 hits in both).
2. **Original review entries** — the verdict entry for each child read directly from `review_sub-batch-14.json` / `review_sub-batch-17.json` (verdicts[0] in each): verdict, machine, reviewer field, blocking unknown, base, date.
3. **DiffableCs evidence** — both `.cs` files re-read from `scratch/evidence/`: machine class declaration found by regex, class end re-derived by brace matching, interfaces, every quoted field matched verbatim in range with completeness check, MoveNext stub line, `[IteratorStateMachine]` attribute line + declaring-method line, owner class/namespace nesting by brace range. File sha256, size and git blob SHA recomputed.
4. **Queue facts** — child id, title, state (pending), type_definition_index, type_token, owner, machine, kind, disposition, dependencies and scope reason checked against `scratch/T026.json` for both children.
5. **Claim scope** — both `claim.json` texts read in full: no lifecycle/state/transition/yield/completion/error/cancel assertion; each stays `pending_candidate`.
6. **No other change** — current `result.json` compared field-by-field against the values recorded in `review_batch-25.json` (diffablecs, prior_work minus reviewer, top-level fields, established/not_established); `notes.md` and `claim.json` read in full; `_evidence.json` checked for consistency with result.json / T026.json (it carries no reviewer citation). The first review's checks not re-run individually were spot-checked against their recorded details; no discrepancy found.
7. **Prior batch-04 carry-over** — sha256 + size recomputed for every file in `prior-batch-04/<cid>/` vs both the `prior_work.files` hashes and the source dirs in `avtrwolrdcraft-t026/batch-04/sub-batch-14|17/<cid>/`: all byte-identical, file lists identical.

## Observations (not failures)

- The first review's checks `prior_reviewer_matches_rereview_file` / `rereview_file_reviewer_recorded` are obsolete by design: the fix intentionally stops citing the rereview and cites the original review instead. They are replaced here by `orig_review_reviewer_is_cited_reviewer`. No file in either child claims a rereview verdict entry exists.
- The word "review" still appears in `_evidence.json`, but only inside the queue's own acceptance-criteria text ("…explained with pinned bytes and independent review"), which is queue content, not a citation — not a residue of the defect.
- As in the first review, `result.json` established[3] renders the queue scope's `type_token` as `<redacted>` in prose; the structured `type_token` field carries the real token and matches the queue. Cosmetic and consistent; not a false fact.

## Scope limits

- Scope is ONLY the 2 children named in the task; the other 18 batch-25 children were not re-reviewed.
- The prior disassembly contracts themselves (census/asm content) were not re-measured; only their verbatim carry-over and the citation of their verdicts were verified, as in the first review.
- Main HEAD `ccad28e0` could not be verified locally (no repo clone with that HEAD in this environment). The `.cs` git blob SHAs were verified by recomputation.
- No network or GitHub access was used; nothing was written outside `review/`.

## Files

- Full verdicts with per-check PASS evidence: `review/rereview_batch-25.json`
- This note: `review/rereview_notes_batch-25.md`
