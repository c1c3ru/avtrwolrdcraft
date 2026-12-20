# T024/CLOSURES/candidates — notas

- **Censo recontado:** 1.147 linhas em `t024-reconciliation/closure_candidates.jsonl`
  (confere com o SHA `5e9a5520…` citado na reconciliação).
- **Método:** cada método listado do candidato resolvido por
  `method_definition_index` em `metadata_methods.jsonl` (SHA `7d6a73ce…`);
  feeders = métodos que fazem `BL` direto ao vaddr de um método do candidato
  (mapa `bl_map.jsonl` do passo compartilhado; chamador por bisect).
- **Resultados:** 1.147/1.147 com forma de nome closure (`<>c` / `<>c__DisplayClassN_M`,
  incluindo sufixo genérico `` `1 ``); 3.074 métodos listados, 0 ausentes do índice,
  20 com vaddr nulo. **1.100 real_closure** (forma + ≥1 método com vaddr);
  **39 unknown** — lista de métodos vazia no censo (`method_definition_indices == []`;
  re-derivação independente da revisão: `method_count = 0`, tipo só-de-campos, sem
  corpo que confirme "real closure"; ex.: `<>c__DisplayClass19_0`1` de `PWC.PWCUtils`,
  `<>c__DisplayClass38_0` de `TiledEdgeRenderer`); **8 não** — todos com métodos de
  vaddr nulo (instanciações genéricas sem corpo nativo próprio, i.e. generic sharing;
  ex.: `<>c__DisplayClass5_0`1` de `AFCRDHandlersManager`, `<>c` de `PWC.UIItemPool`1`).
  **79 com feeder estático (123 arestas); 1.068 sem.**
- **Fix-up D1 (revisão independente, 2026-12-19):** os 39 de lista vazia estavam
  classificados `real_closure: true` por verdade vacua (a regra "todos os métodos
  listados têm vaddr" é vacuamente verdadeira com lista vazia). Reclassificados para
  `real_closure: "unknown"` com `real_closure_basis` próprio; o número principal
  passa de 1.139 para **1.100 reais + 39 unknown + 8 não-reais = 1.147**. Correção
  associada: `PWC.PWCUtils <>c__DisplayClass19_0`1` **não** está entre os 8 não-reais —
  está entre os 39 unknown (a afirmação anterior em contrário estava errada).
  **Fix-up D2 (menor):** `callback_fed` dos 79 com feeder passa da prosa livre para
  o valor estruturado `known_static_feeders`.
- **Captures:** `unknown` nos 1.147. Motivo exato: os campos do tipo closure não estão
  em `metadata_methods.jsonl`; a tabela de fields de `global-metadata.dat` não foi
  parseada neste filho. É trabalho de Onda B (ou de filho de fields).
- **Por que 1.068 sem feeder não é ausência de callback — dois sinais negativos:**
  1. Scan de ponteiros (valor LE de 8 bytes) em `.data.rel.ro`/`.data`/`.got`/`.rodata`:
     **0/4.024** alvos. Os ponteiros de método deste `.so` são preenchidos por relocação
     (`.rela.dyn`): os addends apenas repetem o registro da tabela `methodPointers`
     (verificado: `methodPointers` em `0x4280140`, palavras zeradas no arquivo) e não
     discriminam criação de delegate.
  2. Scan `adrp`+`add` na seção `il2cpp` (decodificador validado contra o capstone):
     **0/3.952** alvos. Endereços de método não são materializados no código; são
     obtidos via metadata em runtime (`MethodInfo.methodPointer`).
  - Conclusão: o feeder típico de closure (invoke de delegate, `BLR`) é invisível ao
    `BL` direto **por construção**. Os 1.068 sem feeder ficam `unknown`, e o censo de
    delegates (filho `T024/DELEGATES/indirect-call-census`, outro trabalhador) é o
    caminho para resolvê-los.
- **Veredito proposto:** `accept-partial` — existência e corpo nativo confirmados por
  item; captures e callback alimentado ficam unknown onde o `BL` direto não alcança.
