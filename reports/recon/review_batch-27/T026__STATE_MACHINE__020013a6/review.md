# Revisão independente — T026/STATE_MACHINE/020013a6

**Máquina:** `<DragCharacterToClosestDropArea>d__28` — `PWC.QA.Autoplay.QAAutoPlayLevel`
**Evidência DiffableCs:** `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
**Pacote prévio:** `prior-batch-20/020013a6/` (copiado verbatim)
**Base:** índice rev 2405, fragmento T026 rev 2339, SHA `5b01cfee3a2f…`
**Revisor:** revisor independente 2 (lote 27, grupos C/D) — re-derivação mecânica a partir dos arquivos em disco, sem GitHub.

## Veredito: **accept-partial**

evidence anchored, claim pending_candidate sustained, with 4 documented defect(s) / 4 failed check(s) — see defects

O claim máximo neste lote é `pending_candidate`; nenhum filho vira `done`.

## Checks mecânicos: 53 PASS / 4 FAIL / 12 INFO

Re-derivados com scripts próprios a partir de `evidence/*.cs` e dos pacotes prévios: linhas de declaração/fechamento da classe, campos com offsets, interfaces, link `[IteratorStateMachine]` ao método declarante, stub vazio de MoveNext, blob SHA + SHA-256 + tamanho do DiffableCs, identidade byte a byte do pacote prévio (hash arquivo a arquivo), citação verbatim do veredito prévio, unicidade semântica dos ids U<n>, consistência claim ↔ result ↔ notes, hex em prosa (só valores medidos ou copiados verbatim do pacote prévio), contagem strict taken vs RET, e flags de `file_offset`.

### FAILs

- **removals_listed**: prior unknowns removed from blocking set: ['U1', 'U2', 'U6']; excluded section lists: []
- **removal_U1_justified**: prior U1: 'Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this' | notes justification: ''
- **removal_U2_justified**: prior U2: 'All lifecycle behavior: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callba' | notes justification: ''
- **removal_U6_justified**: prior U6: 'Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure c' | notes justification: ''

## Defeitos

- **[low] scheduler_unknown field missing** — The scheduler/driver unknown (U3) IS in blocking_unknowns[] (substance of the lot-26 rule holds), but claim.json has no scheduler_unknown field naming it, unlike the worker-3 packages. Fix-up: set scheduler_unknown to U3.
- **[medium] blocking set narrowed without justification (U1)** — Prior unknown U1 — 'Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.' — was dropped from blocking_unknowns[] with no justification anywhere in notes.md/result.json/claim.json. The blocking list is presented as 'verbatim from the prior result.json' but is a silent subset of the prior unknowns.
- **[medium] blocking set narrowed without justification (U2)** — Prior unknown U2 — 'All lifecycle behavior: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects; the inspection window is a bound, not' — was dropped from blocking_unknowns[] with no justification anywhere in notes.md/result.json/claim.json. The blocking list is presented as 'verbatim from the prior result.json' but is a silent subset of the prior unknowns.
- **[medium] blocking set narrowed without justification (U6)** — Prior unknown U6 — 'Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.' — was dropped from blocking_unknowns[] with no justification anywhere in notes.md/result.json/claim.json. The blocking list is presented as 'verbatim from the prior result.json' but is a silent subset of the prior unknowns.

## Fix-ups prescritos (antes da proposta)

- Set scheduler_unknown to U3 in claim.json (and result.json prior_work) — the scheduler/driver unknown is already in blocking_unknowns[]; only the explicit label is missing.
- Restore U1 to blocking_unknowns[] in claim.json, result.json prior_work.blocking_unknowns and notes.md (blocking bullets + status line), OR write an explicit, evidence-grounded justification for dropping it in notes.md under 'Excluded from blocking_unknowns[]'. The global-coverage id may use the same justification worker 3 used for U9; the dependency/lifecycle/QA-boundary ids have no such justification on file.
- Restore U2 to blocking_unknowns[] in claim.json, result.json prior_work.blocking_unknowns and notes.md (blocking bullets + status line), OR write an explicit, evidence-grounded justification for dropping it in notes.md under 'Excluded from blocking_unknowns[]'. The global-coverage id may use the same justification worker 3 used for U9; the dependency/lifecycle/QA-boundary ids have no such justification on file.
- Restore U6 to blocking_unknowns[] in claim.json, result.json prior_work.blocking_unknowns and notes.md (blocking bullets + status line), OR write an explicit, evidence-grounded justification for dropping it in notes.md under 'Excluded from blocking_unknowns[]'. The global-coverage id may use the same justification worker 3 used for U9; the dependency/lifecycle/QA-boundary ids have no such justification on file.

## Pontos verificados

- Defeito central: U1 (dependências T022–T025), U2 (todo o comportamento de lifecycle) e U6 (cobertura global) foram retirados do blocking set sem nenhuma justificativa nos arquivos — a seção se apresenta como 'verbatim from the prior result.json', mas é um subconjunto silencioso. O trabalhador 3 manteve os equivalentes como bloqueadores nos 5 filhos do grupo C. O scheduler (U3, Entry/driver) está no blocking set em substância, mas o campo scheduler_unknown não existe no claim.json.
- Scheduler unknown (U3) consta como bloqueador, não como detalhe (regra do lote 26).
- Discrepância da fila viva **confirmada (lida, não corrigida aqui)**: o registro vivo segue com `attempts=[]` e `review=null` embora exista trabalho prévio executado nos lotes 20/21 — o trabalho prévio existe de fato em disco (pacote copiado e verificado por hash).

## Método

Script de verificação em `review/_verify.py` (checks brutos em `_checks_raw.json` neste diretório). Nada foi escrito no GitHub; nada foi executado do repo; nenhum clone.
