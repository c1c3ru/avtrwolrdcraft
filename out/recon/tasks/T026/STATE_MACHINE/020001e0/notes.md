# Notes — T026/STATE_MACHINE/020001e0 — <GetTexture2DAsync>d__22

Owner: `PazuCore.AndroidFileManager`. Type typedef 478, token `0x020001e0`.
MoveNext: vaddr `0x1c8d05c`, token `0x06000ead`, `method_definition_index` 3756,
`parameter_count` 0; window `0x1c8d05c..0x1c8dc14`, 3000 bytes (next metadata start,
capped=false). Base: main HEAD `91983211`, tasks.json rev 2124.

## What was measured (this run)

- Census (`out/recon/t026-flow-census/020001e0.json`, 163,416 bytes) and `.bin`
  (3,000 bytes) downloaded via the alternative route (raw.githubusercontent.com),
  SHA-256 and size verified against the spec BEFORE use.
- Owner `.cs` downloaded the same way (7,376 bytes, SHA verified).
- The `.bin` was disassembled independently with capstone 5.0.7 (Python, AArch64):
  `move-next.asm.txt` (750 linear instructions). Every address, call and edge below
  was RE-MEASURED from that disassembly, not copied from the census prose or from
  prior contracts.
- Cross-check: **739/739 addresses, 138/138 calls, 99/99 taken edges** match the
  census. 11 linear-only instructions (exception landing pads `0x1c8da6c`–`0x1c8da8c`
  + trailing stub `0x1c8dc00`/`0x1c8dc04`), 1 linear-only call (`0x1c8dc04`
  `BL 0x3f939f0`), 7 linear-only taken edges (the landing-pad branches).
- Dispatch is LINEAR `cmp` (no jump table): `cmp #2` → state 2 at `0x1c8d414`;
  `cmp #1` → state 1 at `0x1c8d2e0`; `cbnz` → `0x1c8d720` (return false);
  fall-through = state 0. Full contract (not a partial contract).

## Numbers (re-measured)

| measure | value |
|---|---|
| window | `0x1c8d05c..0x1c8dc14` (3000 bytes) |
| linear instructions | 750 |
| census-reachable instructions | 739 |
| linear-only instructions | 11 (9 landing-pad instructions, 7 `b`, + 2 trailing stub) |
| calls (census) | 138 (26 with `metadata_targets`) |
| taken edges (strict) | 99 |
| RET | 1 (`0x1c8d738`, epilogue) |
| BR | 0 |
| blr (indirect calls) | 6 (`0x1c8d488`, `0x1c8d4e0`, `0x1c8d6f0`, `0x1c8d9a4`, `0x1c8db20`, `0x1c8db80`) |
| lazy class-init `0x1b886e8` | 30 |
| write barriers `0x1b88694` | 23 |
| allocations `0x1b88970` | 5 |
| pre-call guards `0x1b8885c` | 4 |
| cast checks `0x1b88860` | 4 |
| array allocations `0x1b887cc` | 3 |
| null-failure sinks `0x1b88980` | 6 BL sites (24 cbz → `0x1c8dbc4`) |
| bounds-failure sinks `0x1b88988` | 3 BL sites (10 b.ls + 2 cbz → `0x1c8da28`) |
| cast-failure sinks `0x1b889a4` | 2 BL sites (2 cbz → `0x1c8da50`/`0x1c8da5c`) |

## States

- **State 0** (`0x1c8d20c`): state=-1; `CreateTexturePathFromName(owner, textureName)`
  → path; `Application.get_identifier` vs owner `_savingFilesAppsPackage` (+0x20)
  via `String.op_Equality` — `tbz w0,#0` → `0x1c8d4fc` (Android path) when NOT
  equal. Web path: `String.Concat` → `<uri>5__2` (+0x40); `GetTexture(uri)` →
  `<webRequest>5__3` (+0x48); `SendWebRequest`; Current = the operation; next
  state 1; return true.
- **State 1** (`0x1c8d2e0`): state=-1; `get_result` + `IsError` — `tbz` →
  `0x1c8d494` (success) when NOT an error. Error: 5-string array →
  `String.Concat` → `SystemLogError`; `onGetTextureAction(null)` via `blr`;
  `<uri>5__2`=null, `<webRequest>5__3`=null; return false. Success:
  `get_downloadHandler`; type check vs `[0x41ae000+0x400]` (`b.ne 0x1c8d5e0` on
  mismatch); `get_texture`; `onGetTextureAction(texture)` via `blr`; clear
  uri/webRequest; return false.
- **State 2** (`0x1c8d414`): state=-1; `<>8__1.androidTextureLoader.texture`
  vs null via `Object.op_Inequality` — `tbz` → `0x1c8d5e4` (error-log block)
  when the texture IS null. Ready: invoke the loader's stored
  `Action<Texture2D>` with the texture via `blr x8` (`0x1c8d488`); dict remove
  (`BL 0x28fb260`, `_loadingTexturesQueue` +0x38); `<>8__1`=null; return false.
- **Android path** (`0x1c8d4fc`): allocate `<>c__DisplayClass22_0` → `<>8__1`
  (+0x38); `Path.GetFileName(path)` → write back into `textureName` (+0x28);
  lookup helper `BL 0x28fb570` — `tbz` → `0x1c8d73c` (not found) when false.
  Found: `Delegate.Combine(loader.action, onGetTextureAction)` with cast
  checks; store back into `loader.action`; return false (combined callback
  delivers later) or clear the slot (Combine returned null) or the error-log
  block (cast failure). Not found: allocate `AndroidTextureLoader`; store
  `onGetTextureAction` into `loader.action`; insert helper `BL 0x28f9d64`;
  `AndroidJavaClass` + `AndroidJavaClass..ctor`; 2-slot args array; call helper
  `BL 0x2631728`; interface-dispatch stub; build `Func<Boolean>` (`BL 0x2b2b114`)
  + `UnityEngine.WaitUntil` (`BL 0x3cd1334`); Current = WaitUntil; next state 2;
  return true.
- **Error-log block** (`0x1c8d5e4`): 5-string array → `String.Concat` →
  `SystemLogError`; invoke a delegate from the loader's action chain with null
  via `blr`; dict remove + clear `<>8__1`; return false. NOTE: x22 holds the
  owner on the state-2 and type-mismatch entries but the `[0x41ae000+0x3e0]`
  static on the Combine entry, so the `[x22,#0x20]` array slot and the
  `[x22,#0x38]` dict-remove receiver differ by entry path (U2).
- **Other states** (incl. -1): return false, no effects.
- **Cleanup/exception region** (`0x1c8da68`–`0x1c8db24`, `0x1c8dbc8`–`0x1c8dc10`):
  landing pads `0x1c8da6c`–`0x1c8da8c` (linear-only) converge on `0x1c8da90` and
  `0x1c8db28`; runtime helpers `0x3f939e0`/`0x3f939f0`/`0x1b886fc`/`0x1b88dac`,
  interface dispatch via `blr x9` at `0x1c8db80`, `String.Concat` +
  `SystemLogError`, a flag byte set at `[[x20],#0x10]+0x28`; converges on the
  WaitUntil build at `0x1c8d9b8` (yield, state 2) or the return path. Exact
  per-path semantics unknown (U4/U6).
- **Epilogue** (`0x1c8d724`–`0x1c8d738`): restores `x20,x19,x22,x21,x24,x23`,
  `and w0,w8,#1`, `ldr x30,[sp],#0x40`, `ret`. Return value is `w8&1`.

## Provenance

| file | SHA-256 | bytes |
|---|---|---|
| census.json | `a434ccf991674b0e0839db3718f49efa9e7a760f1efe4f5045db3cb1987051bb` | 163,416 |
| census.bin | `5fcddc8b52c0d50b6ada9c6b257c4a6336d4883643f11b0c6a4758cea836abe6` | 3,000 |
| owner.cs | `f1b676c77a4d417134066e2f1d20584662a861fc3afb9593bdcbfdbb9fd9a922` | 7,376 |
| move-next.asm.txt | (see `_evidence.json`) | 20,880 |
| crosscheck.json | (see `_evidence.json`) | 25,062 |

## Owner .cs (verified lines)

- Class `<GetTexture2DAsync>d__22` lines 48–87; fields lines 50–57
  (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `textureName`
  +0x28, `onGetTextureAction` +0x30, `<>8__1` +0x38, `<uri>5__2` +0x40,
  `<webRequest>5__3` +0x48).
- Display class `<>c__DisplayClass22_0` lines 26–33 (`androidTextureLoader`
  +0x10 line 28, `<GetTexture2DAsync>b__0` line 32).
- `AndroidTextureLoader` lines 141–147 (`loader` +0x10, `texture` +0x18,
  `action` +0x20, `isLoaded` +0x28).
- Owner fields: `_savingFilesAppsPackage` +0x20 (line 157), `_folderPath` +0x28
  (line 158), `_loadingTexturesQueue` +0x38 (line 161,
  `Dictionary<String, AndroidTextureLoader>`), `_savingFilesQueue` +0x40
  (line 162).
- `get_Current` Length: 8 (lines 62, 68); ctor line 72; MoveNext line 74;
  get_Current lines 77, 80; Reset line 83; Dispose line 86.
- Factory `GetTexture2DAsync` lines 224–225 (public, params `textureName`,
  `onGetTextureAction`).

## Divergences

- **Census window vs .bin size**: the census inspection window is 3,000 bytes
  (`0x1c8d05c..0x1c8dc14`) and the `.bin` is exactly 3,000 bytes — consistent.
- **Linear-only instructions**: 11 instructions in the independent disassembly
  are outside the census reachable set (9 exception landing-pad instructions (7 `b`)
  `0x1c8da6c`–`0x1c8da8c` + trailing stub `0x1c8dc00`/`0x1c8dc04`). They are
  described from the linear disassembly in T10, not claimed as
  census-reachable. This is a property of the census (bounded flow, exception
  edges not recovered), not a measurement error.
- **`file_offset`**: the census method record for this child carries no `image`
  and no `file_offset`. `file_offset` `0x1c8905c` is derived as vaddr − 0x4000
  (delta pinned by this child's own census `metadata_targets`: CreateTexturePathFromName
  vaddr `0x1c882fc` → `file_offset` `0x1c842fc`; 26 entries, all delta 0x4000), with a
  `file_offset_derivation` object in `methods.move`.
- **Cross-confirmation for sibling child 1 (02000199)**: this census proves
  `0x3cd1334` = `UnityEngine.WaitUntil..ctor` (token `0x060007ec`, mdi 87108,
  pc 1) — the same callee used for the state-1 yield in child 1 (body A,
  `BL 0x3cd1334`), where it was only a cross-reference; the yield object there
  is a WaitUntil built from a `Func<Boolean>` delegate via `BL 0x2b2b114`, the
  same helper pair as here at `0x1c8d9f8`/`0x1c8da04`.

## Unknowns (11)

- **U1** — failure-sink helper semantics (`0x1b88980` null, `0x1b88988` bounds,
  `0x1b889a4` cast, `0x1b8884c` trailing stub, `0x1b88d1c`): whether they throw,
  return or never return is NOT established.
- **U2** — static identities (GOT slots, flag bytes) and the x22-dependent
  `[x22,#0x20]`/`[x22,#0x38]` in the error-log block (owner vs
  `[0x41ae000+0x3e0]` static by entry path).
- **U3** — Unity scheduler semantics of yielding the SendWebRequest operation
  and the WaitUntil (resumption, pause/timescale, host destruction,
  StopCoroutine dispatch).
- **U4** — bodies of the managed callees and the unidentified helpers
  (dictionary helpers, Java-call helper, delegate helper, cleanup-region
  helpers).
- **U5** — full exception regions and complete method bodies (only MoveNext
  was measured, inside its window).
- **U6** — runtime-helper internals (lazy init, write barrier, guards, cast
  checks, allocators, delegate construction, cleanup helpers).
- **U7** — Dispose effect, StopCoroutine, host destruction, cancellation
  dispatch. Dispose CANNOT be claimed to be a single RET here — it was NOT
  measured.
- **U8** — factory, .ctor, Dispose, get_Current, Reset beyond the .cs stubs;
  the coroutine's StartCoroutine call site.
- **U9** — conditional-dependency unknown: T024/T025 pending/partial (T022/T023
  not examined); the final lifecycle certification of this machine depends on
  them; the delimited work does NOT wait for their completion.
- **U10** — string/static meanings on the error paths, the uri construction,
  the Java-call statics and the dictionary statics.
- **U11** — global async/event/coroutine coverage (this contract covers exactly
  one machine).

## Status

Full contract (no jump table, linear `cmp` dispatch). `semantic_completion`
false. Child ready for independent review; the final lifecycle certification
depends on T024/T025 (U9).
