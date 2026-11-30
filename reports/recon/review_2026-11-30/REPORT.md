# Independent review 2026-11-30 (agente-revisor-independente)

Verdicts: 76 accept (T020/CLASS), 1 reject (T025/METHOD/5fe1bb4a25183678). All 77 covered. See verdicts.json.

## T020/CLASS (76 = 74 mb_stream_extract classes + 2 Inventory*BuildData)
Reproduced by me:
- Evidence sha256 for all 77 tasks match disk (0 failures).
- mb_stream_extract rerun on 1.230: 74/74 classes ok; per-class instance count and (path_id,file) list identical to recount.json (0 differences).
- Ablation on all 74 (not just 6): --no-fix-vectors -> 7 classes ok; --no-fix-registry -> 63 ok; per-class ok/total and depends_on (63 vector, 7 registry, 4 both) identical to class-contract.json and t020_attribution.json.
- Code read: root_cause text matches drop_registry/dedupe_registry/read_with_ref_types and fix_mislabeled_vectors.
- Reconciliation: old_total_ok_plus_err recomputed from out/mb/_stats.json == claimed for all 74; declared err == stats err; exact_match flag correct (61 exact, 13 not exact).
- Extra check beyond the brief: I reran the extractor on the OLD build (x/data/.../datapack.unity3d, x/base data.unity3d, out/recon/il2cpp b63661fa). All 74 decode and ok == old ok+err+bad exactly for every class. So the 13 divergences (e.g. LevelItemConditionsResolver 6 vs 24, LevelStaticConditionsResolver 2 vs 18, SkeletonAnimation 1963 vs 2005) are real build differences, not an old undercount. The evidence correctly leaves them as unknown and does not claim "new content" (the note says it does not know).
- Build disclosure: every class-contract build_note and result summary names both libil2cpp hashes (7635d66d vs b63661fa). OK.
- The 2 Inventory tasks (old-build evidence): reproduced on old build: 1 and 2 instances, same path_ids (217; 721792/721793); --no-fix-vectors on old build yields original err 1/2 with "EOFError: read_str out of bounds".
Weaknesses (non-blocking): check_read=True only proves byte consumption, not field meaning (authors say so; every result lists "Significado dos campos nao validado"); SerializeReference types read with trees from the same IL2CPP (no independent reference); for the 13 divergent classes the originally failing objects are not distinguished from the extra instances; Inventory tasks do not state the build hash and their path_ids differ in 1.230 (SkinsBuildData 740343/740344); I did not check their semantic claims (224 packs, store bundles). unknown_ids is empty in tasks.json for all tasks although unknowns are listed in result.json.

## T025/METHOD/5fe1bb4a25183678 -> REJECT
Verified: window sha256 matches home_play.bin and libil2cpp b63661fa; recon_disasm gives 145 instructions; recon_body_bounds 0x2057fa8: 580 bytes all decode, 145/145 reachable, 21 calls; my manual trace of the asm matches the contract's candidate flow; pending-key literal read from metadata.
Why reject: acceptance says unresolved relevant body/indirect paths prevent semantic completion. The blr x8 at 0x2058174 is unresolved: the interface class slot (0x41c7a98) and the singleton field slot (0x41aeea8) are both in the 6,390-entry unreadable usage block, so IDictionary.get_Item and the DeepLinkManager receiver are inferred (the contract does label them static candidates, which is honest). Body extent is window-only (no exception regions), absent-key behaviour undecoded, 6 open unknowns, no runtime validation, result.json itself says partial/semantic_completion=false. Keep as partial.
Not verified: callee semantics, the 149-entry map, device behaviour, every verified_calls token.

## Not done / confidence
No device, no adb, no git/queue changes. Confidence: high (about 95%) in the 76 accepts as decoding-reconciliation evidence (reproduced independently, incl. old build); high in the T025 reject. Artifacts: rerun/, abl_novectors/, abl_noregistry/, old_build_rerun/, inv_*/, recount_check.json, ablation_check.json (all under out/recon/review_2026-11-30/).
