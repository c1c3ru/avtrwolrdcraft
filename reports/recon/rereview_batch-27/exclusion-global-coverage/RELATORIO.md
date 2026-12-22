# Exclusão adjudicada — ids de cobertura global, grupo D, lote 27 (T026)

**Data:** 2026-12-22. **Autorização:** Cícero, 2026-12-22 10:52.
**Adjudicação:** re-revisão do revisor 2 (`review-rereview/reviewer-2/README.md` e
`<filho>.review.json`, campo `global_coverage_adjudication`; 158 checks PASS, 0 FAIL).
**Escopo:** somente os 5 filhos do grupo D em `children/`; nenhuma escrita no GitHub;
grupo C e demais filhos intactos (sha256 verificados).
**Ferramenta:** `apply_exclusion_global_coverage.py` (neste diretório).
**Verificação independente:** `verify_exclusion.py` — **136 checks PASS, 0 FAIL**.
**Pré-exclusão:** `pre-exclusion/` (15 arquivos). **Diffs pós-aplicação:** `diffs/` (15 arquivos, 438 linhas no total).

## Mecanismo

Exatamente o do trabalhador 3 no grupo C (`notes.md`, seção
"Excluded from `blocking_unknowns[]` (not blockers of this child)").
Justificativa verbatim do trabalhador 3 para U9, aplicada aos 5 ids:
**"global-coverage scope statement, not a blocker of this child"**.

Em `claim.json`/`result.json` não existe seção de exclusão no grupo C — a exclusão
se registra pela remoção do id das listas de bloqueio (precedente verificado:
`prior-batch-20/02001388/result.json` tem U1–U9; o `result.json` atual do grupo C
traz `prior_work.blocking_unknowns[]` = U1–U8, sem o U9 excluído). Por isso aqui
também se removeu o id de `result.json prior_work.blocking_unknowns[]`.

## Por filho

| Filho | Excluído | Blocking pós-exclusão | scheduler_unknown |
|---|---|---|---|
| 020013a6 — `<DragCharacterToClosestDropArea>d__28` | U6 | U1, U2, U3, U4, U5 | U3 (inalterado) |
| 020013a7 — `<DragCharacterToClosestRestArea>d__17` | U6 | U1, U2, U3, U4, U5 | U3 (inalterado) |
| 020013aa — `<DragLevelItemTo>d__47` | U7 | U1, U2, U3, U4, U5, U6 | U3 (inalterado) |
| 020013ad — `<DragRandomCharacterFromPhone>d__13` | U8 | U1, U2, U3, U4, U5, U6, U7 | U4 (inalterado) |
| 020013af — `<DragVisibleLevelItemsToRandomConsumers>d__24` | U7 | U1, U2, U3, U4, U5, U6 | U4 (inalterado) |

Textos prévios verbatim dos ids excluídos (todos "Global async/event/coroutine
coverage — …", conferidos contra `prior-batch-20/` e `prior-batch-21/`):
- a6/a7 U6: "Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates."
- aa U7 / ad U8: "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates."
- af U7: "Global async/event/coroutine coverage — no claim about the other T026 children, the 458 events or the 1147 closure candidates."

## O que mudou em cada arquivo (por filho)

- **claim.json:** prosa do claim (lista), `status` (lista), `blocking_unknowns[]`
  (remove o id), `blocking_unknowns_detail` (remove a entrada do id).
- **result.json:** `blocking_unknowns[]`, `prior_work.blocking_unknowns[]`
  (remove o id nos dois), `claim_status` (lista), prosa em `established` (lista).
- **notes.md:** bullet do id removido de "Blocking unknowns"; linha de status
  atualizada; seção "Excluded from `blocking_unknowns[]`" acrescentada no mesmo
  formato do grupo C (bullet, em branco, header, em branco, bullet, em branco,
  "## Status in this package"); e uma linha documentando a exclusão logo após
  a linha do fix-up do revisor 2 (ver abaixo).

## Verificação (nos arquivos aplicados, `verify_exclusion.py`, 136 checks)

- JSON válido nos 10 arquivos; round-trip `json.load`/`dumps(indent=1)` + newline
  reproduz os bytes originais (formatação preservada).
- Em cada filho: claim ↔ result ↔ notes com o mesmo set pós-exclusão em todas
  as listas (claim, status, detail, result, prior_work, established, bullets,
  linha de status); nenhuma ocorrência da lista antiga nos 15 arquivos.
- Id excluído ausente de todo `blocking_unknowns[]` e de `detail`; presente 1x
  na seção "Excluded from `blocking_unknowns[]`" com a justificativa verbatim.
- `scheduler_unknown` inalterado em todos (U3/U3/U3/U4/U4).
- Detail restante byte-idêntico ao prévio verbatim (5/5, 5/5, 6/6, 7/7, 6/6).
- Diff pré-exclusão × pós-exclusão confinado aos campos citados: demais campos
  JSON idênticos; em notes.md, removidas só 2 linhas (bullet do id + status
  antigo) e adicionadas só as linhas da exclusão + status novo.
- Nenhum filho vira `done`: status segue `pending_candidate (lista)`.
- Demais 15 filhos intactos (sha256 conferidos contra `pre-exclusion/sha256-before.txt`).

## Linha extra em notes.md (além da "uma linha por filho")

A linha do fix-up do revisor 2 em notes.md diz "…nenhum id excluído" — verdadeira
para aquela etapa, mas desatualizada como estado corrente após esta exclusão.
Acrescentei, logo após ela, uma linha documentando a exclusão:
"Exclusão adjudicada (lote 27, 2026-12-22): U6 excluído de blocking_unknowns[] —
global-coverage scope statement, not a blocker of this child (adjudicação da
re-revisão do revisor 2; precedente: U9 no grupo C, trabalhador 3)."
A linha histórica do fix-up foi preservada intacta. Se o pai preferir notes.md
com estritamente a seção Excluded, basta remover essa linha (os diffs a isolam).

## Divergência encontrada — contagem de ids restaurados (para o pai)

O README da re-revisão e a tarefa dizem "17 ids restaurados" e "os outros 12 ids
restaurados permanecem bloqueadores". **Os arquivos dizem outra coisa, verificado
diretamente em `fixups/reviewer-2/pre-fix/*.claim.json` × `children/*/claim.json`:**
restaurados = 3 + 3 + 4 + 4 + 4 = **18** (a6 U1,U2,U6; a7 U1,U2,U6; aa U4,U5,U6,U7;
ad U5,U6,U7,U8; af U1,U3,U6,U7). Excluídos os 5 de cobertura global, **restam 13
ids restaurados como bloqueadores** (a6 U1,U2; a7 U1,U2; aa U4,U5,U6; ad U5,U6,U7;
af U1,U3,U6) — não 12. A exclusão aplicada está correta por filho (os 5 ids e os
sets finais conferem com a adjudicação); só a contagem agregada "17/12" do README
e da tarefa está errada em 1. A montagem da proposta deve usar **13**, não 12.

## Arquivos deste trabalho

- `apply_exclusion_global_coverage.py` — aplicação (com asserts por campo).
- `verify_exclusion.py` — verificação independente (136 checks; saída 0).
- `pre-exclusion/` — cópias pré-exclusão dos 15 arquivos + `sha256-before.txt`
  (hashes dos 60 arquivos de `children/` antes da tarefa).
- `diffs/` — diffs unificados pré-exclusão × aplicado (15 arquivos).
- Este `RELATORIO.md`.
