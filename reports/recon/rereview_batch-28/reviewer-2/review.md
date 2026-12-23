# T026 — Lote 28, grupo D: RE-REVISÃO dos fix-ups do revisor 2

**Re-revisor:** re-revisor dos fix-ups do revisor 2 (independente do executor e do revisor 2).
**Data:** 2026-12-23. **Base:** main índice rev 2425, T026 vivo rev 2289–2425, SHA `54c246614c2f…`.
**Escopo:** somente os fix-ups D-GD-1 (moderado) e D-GD-2 (menor) nos 5 filhos do grupo D.
Nenhuma escrita no GitHub; nada escrito fora de `review-rereview/reviewer-2/` e dos
arquivos de trabalho já alterados pelo executor.

**Método:** re-derivação independente a partir dos arquivos em disco — nunca a partir do
relatório do executor. Li `review/review.md` (revisão 2) na íntegra antes de julgar;
extraí `reason`/`checks` de `batch-20-24/review/review_batch-22.json` e
`review_batch-23.json` e conferi os SHAs eu mesmo por `sha256sum` (nunca no clone
`~/workspace/avtrwolrdcraft`, que não foi lido nem tocado). Script desta re-revisão:
`rereview_checks.py` (saída bruta em `rereview_checks.json`); por filho:
`review-<id>.json`.

## SHAs medidos por mim (antes de citar qualquer arquivo)

| Arquivo | SHA-256 | Bytes |
|---|---|---|
| `review_batch-22.json` | `e24cc2df709485ff2e086cafab19f923bb9a76bd621d0e3feadbf5aa1743cc30` | 49.089 |
| `review_batch-23.json` | `f255bc992a69f4948a7477f454c0fa67340f525475e4c68464dd9f478ab6ef95` | 23.532 |
| `review_batch-22_mechanical.json` | `764f2770fb290878ae8d8ce4cb9fdc13c947d1b56aee23beb81dd03c5a6f901d` | 143.429 |
| `review_batch-22_mechanical2.json` | `d4d265983e73066d855edc263faa2ba4168b8efe8431128103bdbf128f99a8ad` | 134.648 |
| `review_notes_batch-22.md` | `594b1673132d946e2657b9af2d5105991d68fd44b3ad18932a67d09216084350` | 29.627 |
| `rereview_batch-22-24-cosmetic.json` | `515edc62925a4797a00c11e34667f6392ff395255d3949e9645acbcbc66e446f` | 14.596 |

Todos idênticos aos afirmados pelo executor — mas medidos aqui, não aceitos dele.

## Veredictos finais adjudicados (julgados, não confirmados por inércia)

| Filho | Revisão 2 | Final | Checks P/F | Fundamento |
|---|---|---|---|---|
| 020013ee | accept-partial | **accept-partial** | 33/0 | 0x28fb570 segue sem caracterização (3x BLR x9 virtual dispatch); U1–U9, scheduler U6 |
| 020013ef | accept-partial | **accept-partial** | 29/0 | 3 residuais sem caracterização (0x23ed5cc, 0x23f7a38, 0x23fead8); U1–U8, scheduler U3 |
| 020013f0 | accept-partial | **accept-partial** | 40/0 | Residual 9 → 8 efetivos (0x29bc288 resolvido); 8 seguem sem caracterização; U1–U8, scheduler U3 |
| 020013f1 | accept-partial | **accept-partial** | 28/0 | 2 residuais sem caracterização (0x23ed7e0, 0x23f7e60); U1–U8, scheduler U3 |
| 020013f4 | accept-partial | **accept-partial** | 28/0 | 2 residuais sem caracterização (0x24d0344, 0x24d12c4); U1–U8, scheduler U3 |

**Total: 158 PASS / 0 FAIL. Nenhum filho vira `done`** — `status`/`claim_status`
`pending_candidate` nos 5, confirmado campo a campo.

### Por que não há elevação (adjudicação, não inércia)

No lote 27, fix-ups de registro levaram a elevações porque o defeito de registro era o
único obstáculo ao `accept`. Aqui não é o caso: o próprio revisor 2 adjudicou
"Partial mantido" com fundamento **substantivo** — alvos sem caracterização em nenhum
registro — e afirmou que o defeito de registro "NÃO muda nenhum veredito". Os fix-ups
D-GD-1/D-GD-2 são, por desenho, só de registro e não tocam a substância; elevar
exigiria caracterizar os residuais, o que ninguém fez neste lote. Verifiquei a
substância onde ela toca a adjudicação:

- **f0:** re-medição própria no `calls[]` deste run — os 9 residuais da revisão estão
  presentes (9/9); 0x29bc288 = `ret_first_stub` (resolvido) e os outros 8 =
  `real_method_prologue_unresolved`. O residual efetivo cai de 9 para 8, mas 8 > 0:
  o `partial` se mantém. A citação `D-review-8bl` é substring verbatim do
  `divergences_workers_missed` do `review_batch-23.json` (conferido byte a byte).
- **ee:** `verdict_checks_verbatim` == `checks` da revisão (igualdade exata de dict);
  `reviewer_agrees_with_adjudication: true`; a nota de caracterização em `notes.md`
  contém `checks.unresolved_targets` verbatim; o mislabel está registrado com rótulo
  da revisão vs. rótulo real (`<TestBuildingByLevelTypeAsync_Internal>d__14` /
  RTALevelsTester), sem corrigir o arquivo de revisão.
- **ef/f1/f4:** residuais conferidos um a um contra o `reason` verbatim da revisão
  (ef 3, f1 2, f4 2 — todos presentes em `notes.md` e no `reason`).

Bloqueadores estruturais seguem abertos nos 5 (scheduler desconhecido; U1–U8/U1–U9;
`metadata_methods.jsonl` ausente — o bloqueador dominante). Elevar qualquer um dos 5
seria afirmar caracterização que não existe.

## O que foi verificado (re-medição, por filho)

1. `prior_work.reviewer` = `independent-review-batch-22` (ee) / `-batch-23` (demais);
   `review_file` correto; `review_files_sha256` == SHAs medidos por mim (ee: 5 arquivos
   do pacote batch-22; demais: só o principal do batch-23).
2. `verdict: partial`, `worker_verdict: partial` inalterados; `verdict_reason_verbatim`
   == `reason` da revisão, **comparado byte a byte** (string exata, não substring).
3. **Incidente do executor re-verificado:** a primeira versão do script sobrescreveu
   `verdict_reason_verbatim` com o reason do prévio; o reparo foi conferido por mim
   de duas formas independentes — (a) o valor atual == reason da revisão; (b)
   `prior_verdict_reason_verbatim` == exatamente a linha removida pelo diff do executor
   (extraída do diff e comparada) nos 5 filhos. **Reparo confirmado, incidente fechado.**
   O reason antigo está preservado (ee 780, ef 449, f0 457, f1 457, f4 501 caracteres).
4. `notes.md`: linha errada substituída pela citação da revisão + reason verbatim +
   residuais; ee com mislabel e nota 0x23f7824/0x23fe8c4; f0 com `D-review-0x29bc288`
   e `D-review-8bl`.
5. `claim.json`: `"proposed_verdict": "accept-partial"` presente; nenhum outro campo
   alterado (diff do claim tem exatamente 1 linha adicionada por filho).
6. Varredura independente: **zero ocorrências de "NOT YET DONE"** (case-insensitive) nos
   3 arquivos de trabalho dos 5 filhos; a afirmação sobrevive só nos pacotes prévios
   verbatim — ee: `prior-batch-22/result.json` (1) e `prior-batch-22/gen_result.py` (1);
   ef/f0/f1/f4: `prior-batch-23/result.json` (1 cada).
7. Campo a campo: os diffs do executor **reverse-aplicam limpos com `patch -R`** sobre
   cópias dos arquivos atuais (15/15) — prova que nada além dos diffs mudou nos 3
   arquivos por filho; só `claim.json`, `notes.md` e `result.json` têm mtime de 12:54–12:55
   (`_evidence.json`/`verify.json` intocados, 08:47). `status` segue `pending_candidate`
   em todos; nenhuma contagem, endereço ou veredito alterado.
8. Pacotes prévios byte-idênticos aos hashes registrados em `prior_work.files` (todos os
   arquivos de `prior-batch-22/23` e `prior-batch-22/23-fresh22/23` conferidos por SHA+bytes).
9. Literal rejeitado `0x2d52630` ausente nos 3 arquivos novos dos 5 filhos.

## Defeitos restantes

- **Nos fix-ups: nenhum.** 158/158 checks PASS; D-GD-1 e D-GD-2 completos nos 5 filhos.
- **Defeito do relatório do executor (não dos arquivos):** `fixups/reviewer-2/RELATORIO.md`
  termina truncado no meio de uma frase (linha 101 contém literalmente
  `...[truncated 2982 chars]`); a seção "Conferência mecânica extra (f0)" está
  incompleta no arquivo. Nada depende desse texto — re-medi a afirmação mecânica
  eu mesmo (9/9 residuais no `calls[]`, 8 + 1) — mas o relatório do executor não deve
  ser citado como evidência nessa parte.
- **Substância pendente (motivo do accept-partial, não defeito do fix-up):** residuais
  sem caracterização (ee 1 alvo + 2 por shape family; ef 3; f0 8 efetivos; f1 2; f4 2),
  bloqueadores U1–U8/U1–U9 abertos, scheduler desconhecido, `metadata_methods.jsonl`
  ausente. Caracterizá-los é trabalho de lote futuro, não deste fix-up.

## Próximo passo

Fix-ups completos e re-revisados. A proposta de fila pode ser montada com os 5 filhos
em `accept-partial` / `pending_candidate` — nenhum vira `done`.
