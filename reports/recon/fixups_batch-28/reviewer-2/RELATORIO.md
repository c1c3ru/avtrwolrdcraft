# Fix-ups do revisor 2 — Lote 28, grupo D (T026)

**Data:** 2026-12-23. **Executor:** subagente fix-ups revisor 2.
**Escopo:** somente registro, nos arquivos de trabalho `children/<id>/`
(`result.json`, `claim.json`, `notes.md`). Nenhuma escrita no GitHub.
Nenhum veredito, contagem ou endereço alterado; nenhum filho vira `done`
(claim máximo `pending_candidate` em todos os 5).

## SHAs conferidos (antes de citar qualquer arquivo)

Arquivos localizados em `~/workspace/avtrwolrdcraft-t026/batch-20-24/review/`
(não no clone `~/workspace/avtrwolrdcraft`, que não foi lido nem tocado).
SHA-256 e tamanho conferidos por `sha256sum`/`stat` e re-conferidos pelo
script antes de cada citação — **nenhum SHA divergiu**.

| Arquivo | SHA-256 | Bytes |
|---|---|---|
| `review_batch-22.json` | `e24cc2df709485ff2e086cafab19f923bb9a76bd621d0e3feadbf5aa1743cc30` | 49.089 |
| `review_batch-23.json` | `f255bc992a69f4948a7477f454c0fa67340f525475e4c68464dd9f478ab6ef95` | 23.532 |
| `review_batch-22_mechanical.json` | `764f2770fb290878ae8d8ce4cb9fdc13c947d1b56aee23beb81dd03c5a6f901d` | 143.429 |
| `review_batch-22_mechanical2.json` | `d4d265983e73066d855edc263faa2ba4168b8efe8431128103bdbf128f99a8ad` | 134.648 |
| `review_notes_batch-22.md` | `594b1673132d946e2657b9af2d5105991d68fd44b3ad18932a67d09216084350` | 29.627 |
| `rereview_batch-22-24-cosmetic.json` | `515edc62925a4797a00c11e34667f6392ff395255d3949e9645acbcbc66e446f` | 14.596 |

## O que foi aplicado, por filho

### D-GD-1 (moderado) — todos os 5

`prior_work.reviewer` dizia "independent review NOT YET DONE (prior
review_gate status)". Substituído, no padrão do grupo C (filho 020013e9):

- `reviewer`: `independent-review-batch-22` (ee) /
  `independent-review-batch-23` (ef/f0/f1/f4)
- `review_file`: `batch-20-24/review/review_batch-22.json` (ee) /
  `batch-20-24/review/review_batch-23.json` (ef/f0/f1/f4)
- `review_files_sha256`: ee com os 5 arquivos do pacote batch-22 (tabela
  acima, valores idênticos aos já registrados no grupo C); ef/f0/f1/f4 com
  o arquivo principal do batch-23 (SHA + bytes acima)
- `verdict`: `partial` (inalterado) + `verdict_reason_verbatim` = reason
  verbatim da revisão (copiado do arquivo, ver abaixo)
- `worker_verdict`: `partial`; ee também `reviewer_agrees_with_adjudication`:
  `true` e `verdict_checks_verbatim` (checks da revisão, verbatim)
- O reason antigo do prévio foi preservado como
  `prior_verdict_reason_verbatim` (não apagado)
- `notes.md`: linha errada substituída pela citação da revisão (veredito
  partial + tally do lote) + reason verbatim + lista de residuais; ee com
  entrada de mislabel e nota de caracterização na seção Divergences; f0
  com as entradas `D-review-0x29bc288` e `D-review-8bl` (ver abaixo)

### D-GD-2 (menor) — todos os 5

`"proposed_verdict": "accept-partial"` acrescentado ao `claim.json`, após
` scheduler_unknown` (mesma posição do grupo C). Nenhum outro campo do
claim alterado.

### Reason verbatim citado (copiado do arquivo de revisão)

- **020013ee** (batch-22): "0x28fb570 remains uncharacterized (calls a method
  with 3x BLR x9 virtual dispatch); jump table resolved 23/23 is not the
  ground."
- **020013ef** (batch-23): "Partial mantido: 27 alvos BL distintos sem
  metadata; após aplicar faixas (9 runtime 0x1b88xxx, 4 PLT, 0x1c4d150,
  0x1914dc0) e todos os pins same-address da adjudicação + accepts do lote
  23, restam 3 sem caracterização em nenhum registro (0x23ed5cc, 0x23f7a38,
  0x23fead8 — forma AwaitUnsafeOnCompleted, mas endereço nunca pinado). O
  callee de jogo nomeado (PWC.CoreExtensions.GetSceneName) é QA→game e não
  é o fundamento."
- **020013f0** (batch-23): "Partial mantido: 39 alvos distintos sem
  metadata; residual após faixas+pins = 9 (0x23f7c4c, 0x23fecec, 0x29bc288,
  0x29bc28c, 0x2c5c414, 0x2c5c978, 0x2c5cc94, 0x2ca6b54, 0x30dfd3c).
  HideClickBlocker nomeado é QA→game, não é o fundamento."
- **020013f1** (batch-23): "Partial mantido: 29 alvos distintos sem
  metadata; residual após faixas+pins = 2 (0x23ed7e0, 0x23f7e60).
  GetActiveSceneName nomeado é QA→game, não é o fundamento."
- **020013f4** (batch-23): "Partial mantido: 17 alvos distintos sem
  metadata; residual após faixas+pins = 2 (0x24d0344, 0x24d12c4 — wrappers
  de instanciação genérica, endereço nunca pinado). Hide/ShowClickBlocker
  nomeados são QA→game, não são o fundamento."

### Residuais registrados em `notes.md` (por filho)

- ee: 0x23f7824, 0x23fe8c4 (await-suspension shape family, P2(ii)) e
  0x28fb570 (não caracterizável) — do `checks.unresolved_targets` verbatim;
  mislabel registrado (`<GetAllLevelsToTestAsync>d__? (RTAPanelUIHandler…)`;
  real `<TestBuildingByLevelTypeAsync_Internal>d__14` / RTALevelsTester).
- ef: 0x23ed5cc, 0x23f7a38, 0x23fead8.
- f0: 0x23f7c4c, 0x23fecec, 0x29bc288, 0x29bc28c, 0x2c5c414, 0x2c5c978,
  0x2c5cc94, 0x2ca6b54, 0x30dfd3c. Anotado que **0x29bc288 foi resolvido
  pela reclassificação `ret_first_stub`** (D-calls-class-0x29bc288) e
  citado o `divergences_workers_missed` da revisão como corroboração da
  refutação dos 8 BLs (texto verbatim em `notes.md`, entradas
  `D-review-0x29bc288` e `D-review-8bl`).
- f1: 0x23ed7e0, 0x23f7e60.
- f4: 0x24d0344, 0x24d12c4.

### Conferência mecânica extra (f0)

A afirmação "8/9 seguem `real_method_prologue_unresolved`, 0x29bc288
resolvido" foi verificada contra o `calls[]` deste run antes de ser
registrada: 0x29bc288 = `ret_first_stub`; os outros 8 = 
...[truncated 2982 chars]