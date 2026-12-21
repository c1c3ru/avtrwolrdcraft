# Re-revisão — fix-up VALUEREF-D1D2 (T023/TYPES/value-reference, Onda A do T023)

- **Filho:** T023/TYPES/value-reference (`c1c3ru/avtrwolrdcraft`, base main rev 2379)
- **Veredito original do filho:** accept (revisão independente, 6/6 checks)
- **Re-revisor:** distinto do autor do fix-up e da revisão original
- **Fix-up re-revisado:** `fixups/VALUEREF-D1D2/fixup.md` (D1: convenção do bucket do mixed não documentada; D2: nota "amostra de 25" com amostra de 4 unknowns)
- **Veredito adjudicado:** **accept mantido**

## 1. Checks re-derivados por conta própria

Todos os checks abaixo foram re-derivados dos arquivos em disco, independentemente do relatório do fix-up.

| # | Check | Resultado | Evidência |
|---|-------|-----------|-----------|
| R1 | `types.jsonl`: 16.859 linhas; kinds class 12.642, enum 1.414, struct 2.152, interface 651 | PASS | Contagem própria por linha; soma dos kinds = 16.859; idêntico ao `declarations_by_kind` do result.json e ao check B1 da revisão original |
| R2 | Agrupamento por `(match_name, match_arity)`: 16.449 chaves distintas | PASS | Re-derivado do `types.jsonl`; 3.427 value puro + 13.021 reference puro + 1 mixed = 16.449 |
| R3 | Chave mixed única: `('Unity.Collections.LowLevel.Unsafe.BurstLike.SharedStatic', 0)`, `{is_value True, False}`, assembly UnityEngine.CoreModule | PASS | Única chave com ambos os valores; linhas do intermediário: `class` em `BurstLike.cs:7` e `struct` em `BurstLike.cs:15`; confere com `mixed_sample` do result.json. (Um homônimo distinto, `Unity.Burst.SharedStatic`, aridade 0, é chave própria e não entra no mixed.) |
| R4 | value 3.428 = 3.427 puros + 1 mixed; reference 13.021 = 13.021 puros | PASS | 3.427 + 1 = 3.428; 3.427 + 13.021 + 1 = 16.449; confere com `value_type_names` 3428 e `reference_type_names` 13021 |
| R5 | `unknown_typedefs_sample` tem 4 entradas; `unknown_typedefs_total` = 4; amostra = lista completa (4/4) | PASS | `len(sample)` = 4; total = 4 |
| R6 | tdis da amostra: 8719, 11468, 14838, 16110 | PASS | Idênticos aos da tabela "Unknowns (4 typedefs)" do notes.md (linhas 31–34) e aos do result.json |
| R7 | `result.json` válido | PASS | `python3 -m json.tool result.json` — OK |
| R8 | Diff aplicado = diff declarado no fixup.md | PASS | `diff /tmp/result.json.bak result.json` e `diff /tmp/notes.md.bak notes.md` reproduzem exatamente os diffs do relatório do fix-up (linhas 32a33,34 e 103c105 no result.json; 8c8 e 21a22,23 no notes.md) |
| R9 | Só os campos novos + a nota reescrita mudaram no result.json | PASS | Diff estrutural backup × aplicado: NOVO `classification.mixed_bucket` = "value"; NOVO `classification.mixed_bucket_note`; ALTERADO `unknown_full_list_note`. Nada mais. `reconciliation`, `unknown_typedefs_sample` e `declarations_by_kind` idênticos |
| R10 | notes.md só com os acréscimos de texto documentados | PASS | Linha 8: acréscimo da convenção do bucket; fim da seção "Mixed = 1": parágrafo novo com a convenção + soma 16.449. Nenhum outro trecho alterado |
| R11 | Nenhum número alterado | PASS | value 3428, reference 13021, mixed 1, unknowns 4 — iguais no backup e no aplicado; textos novos coerentes: 3427+1=3428 e 3427+13021+1=16449 |
| R12 | Resíduos: nenhum "amostra de 25" restante | PASS | `grep -rn 'amostra de 25'` em `result.json`, `notes.md` e em todo o diretório do filho — nenhuma ocorrência |
| R13 | Conteúdo das notas novas está correto | PASS | `mixed_bucket_note` cita a chave mixed correta (SharedStatic, aridade 0, UnityEngine.CoreModule) e a aritmética certa; `unknown_full_list_note` reescrita diz que a amostra contém os 4 unknowns — lista completa, o que R5/R6 confirmam |

## 2. Defeitos

| # | Severidade | Defeito |
|---|-----------|---------|
| — | — | Nenhum defeito novo encontrado. D1 e D2 estão resolvidos pelo fix-up. |

## 3. Veredito adjudicado

**accept mantido.**

D1 resolvido: a convenção do bucket do mixed está documentada no `result.json` (campos `mixed_bucket` / `mixed_bucket_note`) e espelhada em dois pontos do `notes.md`, com a aritmética re-derivada conferindo (3.427 + 13.021 + 1 = 16.449; value 3.428 = 3.427 puros + 1 mixed).

D2 resolvido: `unknown_full_list_note` agora afirma corretamente que a amostra contém os 4 unknowns — lista completa; a contagem própria confirma 4/4 com os tdis 8719, 11468, 14838 e 16110.

O diff aplicado é exatamente o declarado no relatório do fix-up; nenhum número foi alterado; nenhum resíduo ("amostra de 25") permanece; nenhum defeito material novo apareceu. Nada foi marcado como done por esta re-revisão — a adjudicação é para a proposta ser montada pelo coordenador.

## 4. Fontes

- Trabalho aplicado: `work/T023__TYPES__value-reference/result.json`, `notes.md`
- Revisão original: `review/T023__TYPES__value-reference/review.md`
- Relatório do fix-up: `fixups/VALUEREF-D1D2/fixup.md`
- Intermediário re-derivado: `work/_t023a_intermediate/types.jsonl` (16.859 linhas)
- Backups pré-edição conferidos: `/tmp/result.json.bak`, `/tmp/notes.md.bak` (usados apenas como referência de diff; nada essencial depende deles)
