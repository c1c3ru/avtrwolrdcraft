# T026 — Lote 28: REVISÃO INDEPENDENTE 2 (grupos C + D)

**Revisor:** revisor independente 2 (não é autor de nenhum dos 10 filhos).
**Data:** 2026-12-23. **Base:** índice rev 2425 (743/11/175/20/1, total 950);
fragmento T026 rev 2289–2425, SHA `54c246614c2f…`; `libil2cpp.so` fresco SHA
`b63661fa60c23ebe…`, 74.680.624 bytes. Nada escrito no GitHub; proposta NÃO montada.

**Método:** re-derivação independente a partir dos insumos de ORIGEM (`.so` fresco +
censos de origem em `batch-20-24/` + `.cs` frescos), nunca a partir dos relatórios
dos trabalhadores nem de suas saídas de gate. Script desta revisão:
`review/review_gate.py` (re-executa do zero; saída em `review/review-r2.json` e
`review/review-<id>.json` por filho). Os gates dos trabalhadores foram re-rodados
apenas como conferência das alegações deles: grupo D `gate_batch28.py` = **955 PASS /
0 FAIL** (reproduzido); grupo C `post_gate.py` = **0 falhas** (reproduzido);
`gate_mech.py` = **CHECK FAILURES: []** (reproduzido).

**Contagem desta revisão: 598 PASS / 10 FAIL** (10 checks falhos, todos no grupo D;
nenhum veredito proposto foi rebaixado).

## Vereditos adjudicados

| Filho | Máquina | Proposto | Adjudicado | Checks P/F | Bloqueadores |
|---|---|---|---|---|---|
| 020013e3 | `<ShowPanel>d__19` | accept | **accept** | 56/0 | U1–U6 |
| 020013e9 | `<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding\|0>d` | accept-partial | **accept-partial** | 59/0 | U1–U8 |
| 020013eb | `<GetAllCachedLevelTypesAsync>d__8` | accept-partial | **accept-partial** | 57/0 | U1–U8 |
| 020013ec | `<GetAllLevelsToTestAsync>d__10` | accept-partial | **accept-partial** | 56/0 | U1–U8 |
| 020013ed | `<StartTestAsync>d__12` | accept-partial | **accept-partial** | 57/0 | U1–U8 |
| 020013ee | `<TestBuildingByLevelTypeAsync_Internal>d__14` | accept-partial | **accept-partial** | 61/2 | U1–U8 |
| 020013ef | `<TestSwitcherFlowAsync_Internal>d__15` | accept-partial | **accept-partial** | 61/2 | U1–U7 |
| 020013f0 | `<TestWorldByNameAndGetErrorsAsync_Internal>d__13` | accept-partial | **accept-partial** | 67/2 | U1–U7 |
| 020013f1 | `<TryMoveToWorld_Internal>d__9` | accept-partial | **accept-partial** | 62/2 | U1–U7 |
| 020013f4 | `<Init>d__3` | accept-partial | **accept-partial** | 62/2 | U1–U7 |

Nenhum filho vira `done`: claim máximo `pending_candidate` em todos os 10; todos
seguem `pending` na fila. **Nenhum veredito proposto foi rebaixado.**

## O que foi re-medido (e confirmado) por filho

- **Janela MoveNext:** SHA da janela == `inspection.sha256` e == `census.bin` prévio, nos 10.
- **Contagens lineares / alcançáveis / chamadas:** re-derivadas do `.so` fresco.
  e3: 166/156, 33 BL; e9: 428/399, 71 BL; eb: 1500/1330, 238 BL/BLR (227 censo);
  ec: 707/642, 133 (130 censo); ed: 1802/1587, 331 (324 censo); ee: 2301/1936, 414;
  ef: 1388/1209; f0: 2097/1798, **351 total vs 343 do censo**; f1: 659/583; f4: 243/231.
- **Strict taken vs RET:** RET nomeado separadamente e nunca contado como taken, nos 10
  (e3: 13/1; e9: 44/1; eb: 166/1; ec: 57/1; ed: 145/1; ee: 208/1; ef: 108/1; f0: 180/1;
  f1: 56/1; f4: 24/1). Sítios taken == sítios taken do censo; alvos taken dentro da janela.
- **Despacho async re-medido:** e3/e9/eb/ec `cbz state==0 -> RESUME` (sítio/mnemônico/alvo/
  primeira instrução do alvo conferidos); ed jump table 7/7; ee 23/23; ef 10/10; f0 13/13;
  f1 4/4 — **0/N alvos de resume no alcançável do censo** em todos os 4 com tabela
  (ee 0/23, ef 0/10, f0 0/13, f1 0/4); stubs de resume fora do alcançável re-contados:
  ee 138, ef 56, f0 98, f1 21 — todos iguais aos entregues. f4 sem tabela: `cbz` + `b.ne`
  re-medidos (state_load `ldr w8, [x19]` + following conferidos instrução a instrução).
  Tabelas re-lidas do `.so` fresco (segmento `.rodata`, delta 0x0 — não o delta de código).
- **`file_offset`:** delta 0x4000 re-derivado dos `metadata_targets` do censo do PRÓPRIO filho
  em todos os 10; cross-check ELF PT_LOAD concorda; presente em TODOS os `calls[]`
  (grupo D) e em todos os calls do prévio (grupo C) — 0 divergências.
- **`.cs`:** span da máquina por contagem de chaves, MoveNext, SetStateMachine, atributo e
  método declarante conferidos contra os arquivos frescos, nos 10. **e9 off-by-ones do
  prévio confirmados e corrigidos:** campos 46–50 → **47–51**; display class 61–63 → **60–62**;
  MoveNext 52 → **53** (linha 52 em branco); SetStateMachine 55 → **56** (linha 55 é
  `[DebuggerHidden]`). **f1:** classe prévia 224–239 → **224–238** (`}` na 238, linha 239 em
  branco). **f4:** classe prévia 6–19 → **6–18** (`}` na 18, linha 19 em branco).
- **`blocking_unknowns[]`:** idêntico em claim/result/notes nos 10; igual ao prévio menos a
  exclusão justificada por id (cobertura global: U7 em e3, U9 em e9/eb/ec/ed/ee, U8 em
  ef/f0/f1/f4 — justificativa por id em `notes.md` + `excluded_from_blocking_unknowns[]`);
  scheduler dentro do blocking em todos (U3 e3; U6 e9/eb/ec/ed/ee; U3 ef/f0/f1/f4).
  **Nenhum estreitamento silencioso.**
- **Prévios verbatim:** todos os arquivos em `prior-batch-22/23/` e `prior-fresh22/23/`
  byte-idênticos às origens e aos hashes registrados em `result.json prior_work`.
- **Endereços citados:** todos classificados por re-medição própria (instrução na janela /
  `metadata_target` / PT_LOAD / `file_offset` / página `adrp` / token 0x0600/0x0200 /
  imediato ≤ 0xFFF) — 0 falhas nos 10 arquivos entregues.
- **Literais rejeitados:** `6389` / `6.389` / `6,389` nunca afirmados como valor em nenhum
  arquivo entregue (ver OBS-1 abaixo).
- **U<n>:** únicos por filho; menções em `notes.md` dentro do próprio conjunto.

## Achados dos trabalhadores verificados (não aceitos sem re-medir)

- **Grupo C:** rótulos errados no `review_batch-22.json` confirmados (e9/eb/ec/ed com
  dono/máquina trocados; e3 e ee também — ver defeito D-GD-1 para ee). Citações
  `review_text_verbatim` conferidas byte a byte contra `divergences_workers_missed`.
  "Worker-missed" enumerados agora mecanicamente: eb **10 BLs + 1 BLR (0x2203950) = 11
  sítios extras** (a redação "11 extra BLs" da revisão é frouxa — são 10 BLs + 1 BLR);
  ec 3 BLs; ed 7 BLs; e3 0. e9: corpo de **0x2507400** re-examinado por sonda própria
  (primeiros 1024 B contêm `BLR x8`) — confirma o bloqueio do accept-partial. e3:
  0x25bb278 caracterizável (nota da revisão registrada verbatim; ver OBS-2).
- **Grupo D:** f0 — alegação prévia REFUTADA por re-medição própria: os 8 BLs extras são
  instruções reais (8 sítios, todos em `by_addr`), `calls[]` reconstruído **351, não 343**,
  67 alvos distintos nos dois; reclassificação **0x29bc288 e 0x29c0b1c → `ret_first_stub`**
  re-medida (primeira instrução no alvo é `ret`; prólogo em alvo+4 pertence ao método
  seguinte). Tabela local NÃO fecha U1: acordo **28/28** com o censo (f0), **0 divergências**
  em todos os 5 (re-derivado do `metadata_methods.jsonl` local, alvos distintos).
  0x1914dc0 indecodificável confirmado (bytes em `file_offset` 0x1910dc0 não decodificam
  como código; último call da janela). Residuais da revisão batch-23 presentes nos
  `calls[]` do lote 28 com classificações consistentes (f0: 8/9 seguem
  `real_method_prologue_unresolved`; **0x29bc288 resolvido pela reclassificação**).

## Defeitos e fix-ups prescritos (antes da proposta)

**D-GD-1 — moderado — grupo D, os 5 filhos (ee, ef, f0, f1, f4).**
`prior_work.reviewer` afirma "independent review NOT YET DONE (prior review_gate
status)", mas a revisão independente EXISTE desde 2026-12-12 e contém veredito
adjudicado **partial** para cada um dos 5:
- ee: `review_batch-22.json` (SHA `e24cc2df709485ff2e086cafab19f923bb9a76bd621d0e3feadbf5aa1743cc30`,
  49.089 bytes), veredito partial, com mislabel (`<GetAllLevelsToTestAsync>d__?
  (RTAPanelUIHandler…)`; real `<TestBuildingByLevelTypeAsync_Internal>d__14` /
  RTALevelsTester) e nota de caracterização (0x23f7824/0x23fe8c4, await-suspension
  shape family) — nada disso citado no pacote.
- ef/f0/f1/f4: `review_batch-23.json` (SHA
  `f255bc992a69f4948a7477f454c0fa67340f525475e4c68464dd9f478ab6ef95`), vereditos partial,
  com residuais (ef 3: 0x23ed5cc, 0x23f7a38, 0x23fead8; f0 9: 0x23f7c4c, 0x23fecec,
  0x29bc288, 0x29bc28c, 0x2c5c414, 0x2c5c978, 0x2c5cc94, 0x2ca6b54, 0x30dfd3c; f1 2:
  0x23ed7e0, 0x23f7e60; f4 2: 0x24d0344, 0x24d12c4) e a refutação da nota prévia
  "linear-only decodes are embedded data words" — a mesma refutação que o trabalhador
  re-derivou para f0, sem citar a revisão como corroboração.
O trabalhador leu apenas o campo `review_gate` do prévio ("NOT YET DONE in this run",
verdadeiro em 12/12) e não procurou os arquivos de revisão — o grupo C, no mesmo lote,
citou corretamente o `review_batch-22.json`. O defeito NÃO muda nenhum veredito (as
revisões também dizem partial, e os números do lote 28 foram re-medidos aqui e
conferem), mas o registro `prior_work` está factualmente errado.
**Fix-up por filho** (arquivos: `result.json` `prior_work` + `notes.md`):
- `reviewer`: `independent-review-batch-22` (ee) / `independent-review-batch-23`
  (ef/f0/f1/f4); registrar `review_file` + SHA do arquivo (acima, padrão grupo C:
  `review_files_sha256`); `verdict`: `partial` + reason verbatim da revisão.
- `notes.md`: carregar os residuais da revisão (ee: mislabel + nota 0x23f7824/0x23fe8c4;
  f0: anotar que 0x29bc288 foi resolvido pela reclassificação `ret_first_stub` e citar
  a revisão como corroboração da refutação dos 8 BLs).

**D-GD-2 — menor — grupo D, os 5 filhos.**
`claim.json` não tem o campo `proposed_verdict` (presente nos claims do grupo C).
**Fix-up:** acrescentar `"proposed_verdict": "accept-partial"` ao `claim.json` de cada filho.

## Observações (sem fix-up exigido)

- **OBS-1 (baixo):** o literal rejeitado `6.389` aparece entre aspas em 5 `notes.md` do
  grupo D e em 2 scripts (`measure_group_d.py`, `build_outputs.py`), sempre na forma
  `6.390 entries (the "6.389" in the source doc was an off-by-one; corrected)`.
  Julgamento: menção citada do erro do doc-fonte, explicitamente corrigida — não é
  afirmação do valor rejeitado como contagem (mesma interpretação do gate do grupo D).
  Recomendação: preferir a forma estrita (citar só 6.390) nos próximos lotes, para o
  grep de denylist ficar limpo. Os scripts `post_gate.py`/`gate_batch28.py` contêm o
  literal apenas como padrão da própria checagem de denylist.
- **OBS-2 (baixo, e3):** 0x25bb278 é caracterizável por P2(iii) segundo a revisão, mas o
  pacote não o caracteriza (escopo declarado: re-medição mecânica, sem sondar corpos de
  alvos). A própria revisão diz que isso não salva o filho (0x25d6298 bloqueia).
  Oportunidade de caracterização aberta, não defeito do pacote.
- **OBS-3 (baixo):** `gate_mech.py` (grupo C) lista "CITED-ADDRESS FAILURES" nos 5 filhos
  — são tokens de método (0x0600…) e citações de `file_offset` que a checagem daquele
  script não classifica. `post_gate.py` (classificação completa) passa com 0 falhas, e
  minha classificação independente também passa nos 10. Limitação do script, não
  defeito do pacote.
- **OBS-4 (baixo, eb):** a redação "11 extra BLs" da revisão é frouxa: medido são 10 BLs
  imediatos extras + 1 BLR extra (0x2203950) = 11 sítios extras. O trabalhador enumera
  as duas listas corretamente (`linear_only_calls` 10 + `linear_only_blr_sites`
  [0x2203950]).

## Por filho (resumo da adjudicação)

- **020013e3 — accept.** Gate totalmente limpo; sem inventário worker-missed; a nota da
  revisão sobre 0x25bb278 está registrada verbatim e não muda o veredito; pending_candidate
  (U1–U6, scheduler U3). 56/0.
- **020013e9 — accept-partial.** Gate limpo; off-by-ones do prévio corrigidos e registrados;
  mislabel da revisão registrado; gap de inventário segue aberto (corpo de 0x2507400 nunca
  examinado — re-medição própria confirma `BLR x8` no corpo). 59/0.
- **020013eb — accept-partial.** Gate limpo; 9º BLR (0x2203950) + 10 BLs extras enumerados
  mecanicamente, mas sem caracterização; mislabel registrado. 57/0.
- **020013ec — accept-partial.** Gate limpo; 3 BLs extras enumerados, sem caracterização;
  mislabel registrado. 56/0.
- **020013ed — accept-partial.** Gate limpo incl. jump table 7/7 re-verificada; 7 BLs extras
  enumerados, sem caracterização; mislabel registrado. 57/0.
- **020013ee — accept-partial (com fix-ups D-GD-1, D-GD-2).** Substância correta: jump table
  23/23, 0/23 no alcançável, 138 stubs, taken 208/RET 1, delta próprio. Defeito é de
  registro (revisão batch-22 não citada). 61/2.
- **020013ef — accept-partial (com fix-ups D-GD-1, D-GD-2).** Jump table 10/10, 0/10 no
  alcançável, 56 stubs, taken 108/RET 1. 61/2.
- **020013f0 — accept-partial (com fix-ups D-GD-1, D-GD-2).** Refutação dos 8 BLs e
  reclassificação `ret_first_stub` re-medidas e confirmadas; jump table 13/13, 0/13 no
  alcançável, 98 stubs, taken 180/RET 1; tabela local 28/28, 0 divergências. 67/2.
- **020013f1 — accept-partial (com fix-ups D-GD-1, D-GD-2).** Jump table 4/4, 0/4 no
  alcançável, 21 stubs, taken 56/RET 1; classe .cs corrigida 224–239 → 224–238. 62/2.
- **020013f4 — accept-partial (com fix-ups D-GD-1, D-GD-2).** Sem jump table; despacho
  `cbz` + `b.ne` re-medido; classe .cs corrigida 6–19 → 6–18; taken 24/RET 1. 62/2.

## Próximos passos (ordem)

1. Aplicar os fix-ups D-GD-1 e D-GD-2 nos 5 filhos do grupo D (registro, sem re-medição).
2. Re-revisão estreita dos fix-ups.
3. Só então montar a proposta de fila (regra permanente: vereditos antes da proposta;
   proposta NÃO montada nesta revisão).

## Pacote

- Revisão consolidada: `review/review.md` (este arquivo)
- Por filho: `review/review-<id>.json` (checks, medidas, defeitos, veredito adjudicado)
- Registro-mestre: `review/review-r2.json`
- Script da revisão: `review/review_gate.py`
- (No mesmo diretório, o revisor 1 trabalha os grupos A+B em arquivos próprios:
  `review_checks.py`, `checks_raw.json`, `cfg_walk.py` — não tocados aqui.)
