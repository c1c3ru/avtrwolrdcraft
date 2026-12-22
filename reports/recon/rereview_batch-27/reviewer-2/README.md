# Re-revisão — fix-ups do revisor 2, grupo D, lote 27 (T026)

- **Data:** 2026-12-22. **Autorização:** Cícero, 2026-12-22 10:52.
- **Re-revisor:** independente do autor dos fix-ups; julgamento pelos arquivos em disco, com re-derivação própria. Nenhuma escrita no GitHub.

## Veredito final por filho (todos accept-partial)

| Filho | Máquina | Restaurados | Blocking pós-fix-up | scheduler_unknown | Checks | Veredito |
|---|---|---|---|---|---|---|
| 020013a6 | `<DragCharacterToClosestDropArea>d__28` | U1, U2, U6 | U1–U6 | U3 | 28 PASS / 0 FAIL | accept-partial |
| 020013a7 | `<DragCharacterToClosestRestArea>d__17` | U1, U2, U6 | U1–U6 | U3 | 28 PASS / 0 FAIL | accept-partial |
| 020013aa | `<DragLevelItemTo>d__47` | U4, U5, U6, U7 | U1–U7 | U3 | 31 PASS / 0 FAIL | accept-partial |
| 020013ad | `<DragRandomCharacterFromPhone>d__13` | U5, U6, U7, U8 | U1–U8 | U4 | 33 PASS / 0 FAIL | accept-partial |
| 020013af | `<DragVisibleLevelItemsToRandomConsumers>d__24` | U1, U3, U6, U7 | U1–U7 | U4 | 31 PASS / 0 FAIL | accept-partial |

**Total: 151 checks nos 5 filhos, 0 FAIL** (+ 2 checks do 02001041 e 5 do grupo C, todos PASS — 158 PASS / 0 FAIL no total).

"Accept-partial" porque o fix-up está correto e completo no seu escopo, mas deixa o resíduo documentado abaixo (a exclusão adjudicada do id de cobertura global, uma linha por filho, em etapa separada).

## O que foi verificado por conta própria (tudo PASS)

1. **Restauração id por id:** os 17 ids restaurados são unknowns abertos no prévio verbatim (`prior-batch-20/` para a6/a7, `prior-batch-21/` para aa/ad/af).
2. **`blocking_unknowns_detail` byte-idêntico** ao campo `unknown` do prévio para todos os ids (6/6, 6/6, 7/7, 8/8, 7/7).
3. **Consistência claim ↔ result ↔ notes** com a mesma lista completa em cada filho; nenhuma ocorrência da lista estreitada antiga nos 15 arquivos.
4. **`scheduler_unknown`** = U3/U3/U3/U4/U4, conforme a regra "scheduler como bloqueador" e os valores prescritos no `review.json` do revisor 2.
5. **Nenhum veredito/claim/contagem alterado:** status `pending_candidate (lista completa)`; nenhum filho vira `done`; vereditos originais em `review/` seguem accept-partial.
6. **Diffs conferidos:** os diffs unificados pré-fix × atual recomputados por esta re-revisão conferem corpo a corpo com os 15 arquivos em `fixups/reviewer-2/diffs/`; mudanças confinadas aos campos previstos.
7. **02001041 (off-by-one):** não tocado (mtime 02:35:25, hora da construção); `notes.md` linha 12 registra a struct em 55–66 e a linha 19 registra a divergência completa (prévio 55–65; re-medição 55–66, chave de fechamento na linha 66, linha 65 em branco).
8. **Grupo C intacto:** 02001388/9f/a0/a3/a4 com mtime 02:35 (construção), blocking sets e `scheduler_unknown` iguais aos registrados no `review.json` do revisor 2; nenhum arquivo do grupo C em `pre-fix/` ou `diffs/` do revisor 2. (Os arquivos dos grupos A/B com mtime 13:54:41 são os fix-ups do revisor 1, cobertos por `fixups/reviewer-1/diffs/`, não pelo revisor 2.)

## Julgamento — ids de cobertura global: EXCLUIR (etapa separada, não aplicada aqui)

Os 5 ids de cobertura global são, pelo próprio texto, declarações de escopo global — em substância idênticas a U9, que o trabalhador 3 excluiu nos 4 filhos do grupo C onde U9 era unknown prévio:

| Filho | Id | Texto prévio verbatim |
|---|---|---|
| 020013a6 | U6 | Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates. |
| 020013a7 | U6 | (idêntico a a6) |
| 020013aa | U7 | Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates. |
| 020013ad | U8 | (idêntico a aa) |
| 020013af | U7 | Global async/event/coroutine coverage — no claim about the other T026 children, the 458 events or the 1147 closure candidates. |

U9 no grupo C (ex.: prévio de 02001388): "Global async/event/coroutine coverage - this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates." — mesmo conteúdo (só muda hífen/traço). Justificativa do trabalhador 3, verbatim (`notes.md`, seção "Excluded from `blocking_unknowns[]` (not blockers of this child)"): **"global-coverage scope statement, not a blocker of this child"**.

**Adjudicação:** excluir os 5 ids acima de `blocking_unknowns[]` (claim + result + notes), registrando cada um na seção "Excluded from `blocking_unknowns[]`" com essa justificativa — exatamente o mecanismo usado pelo trabalhador 3 no grupo C. Fundamento: o texto delimita o escopo (nenhuma afirmação sobre os outros filhos/eventos/closures), não é um unknown próprio do filho, e nenhum trabalho neste filho pode resolvê-lo; mantê-lo como bloqueador diverge do precedente do grupo C no mesmo lote. O revisor 2 já previa reutilizar a justificativa do trabalhador 3 para U9 no "global-coverage id".

Os outros 12 ids restaurados (dependências T022–T025, lifecycle, fronteira QA/autoplay, semântica de campo) são unknowns próprios do filho, sem justificativa de exclusão em arquivo, e **permanecem bloqueadores**.

**Blocking sets após a exclusão (se aplicada):** a6 U1–U5; a7 U1–U5; aa U1–U6; ad U1–U7; af U1–U6. `scheduler_unknown` inalterado em todos (U3/U3/U3/U4/U4 — todos os schedulers estão entre os ids retidos).

## Defeitos restantes / pontos para o pai

1. **Exclusão adjudicada acima** — 5 ids, uma linha por filho, etapa separada (não aplicada por esta re-revisão, conforme a tarefa).
2. **`batch-27-verdicts.md` desatualizado:** a coluna "Bloqueadores" ainda mostra os sets estreitados pré-fix-up (ex.: a6/a7 "U3, U4, U5"). O trabalhador corretamente não alterou vereditos. A montagem da proposta deve usar os sets restaurados aqui — e, se a exclusão for aplicada, os sets pós-exclusão. O pai decide se atualiza a tabela.
3. Nenhum outro defeito encontrado nos arquivos do grupo D.

## Arquivos desta re-revisão

- `020013a6.review.md` / `020013a6.review.json`
- `020013a7.review.md` / `020013a7.review.json`
- `020013aa.review.md` / `020013aa.review.json`
- `020013ad.review.md` / `020013ad.review.json`
- `020013af.review.md` / `020013af.review.json`
- Este `README.md` (resumo).
