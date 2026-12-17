# Review notes — T026 lote 25 (batch-25)

**Reviewer:** independent-review-batch-25 (did not build the package)
**Date:** 2026-12-16
**Base:** main HEAD `ccad28e0`, queue rev 2289 (`reports/recon/tasks/T026.json`)
**Package:** `scratch/t026-batch-25/` — 20 children, 10 new-evidence-only, 10 with prior batch-04 contracts

## Final tally

| Verdict | Count |
|---|---|
| accept | 18 |
| accept-partial | 2 |
| reject | 0 |
| **total** | **20** |

Mechanical re-derivation: **1521 checks, 1517 PASS, 4 FAIL** (the 4 failures are the same defect counted twice per child: missing rereview verdict entry + wrong reviewer citation — see below).

## Verdicts per child

### accept (18)

| Child | Machine | Owner | .cs lines |
|---|---|---|---|
| 0200000d | `<Start>d__32` | VideoPacksCreator | 6–41 |
| 0200000e | `<StartAnimations>d__34` | VideoPacksCreator | 44–81 |
| 02000028 | `<ThrowDogBall>d__11` | LevelCADogBallHandler | 24–59 |
| 0200002c | `<ThrowFrisbee>d__12` | LevelCAFrisbeeItemHandler | 24–60 |
| 02000067 | `<timeoutCheck>d__2` | LeanTester | 6–42 |
| 02000099 | `<Start>d__229` | iTween | 6–41 |
| 0200009a | `<TweenDelay>d__145` | iTween | 44–79 |
| 0200009b | `<TweenRestart>d__147` | iTween | 82–117 |
| 020000b5 | `<readInfo>d__188` | Reporter | 15–51 |
| 020000cd | `<FollowCoroutine>d__10` | LevelLockPositionItemHandler | 6–41 |
| 020001bb | `<Start>d__15` | PazuCore.HomeLayout | 20–56 |
| 02000272 | `<DownloadAudioClip>d__60` | PazuCore.Utils | 126–167 |
| 02000274 | `<DownloadTexture>d__58` | PazuCore.Utils | 211–252 |
| 020002d9 | `<AutoScroll>d__17` | PazuCore.EndSession.EndSessionCardsController | 42–79 |
| 020002da | `<WaitForInit>d__16` | PazuCore.EndSession.EndSessionCardsController | 82–117 |
| 0200036d | `<PrepareIntegrityToken>d__42` | PazuCore.PazuCloud.PazuCloudManager | 220–259 |
| 0200038c | `<UpdateCloudIfNeeded>d__5` | PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager | 133–168 |
| 0200042e | `<Start>d__16` | PazuCore.AF.Feed.FeedView | 34–72 |

For each of these, every check passed: machine class name, line range (re-derived by brace matching from the declaration line), every quoted field verbatim in range with no unquoted field line left over, interfaces, MoveNext stub line, `[IteratorStateMachine]` attribute line and the declaring-method line immediately after it, owner class/namespace and nesting, queue facts (title, state pending, type_definition_index, type_token, owner, machine, kind, disposition, dependencies), file sha256/size/git-blob-sha, claim scope (no lifecycle/state/transition/yield/completion/error/cancel assertion — all 20 claim texts were read in full), and, where applicable, byte-identical prior carry-over plus a rereview verdict entry that exists and says accept-partial.

### accept-partial (2) — wrong prior-verdict citation, fix required

#### 02000199 — `<Init>d__19`, PazuCore.FullGamePackButton (sub-batch 14, blocking U13)

- **What is wrong:** `result.json` cites `prior_work.reviewer = "independent-rereview-sub-batch-14"`, and `result.json` established[4], `claim.json` and `notes.md:29` all say the prior contract was "independently **re-reviewed**" as accept-partial. But `rereview_sub-batch-14.json` contains **no verdict entry for 02000199 at all — zero mentions of the child in the whole file**. The accept-partial verdict exists only in the original `review_sub-batch-14.json`, issued by reviewer **`independent-review-sub-batch-14`**.
- **What is still true:** the verdict value (accept-partial) is correct, and blocking unknown U13 is attested in the carried `claim.json` status ("partial contract for scope (jump table unresolved, U13)") and in the original review entry. The DiffableCs evidence for this child (lines 20–56) is fully verified, and the prior carry-over is byte-identical.
- **Required fix:** in `children/02000199/result.json` (`prior_work.reviewer` + established[4]), `claim.json` (claim text) and `notes.md:29`, change the reviewer to `independent-review-sub-batch-14` and the wording from "independently re-reviewed" to "independently reviewed" (`review_sub-batch-14.json`, 2026-12-12, base main 91983211 / queue rev 2124). Do not claim a rereview entry exists; alternatively, obtain a genuine rereview verdict entry for this child and cite that instead.

#### 02000396 — `<Timer>d__52`, PazuCore.AF.TimeLimit.TimeLimitDataManager (sub-batch 17, blocking U1)

- **What is wrong:** `result.json` cites `prior_work.reviewer = "independent-rereview-sub-batch-17"`, and `result.json` established[4], `claim.json` and `notes.md:29` all say the prior contract was "independently **re-reviewed**" as accept-partial. But `rereview_sub-batch-17.json` contains **no verdict entry for 02000396**. Its only mention is a prose precedent citation ("Same-sub-batch precedent: 02000396, accept-partial in THIS sub-batch, carries the identical status string with pending_candidate U1, and the same review accepted it as accept-partial"), which is not a verdict entry issued by the rereview. The accept-partial verdict exists only in the original `review_sub-batch-17.json`, issued by reviewer **`independent-review-sub-batch-17`**.
- **What is still true:** the verdict value (accept-partial) is correct, and blocking unknown U1 is attested in the carried `result.json` pending_candidate reason and in the original review entry, and is corroborated by the rereview's own prose. The DiffableCs evidence for this child (lines 224–260) is fully verified, and the prior carry-over is byte-identical.
- **Required fix:** in `children/02000396/result.json` (`prior_work.reviewer` + established[4]), `claim.json` (claim text) and `notes.md:29`, change the reviewer to `independent-review-sub-batch-17` and the wording from "independently re-reviewed" to "independently reviewed" (`review_sub-batch-17.json`, 2026-12-12, base main 91983211 / queue rev 2124). Do not claim a rereview verdict entry exists; alternatively, obtain a genuine rereview verdict entry for this child and cite that instead.

## What was verified (method)

Re-derived from raw sources, never trusting the builder's extraction:

1. **DiffableCs evidence** — every `.cs` file re-read from `scratch/evidence/`: machine class declaration found by regex; class end re-derived by brace matching; interfaces parsed from the declaration line; every quoted field matched verbatim inside the class range and checked for completeness (no unquoted field line in range); MoveNext stub line `private override bool MoveNext() { }` matched verbatim; `[IteratorStateMachine(typeof(<class>))]` matched verbatim with the declaring-method signature on the immediately following line; owner class/namespace verified and nesting confirmed by brace range. File sha256, size and git blob SHA recomputed for all 15 evidence files.
2. **Queue facts** — child id, title, state (pending), type_definition_index, type_token, owner, machine, kind, disposition and dependencies checked against `scratch/T026.json` for all 20 children.
3. **Claim scope** — all 20 `claim.json` texts read in full: none asserts any lifecycle, state, transition, yield, completion, error or cancel fact; each explicitly denies a lifecycle claim and keeps the child pending. No over-claim anywhere.
4. **Prior batch-04 carry-over** — sha256 + size recomputed for every file in `prior-batch-04/<cid>/` vs the source dirs in `avtrwolrdcraft-t026/batch-04/sub-batch-14|15|16|17/<cid>/`: all byte-identical, file lists identical, and the `prior_work.files` hashes in `result.json` match the carried files. (Note: carried `claim.json` uses the key `task`, not `child`.)
5. **Prior verdict citations** — checked against the rereview JSONs (entry existence, machine, verdict, reviewer, base, date) and the carried files for the blocking unknown. 8 of 10 check out fully:
   - 020001bb (sb14, U13), 02000272/02000274 (sb15, U5), 020002d9/020002da/0200036d/0200038c (sb16, U12/U12/U13/U13), 0200042e (sb17, U12) — rereview verdict entry exists with verdict accept-partial. (For sb15/sb16 the reviewer name is `independent-re-rereview-sub-batch-15/16`, which matches the rereview file's own reviewer field; for 0200036d the U13 is attested in the carried `result.json` unknowns list and the original review, while the rereview entry confirms the verdict without naming the U-number.)
   - 02000199 and 02000396 fail as documented above.
6. **Manifest** — children list re-derived from `T026.json` file order (first 20 of 96 pending among 449 STATE_MACHINE children) and matches exactly; base, counts and all 15 file entries verified; the T026 shard blob SHA was verified by recomputation from `scratch/T026.json`.

## Observations (not failures)

- `result.json` established[4] renders the queue scope's `type_token` as `<redacted>` in prose for all 20 children; the structured `type_token` field carries the real token and matches the queue in every case. Cosmetic and consistent; not a false fact.
- `notes.md` for the two accept-partial children repeats the wrong "re-review" wording (line 29 in each) and is part of the required fix.
- The batch-25 claim wording "independently re-reviewed" is correct for the other 8 prior children, whose rereview entries exist.

## Scope limits

- Main HEAD `ccad28e0` and manifest `index_blob_sha` could not be verified locally (no repo clone with that HEAD in this environment). The `.cs` git blob SHAs were verified by recomputation; the T026 shard blob SHA was verified by recomputation from `scratch/T026.json`.
- The prior disassembly contracts themselves (census/asm content) were not re-measured; only their verbatim carry-over and the citation of their verdicts were verified.
- No network or GitHub access was used; nothing was written outside `review/`.

## Files

- Full verdicts with per-check PASS/FAIL evidence: `review/review_batch-25.json`
- This note: `review/review_notes_batch-25.md`
