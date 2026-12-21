# Re-revisão independente — Fix-up F-IF-1 (T023/INTERFACES/inventory)

- **Filho:** `T023/INTERFACES/inventory` (Onda A do T023, Avatar World RE)
- **Fix-up re-revisado:** F-IF-1 — citação do join de interface do T024 (13.361 → 13.423)
- **Re-revisor:** independente (distinto do autor do fix-up e da revisão original)
- **Base:** main rev 2379
- **Veredito original do filho:** accept-partial
- **Veredito adjudicado:** **accept-partial (mantido)**
- **Data:** 2026-12-20 22:44–22:50 -03

## Método

Todos os checks abaixo foram re-derivados por conta própria, a partir dos
arquivos em disco e de um download fresco do `T024.json` vivo da main.
Nenhum número foi copiado do `fixup.md` sem confirmação independente.
Nada foi escrito no GitHub; nada marcado done — esta adjudicação alimenta
a proposta a ser montada pelo coordenador.

## Checks re-derivados

| # | Check | Resultado | Evidência |
|---|-------|-----------|-----------|
| R1 | Valor corrente 13.423 — Fonte A: `T024.json` vivo da main, download fresco | **PASS** | `https://raw.githubusercontent.com/c1c3ru/avtrwolrdcraft/main/reports/recon/tasks/T024.json`, HTTP 200, 55.596 bytes, `revision_last: 2379` (confere com a base). Nota do filho `T024/INTERFACES/dispatch`, attempt `t024-onda-b-INTERFACES-dispatch`: *"corrida 6 — join **13.423**/19.700 sites de interface (68,1%); classes 30.639 virtual / 5.802 delegate / 27.578 other / 19.700 interface; resíduo 6.277 por causa (4.390 no_interface_got, 1.789 no_join, 98 joined_empty); 1.160 conjuntos, 51.060 implementações listadas"*. A `review` do mesmo filho e a nota do `T024/CALLGRAPH/assembly` ("INTERFACES corrida 6 (joined 13.423, 1.160 conjuntos, 51.060 implementações)") repetem o mesmo valor. |
| R2 | Valor corrente 13.423 — Fonte B: artefatos de fix-up da Onda B do T024 | **PASS** | `t024-onda-b/fixups/INTERFACES/result.json`: `counts.interface_joined = 13423` (lido do arquivo, não da prosa). `run_fixup.log:150`: `counts detail: {... 'interface_joined': 13423, ...}`. Tabela do `fixup.md` da Onda B: joined 13.361 → 13.423 (+62). Contraponto: `t024-onda-b/work/T024__INTERFACES__dispatch/result.json` (corrida 5) traz `counts.interface_joined = 13361` — confirma que 13.361 é o valor superado. |
| R3 | Diff aplicado: só a citação em `notes.md` mudou | **PASS** | `diff -u` entre `fixups/INTERFACES-F-IF-1/notes.md.pre-fixup.bak` e `work/T023__INTERFACES__inventory/notes.md`: exatamente 2 linhas alteradas (74–75), a citação; nenhuma outra linha de `notes.md` mudou. Backup MD5 `bdc05590dd111eff8301f1adbaf80267` — idêntico ao declarado no relatório do fix-up. |
| R4 | `result.json` linhas 84–85 intactas; linha 14 intacta | **PASS** | Linha 84: `"interface_joined_onda_b_result_json": 13361` (campo de registro histórico, correto). Linha 85: `"interface_joined_post_fixup": 13423`. Linha 14 (`acceptance.no_dispatch_presumed_by_name`): *"joined 13,361 in its onda-b result.json; 13,423 post-fix-up per the T024 fix-up report, +62"* — 13.361 já vinha marcado como histórico, com o corrente ao lado; sem mudança, como declarado. |
| R5 | Varredura de resíduos: nenhum "13.361"/"13361" restante como valor corrente | **PASS** | `grep -rn -E "13\.361\|13361\|13,361"` em todo `work/T023__INTERFACES__inventory/` (4.210 arquivos, incl. `dump/` com 4.197 `.cs`): exatamente 3 ocorrências, todas explicitamente marcadas como históricas — `notes.md:75` (a própria citação corrigida: "+62 sobre os 13.361 do `result.json` da Onda B", com 13.423 ao lado), `result.json:14` (histórico marcado, corrente ao lado), `result.json:84` (campo nominalmente histórico, linha 85 traz 13423). `dump/`, `scripts/`, `partial/`, `final/`: 0 ocorrências. **Resíduo: 0 citações de 13.361/13361 como valor corrente.** |
| R6 | Contagens próprias do filho inalteradas | **PASS** | `result.json:counts`: `interfaces_declared_assembly_csharp` 104; `types_implementing_any_assembly_csharp_interface` 469; `implementer_edges` 935; `i_has_persistent_data_implementers` 269. Confirmado também em `notes.md`: linhas 6–8 (104 / 469 / 935 / 269), 41, 44–46, 54–55 (triplo 269 = 269 = 269). `verdict_proposed` segue `accept-partial`. |
| R7 | Escopo: só `notes.md` foi modificado no diretório do filho | **PASS** | mtime: só `notes.md` em 2026-12-21 01:37 UTC (janela do fix-up); o arquivo seguinte mais recente é `result.json` em 2026-12-20 19:16 UTC (trabalho original). Nenhum outro arquivo do filho mudou. |
| R8 | Fundamento do veredito: resíduos próprios seguem abertos; nada novo apareceu | **PASS** | `notes.md:106–108` e `result.json:217–219`: R-IF-1 (derivação de `interfaceOffsets` segue unknown) e R-IF-2 (aninhados não contados, gap não quantificado) seguem abertos — são o fundamento do accept-partial da revisão original e nada no fix-up os altera. R-IF-3 já estava DONE antes do fix-up (ver N1). Nenhum defeito novo encontrado durante a re-revisão. |

## Observação (não é FAIL, não altera o veredito)

- **N1 — imprecisão de prosa no relatório do fix-up (§6):** o `fixup.md`
  lista "(R-IF-1, R-IF-2, R-IF-3)" entre os resíduos que "seguem como
  estavam". Na verdade R-IF-3 já estava DONE antes do fix-up:
  `result.json:219` — *"R-IF-3 DONE (cross-check performed 2026-12-20):
  counts agree; no per-interface overlap (dictionary is field offsets;
  LevelItem absent from it)"* — e `notes.md:108` registra o cross-check
  como pendente apenas na lista de resíduos (o DONE está no
  `result.json`). Imprecisão do relatório, não do fix-up nem do trabalho
  do filho; não afeta a adjudicação. A revisão original também citou
  apenas R-IF-1 e R-IF-2 como motivo do parcial — consistente com o
  estado real (R-IF-3 DONE).

## Adjudicação

**accept-partial mantido.**

O fix-up F-IF-1 resolve integralmente o único defeito prescrito pela
revisão original (F-IF-1, citação): o valor corrente passa a ser 13.423,
confirmado por duas fontes independentes re-lidas aqui (o `T024.json`
vivo da main, rev 2379, e os artefatos re-gerados da Onda B do T024),
o 13.361 fica em todos os lugares explicitamente marcado como histórico
superado, e nenhuma ocorrência dele como valor corrente resta no
diretório do filho. As contagens próprias do filho estão intactas e o
diff contém somente a citação.

- **Sem promoção a accept:** os resíduos próprios R-IF-1 (derivação
  unknown) e R-IF-2 (aninhados não contados) seguem abertos e foram o
  fundamento do parcial — o fix-up era de citação e não os tocava.
- **Sem rebaixamento:** nenhum defeito novo, material ou menor, foi
  encontrado na re-revisão; a única observação (N1) é uma imprecisão de
  prosa do relatório do fix-up, sem efeito sobre o trabalho.

## Arquivos

- `review-rereview/INTERFACES-F-IF-1/rereview.md` (este relatório)
- `review-rereview/INTERFACES-F-IF-1/rereview.json` (checks + veredito adjudicado)
