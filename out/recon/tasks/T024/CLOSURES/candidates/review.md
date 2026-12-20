# Revisão independente — T024/CLOSURES/candidates

**Veredito: accept-partial** (igual ao proposto), **condicionado ao fix-up do
defeito D1 antes do merge** — o número principal (`real_closure: 1.139`)
está errado em 39 itens (3,4% do censo). O restante do trabalho verifica.

## Método da revisão

- Recontagem independente de `closures_resolved.jsonl` (1.147 linhas) e
  verificação cruzada contra `shared/bl_map.jsonl` e
  `metadata_methods.jsonl` (SHA `7d6a73ce…` conferido).
- SHA do censo-fonte conferido: `closure_candidates.jsonl` =
  `5e9a5520fc7366823da774c67b3028f1d8eb8662088625b7de10f0635d95eb57`,
  idêntico ao citado na definição do filho.
- Amostras verificadas por item: mdi 45 `.ctor` = `0x1c55714`, mdi 46
  `<OnTargetExit>b__0` = `0x1c55724` (delta `vaddr − file_offset` = `0x4000`).
- Re-derivação independente dos 39 candidatos de lista vazia contra
  `global-metadata.dat` v31 (linhas TypeDefinition via o helper
  `shared/t024_common.py`, já validado pelo filho VTABLE): todos os 39 têm
  `method_count = 0`, `field_count ≥ 1`, `vtable_count = 4`.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Censo recontado: 1.147 linhas | PASS |
| C2 | Métodos listados 3.074; 0 ausentes do índice; 20 com vaddr nulo | PASS |
| C3 | Com feeder estático 79; sem feeder 1.068 (79+1.068=1.147) | PASS |
| C4 | Arestas de feeder 123 — todos os 123 sites existem em `bl_map.jsonl` para o vaddr do método alimentado | PASS |
| C5 | `captures: unknown` nos 1.147, com motivo exato (tabela de fields não parseada) | PASS |
| C6 | Sinais negativos documentados (scan de ponteiros 0/4.024; scan adrp+add 0/3.952) com a conclusão correta de que o feeder típico é invisível ao BL direto por construção | PASS |
| C7 | 1.068 sem feeder ficam `unknown`, não "sem callback" | PASS |
| C8 | `real_closure: 1.139` | **FAIL** — ver D1 |
| C9 | Afirmação em notes.md de que o caso vazio (`PWC.PWCUtils <>c__DisplayClass19_0`1`) está entre os 8 não-closure | **FAIL** — ver D1 |
| C10 | `evidence: STATIC`, `game_executed: false` | PASS |

## Defeitos

### D1 — MATERIAL: 39 candidatos com lista de métodos vazia classificados como `real_closure: true` por verdade vacua

- **Evidência:** o censo-fonte lista `method_definition_indices: []` para
  exatamente 39 linhas (recontado no censo-fonte). Em
  `closures_resolved.jsonl`, as 39 têm `methods: []` **e**
  `real_closure: true` — a regra "forma + todos os métodos listados têm
  vaddr" é vacuamente verdadeira quando a lista é vazia. Re-derivação
  independente nas linhas TypeDefinition de `global-metadata.dat`:
  os 39 tipos têm `method_count = 0` (ex.: tipo 69
  `TiledEdgeRenderer <>c__DisplayClass38_0`, tipo 3859
  `PWC.PWCUtils <>c__DisplayClass19_0`1`, tipo 456, 499, 617, 726),
  com `field_count` 1–9 e `vtable_count = 4`. Ou seja: são tipos
  só-de-campos, sem nenhum método próprio nos metadados — não há corpo
  que confirme "real closure". A omissão é do censo, não erro de join
  do trabalhador, mas a classificação `true` é do trabalhador.
- **Consequência:** o número principal está inflado: **1.100** candidatos
  têm ≥1 método com vaddr (1.139 − 39), não 1.139. Os 39 devem ser
  `unknown` (sem evidência de método), não `real`.
- **Erro associado em notes.md:** "um deles [dos 8 não-closure],
  `<>c__DisplayClass19_0`1` de `PWC.PWCUtils`, tem lista de métodos vazia"
  — falso. `PWC.PWCUtils <>c__DisplayClass19_0`1` está entre os 39
  classificados `real_closure: true`; os 8 `real_closure: false` são
  outros (AFCRDHandlersManager `DisplayClass5_0`1`, BWYWMenuManager
  `DisplayClass80_0`1`, `PWC.SafeAction`1` `DisplayClass6_0`,
  `PWC.UIItemPool`1` `<>c` e `DisplayClass1_0`, QAAutoPlayLevel
  `DisplayClass31_0`1` e `DisplayClass51_0`1`, QAAutoPlayUtils
  `DisplayClass17_0`1`) — todos com métodos de vaddr nulo, como
  afirmado corretamente no resto da nota.
- **Fix-up exato (não executado por mim):**
  1. `closures_resolved.jsonl`: nas 39 linhas com `methods: []`,
     trocar `"real_closure": true` → `false` com novo campo, ex.
     `"real_closure": "unknown"`, `"real_closure_basis":
     "no methods listed in census; TypeDefinition row reports
     method_count=0 (field-only type); real-closure status
     unproven from methods"`. (Lista dos 39: todas as linhas com
     `methods == []`; inclui `TiledEdgeRenderer
     <>c__DisplayClass38_0`, `PWC.PWCUtils <>c__DisplayClass19_0`1`,
     `PWC.Level.LevelItem <>c__DisplayClass253_0`, entre outras.)
  2. `result.json`, `counts`: `"real_closure_verdict": 1139` → `1100`;
     acrescentar `"real_closure_unknown_empty_methods": 39`.
  3. `notes.md`: corrigir a frase sobre o PWCUtils (ele não está entre
     os 8) e registrar os 39 como `unknown`, com a observação de que
     têm campos (captures em potencial na tabela de fields — trabalho
     de Onda B) mas nenhum método.
- **Por que não é reject:** o censo, o levantamento de feeders e os
  unknowns estão corretos; o defeito é localizado, mecânico e
  corrigível sem re-execução. Mas o merge **não** deve levar o número
  1.139.

### D2 — MENOR: valor de `callback_fed` nos 79 com feeder é prosa, não dado

- **Evidência:** `closures_resolved.jsonl`: os 79 com feeder têm
  `"callback_fed": "see feeders (static BL callers of the closure
  methods)"` (string livre); os 1.068 têm `"callback_fed": "unknown"`.
- **Fix-up:** trocar a string dos 79 por `"known_static_feeders"` (ou
  equivalente estruturado) para que o campo seja consultável por máquina.
  Não afeta o veredito.

## Observações (não-defeitos)

- Os 8 `real_closure: false` verificam: todos os seus 20 métodos têm
  vaddr nulo (2+3+2+3+3+2+3+2 = 20, igual ao total de métodos nulos) —
  a atribuição a instanciações genéricas sem corpo próprio (generic
  sharing) é plausível e está registrada como tal, não afirmada.
- `real_closure_basis` declara honestamente "body/captures NOT inspected"
  nos itens confirmados — a classificação é forma + existência de corpo
  nativo, não inspeção de corpo. Correto dentro do acceptance.
