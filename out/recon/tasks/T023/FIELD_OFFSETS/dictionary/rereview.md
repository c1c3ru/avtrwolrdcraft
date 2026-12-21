# RE-REVISÃO — fix-up DICT-D1D2 (T023/FIELD_OFFSETS/dictionary, Onda A do T023)

- **Filho:** `T023/FIELD_OFFSETS/dictionary`
- **Veredito original:** accept (revisão independente, 9/10 checks + 1 parcial)
- **Veredito adjudicado:** **accept (mantido)**
- **Re-revisor:** distinto do autor do fix-up e da revisão original; todas as
  medições abaixo são re-derivações próprias, com scripts próprios
  (`rereview_metadata.py`, `rereview_tree.py`), escritos do zero para esta
  re-revisão — nenhum número foi copiado de `fixup.md`, `check_metadata.py`
  ou `check_tree.py`. As saídas do fix-up só foram confrontadas *depois* da
  re-derivação, como checagem de concordância.
- **Base:** main rev 2379. Insumos: `global-metadata.dat`
  (SHA-256 `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`,
  conferido por leitura própria) e `work/out_tree.json` (22.063 entradas).

## Checks re-derivados

| # | Check | Resultado | Evidência |
|---|-------|-----------|-----------|
| R1 | SHA da metadata | PASS | `sha256=1ea14cf5…467bc6` (lido por mim) = o registrado em `result.json` (`inputs_verified.global-metadata.dat`) |
| R2 | Layout da metadata (v31) derivado empiricamente | PASS | Header v31 (`0xFAB11BAF`, v31); stride TypeDefinition **88 B** — 200/200 tokens com byte alto `0x02` nos 200 primeiros; demais strides candidatos ≤ 18/200. Soma de `field_count` sobre os 16.859 typedefs = **87.759 = fieldsCount**. Âncoras: tdi 0 = `<Module>` (0 campos); tdi 1 = `BoneInfo`, 6 campos com os nomes exatos (`boneName, bonePosX, bonePosY, boneScaleX, boneScaleY, boneRotation`) |
| R3 | D1 — fieldCount dos 4 tdi (struct + nomes dos campos lidos) | PASS | tdi **8719** `UnityEngine.UIElements.StylePropertyAnimationSystem.Values\`1`: fieldStart 54552, **field_count 5**, campos `m_CurrentTimeMs, m_CurrentFrameEventsState, m_NextFrameEventsState, running, completed`. tdi **11468** `…BurstLike.SharedStatic\`1`: fieldStart 67547, **field_count 1**, campo `_buffer`. tdi **8713** (`Values` não-genérico): fieldStart −1, **field_count 0**. tdi **11469** (`SharedStatic` não-genérico): fieldStart −1, **field_count 0**. Extras: tdi 14838 e 16110 também 0 campos — conferem com notes.md:35–36. Os genéricos são 8719/11468; os não-genéricos 8713/11469 têm zero campos — exatamente o inverso do que a linha 47 dizia antes do fix-up |
| R4 | D2 — recontagem em `out_tree.json` | PASS | Blobs sob `cpp2il/DiffableCs/`: **11.413** (0 sem sufixo `.cs`). Subárvores abaixo de `DiffableCs`: **944** (por profundidade: 96 + 169 + 273 + 257 + 118 + 29 + 2). Entrada `DiffableCs` em si: 1 (`tree`). **11.413 + 944 = 12.357; + 1 = 12.358.** Totais gerais: 19.920 blobs, 2.143 trees. Dois critérios de contagem independentes (corte por partes do path e prefixo textual) concordam; 0 subárvores órfãs (todas têm filho listado) |
| R5 | Diff aplicado (backup pré-edição → atual) | PASS | `diff -u` integral: **só** notes.md:17 e :47 e result.json:35–36 mudaram — exatamente as linhas citadas no fixup.md. Nenhuma outra linha tocada em nenhum dos dois arquivos |
| R6 | Varredura de resíduos | PASS | `grep "8713\|11469"` em notes.md/result.json: **0 ocorrências**. `grep "945"`: **0 ocorrências**. `result.json:773` (`"index": 14944`) é **pré-existente no backup** (índice de typedef, `Unity.ResourceManager.dll`), não resíduo. Em `field_offsets.jsonl` há 46 ocorrências de `8713`/`11469`, todas benignas: 43 dentro de `blob_sha1` (hex) e 3 em `cs_line` (linhas 24814, 27570, 34814: `cs_line` 8713, 11469 e 18713 em `PDPrefabNames.cs`) — nenhuma é citação de tdi. O artefato não foi tocado (mtime 20/12 20:25, anterior ao fix-up) |
| R7 | Censo inalterado | PASS | `field_offsets.jsonl`: **72.682 linhas** (recontado). `offset_kind_counts` recomputados do arquivo — instance 42.159, static-block 6.366, const-placeholder 22.446, instance-zero-placeholder 1.687, thread-static-block 21, unknown-sentinel 3 — **idênticos** aos de `result.json`. `offset_status_counts` recomputados — real 42.159, static-block 6.366, unknown 24.136, thread-static-block 21 — **idênticos**. `field_offset_lines_total` = 72.682 |
| R8 | `result.json` válido e coerente | PASS | JSON válido; `reconciliation.tree_entries_subdirs` = 944, `tree_entries_diffablecs_measured` = 12358, `tree_entries_delta` = 1, `tree_entries_blobs` = 11413 — total 12.358 inalterado |

## Concordância com o fix-up (checagem posterior, não fonte)

Os números re-derivados acima coincidem integralmente com
`check_metadata.out` e `check_tree.out` do fix-up (mesmos fieldCounts,
mesmos nomes de campos, mesmos fieldStarts, mesmas contagens de árvore e
mesma distribuição por profundidade).

## Observações de precisão (não são defeitos — não afetam o veredito)

1. **Frase imprecisa no fixup.md §2** ("stride confirmado pelo padrão de
   tokens `0x02000001, 0x02000002, …`"): os tokens **não** estão em ordem
   sequencial por índice — só os 11 primeiros estão (i=11 já traz `0x0d`,
   i=13 traz `0x0c`). Verifiquei por conta própria: os 24 bits baixos são
   ids de linha **por imagem** (6.305 distintos, máx. 6.305), repetidos
   entre imagens. O stride 88 em si está solidamente confirmado por outras
   evidências (byte alto `0x02` em 16.859/16.859 tokens, soma 87.759,
   âncoras de nome/campos). É imprecisão de redação do relatório, não erro
   no fix-up.
2. **Frase imprecisa no fixup.md §5** ("46 ocorrências … são substrings
   hexadecimais dentro de SHA-1"): 43 são `blob_sha1`, mas 3 são números
   de linha (`cs_line` 8713, 11469, 18713). Ambas as formas são benignas e
   a conclusão (nenhum resíduo de citação de tdi) se mantém.
3. **Mapeamento declaring/parent verificado empiricamente nesta
   re-revisão:** `declaringTypeIndex` é o int32 [3] do struct (resolve
   para `StylePropertyAnimationSystem`/`BurstLike`, −1 para tipos de topo)
   e `parentIndex` é o int32 [4] (resolve para `Object`/`ValueType`);
   o int32 [5] repete o `byvalTypeIndex` em 15.445/16.859 casos. O fix-up
   usou o mapeamento correto; minha primeira versão do script usou [4]
   como declarante e foi corrigida por este probe antes da re-derivação
   final.

## Defeitos novos

Nenhum. Nenhum defeito material novo foi encontrado na re-revisão — nem
no fix-up, nem nos artefatos.

## Veredito adjudicado

**accept mantido.** D1 e D2 eram defeitos de prosa sem impacto nos
artefatos; ambos foram corrigidos nas linhas exatas prescritas e
confirmados por re-derivação independente (fieldCount 8719=5 / 11468=1 /
8713=0 / 11469=0 com nomes de campos lidos; blobs 11.413 / subárvores 944
/ total 12.358). O diff aplicado toca somente as linhas citadas, não há
resíduos, e o censo (72.682 linhas, contagens por kind/status) está
inalterado e recontado. **Não marquei done** — cabe ao coordenador montar
a proposta.

## Artefatos desta re-revisão

- Este relatório: `review-rereview/DICT-D1D2/rereview.md`
- `review-rereview/DICT-D1D2/rereview.json` (com `verdict_adjudicated`)
- Scripts próprios: `review-rereview/DICT-D1D2/rereview_metadata.py`,
  `review-rereview/DICT-D1D2/rereview_tree.py`
  (+ saídas `rereview_metadata.out`, `rereview_tree.out`)
