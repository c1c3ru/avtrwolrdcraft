# Re-revisão independente — fix-up CLOSURES-D1 (T024/CLOSURES/candidates)

**Re-revisor:** independente (não é o autor do fix-up nem da tentativa original).
**Data:** 2026-12-19.
**Veredito final do filho: `accept-partial`** — D1 e D2 RESOLVIDOS; condição da
revisão original SATISFEITA; merge não mais bloqueado por D1. O `accept-partial`
(e não `accept`) sustenta-se pelos resíduos documentados abaixo (R1, R2), que são
limitações honestas de escopo, não defeitos do fix-up.

## Método da re-revisão

- Julgamento pelos **arquivos em disco**, não pelo relatório do trabalhador
  (`fixups/CLOSURES-D1/fixup-report.md` foi lido apenas como alegação a verificar).
- Recontagem própria de `closures_resolved.jsonl` (1.147 linhas) e diff campo a
  campo antes → depois contra as cópias em `fixups/CLOSURES-D1/antes/`
  (SHAs das 4 cópias conferidos contra a tabela do relatório — todos MATCH).
- Re-derivação própria dos 39 de lista vazia: cruzamento com o censo-fonte
  `t024-reconciliation/closure_candidates.jsonl` (SHA `5e9a5520…` conferido) e
  leitura direta das linhas TypeDefinition de `global-metadata.dat` v31
  (SHA `1ea14cf5…` conferido) com parser próprio (layout: tabela `types` em
  160, stride 88 B; `method_count` H16, `field_count` H18) — **todos os 39**,
  não só amostra.
- `run_closures.py` verificado por `py_compile` + diff (não executado: o
  código do trabalhador não é executado pelo re-revisor; a saída regenerada
  foi verificada contra a regra nova por recontagem independente).
- Nada lido, executado ou alterado em `~/workspace/avtrwolrdcraft`; nenhuma
  chamada ao GitHub; nada fora dos dois arquivos desta re-revisão foi escrito.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| R-C1 | SHAs dos 4 arquivos atuais = "Depois" do relatório; SHAs de `antes/` = "Antes" | PASS |
| R-C2 | Total 1.147; `real_closure` true = 1.100, `"unknown"` = 39, `false` = 8; 1.100+39+8 = 1.147 | PASS |
| R-C3 | Todo `unknown` tem `methods == []` e todo `methods == []` é `unknown` (39/39) | PASS |
| R-C4 | Nenhuma linha vazia com `true`; nenhum `true` com método de vaddr nulo; todos os 1.100 `true` têm ≥1 método | PASS |
| R-C5 | Os 39 `unknown` têm `feeders == []` e `callback_fed == "unknown"` | PASS |
| R-C6 | Resíduo "1139" como contagem de reais: única ocorrência em `closures_resolved.jsonl` é o metadado `type_token: "0x02001139"` (linha 783) — não é contagem | PASS |
| R-C7 | Os 8 `false` somam os 20 métodos de vaddr nulo (2+3+2+3+3+2+3+2 = 20); `methods_total` = 3.074; `methods_null_vaddr` = 20 | PASS |
| R-C8 | Diff campo a campo: **118 linhas alteradas = 39 (D1) + 79 (D2), disjuntas**; campos alterados restritos a `real_closure`, `real_closure_basis`, `callback_fed`; ordem preservada; nenhum outro campo mudou em nenhuma linha | PASS |
| R-C9 | D1: 39/39 `true → "unknown"`, todas com o `basis` novo; `callback_fed` inalterado nessas linhas. D2: 79/79 prosa → `known_static_feeders`; `real_closure` inalterado nessas linhas; 0 ocorrências restantes de "see feeders" | PASS |
| R-C10 | Conjunto dos 39 vazio-em-métodos idêntico entre censo (`method_definition_indices == []`) e `closures_resolved.jsonl` (`methods == []`) — por (owner, name, type_definition_index); antes do fix-up os 39 estavam `true` | PASS |
| R-C11 | Re-derivação própria em `global-metadata.dat`: **todos os 39** têm `method_count = 0` e `field_count ≥ 1` (ex.: tdi 69 `TiledEdgeRenderer <>c__DisplayClass38_0` field_count 9; tdi 3859 `PWC.PWCUtils <>c__DisplayClass19_0\`1` field_count 1; tdi 5875 `PWC.Level.LevelItem <>c__DisplayClass253_0` field_count 1); os 8 `false` têm `method_count > 0` | PASS |
| R-C12 | `result.json`: todas as contagens conferem com a recontagem independente (veredito 1.100, unknown 39, `no_methods_listed` 39, `all_methods_have_vaddr` 1.100, `methods_total` 3.074, `methods_null_vaddr` 20, feeders 79/1.068, arestas 123); `verdict_proposed` segue `accept-partial`; `evidence: STATIC`, `game_executed: false` | PASS |
| R-C13 | `notes.md`: única ocorrência de "1.139" é a frase intencional "passa de 1.139 para 1.100"; frase falsa sobre `PWC.PWCUtils` corrigida (linha 24: "**não** está entre os 8 não-reais — está entre os 39 unknown"); 39 unknown documentados com motivo e exemplos; D2 documentado | PASS |
| R-C14 | `run_closures.py`: `py_compile` OK; diff contra o original mostra **só** as mudanças pretendidas (docstring D1/D2, contadores `no_methods_listed` / `real_closure_unknown_empty_methods`, regra D1 com `basis` novo, D2 `known_static_feeders`, texto de `notes`) — gerador corrigido na fonte, não só o dado | PASS |
| R-C15 | `captures: unknown` nos 1.147, com motivo exato (tabela de fields não parseada) — inalterado e corretamente registrado | PASS (como limitação documentada; ver R1) |

## Defeitos do fix-up

**Nenhum.** D1 (material) e D2 (menor) estão ambos resolvidos, sem resíduo do
defeito: o número principal passa corretamente de 1.139 para 1.100 reais, os 39
são `unknown` com `basis` próprio e proveniência atribuída à revisão, e o
gerador foi corrigido na fonte de modo que uma re-execução futura reproduz o
fix-up. A alegação do trabalhador (1.147 total; 1.100/39/8; 118 linhas =
39+79 disjuntas; rechecagem 15/15) foi **confirmada por re-derivação própria
em todos os pontos verificáveis**.

## Resíduos (não-defeitos — sustentam `accept-partial`, não `accept`)

- **R1 — captures `unknown` nos 1.147.** O filho confirma existência e corpo
  nativo, não o conteúdo capturado. A tabela de fields de
  `global-metadata.dat` continua não parseada. É trabalho de Onda B / filho de
  fields, fora do escopo deste filho — mas é um resíduo material sobre o
  censo inteiro: nada se pode afirmar sobre o que qualquer um dos 1.147
  closures captura.
- **R2 — os 39 seguem `unknown` sem método que confirme "real closure".**
  São tipos só-de-campos (`method_count = 0`, `field_count ≥ 1`); podem ser
  closures reais cujas captures vivem nos fields, ou podem não ser closures.
  O dado atual não distingue os dois casos, e a classificação `unknown` é a
  honesta. Resolver exige a tabela de fields (mesmo trabalho de R1).
- **R3 — 1.068 sem feeder estático seguem `unknown`** (não "sem callback") —
  inalterado, correto, já registrado na revisão original (C6/C7).

## Adjudicação

- A condição da revisão original ("fix-up do D1 antes do merge") está
  **SATISFEITA**. D1 e D2: PASS. O merge do filho não está mais bloqueado por
  D1.
- O veredito final é **`accept-partial`** (igual ao proposto pelo trabalhador
  e à revisão original): o fix-up resolveu o defeito material, mas R1 e R2
  são resíduos materiais honestos e documentados dentro do escopo do filho —
  captures desconhecidas em todo o censo e 39 itens sem prova de método.
  `accept` exigiria 0 resíduos materiais; estes dois impedem-no sem
  desmerecer o trabalho, que está correto dentro do seu acceptance
  (existência + corpo nativo por item; captures e callback fora do alcance do
  `BL` direto, por construção).
- Observação (não-defeito): `result.json` mantém `all_methods_in_index:
  1147`. A leitura do trabalhador — "0 métodos ausentes do índice", e os 39
  têm 0 métodos, logo 0 ausentes — é coerente com o nome do contador e está
  documentada no relatório do fix-up; não é a mesma verdade vacua do
  veredito D1. Nada a corrigir aqui.

## Veredito final

**`accept-partial`** — D1 resolvido, D2 resolvido, condição de merge cumprida,
resíduos R1/R2/R3 documentados e fora do escopo deste filho.
