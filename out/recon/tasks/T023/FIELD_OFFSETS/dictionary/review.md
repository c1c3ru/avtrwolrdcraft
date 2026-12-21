# Revisão independente — T023/FIELD_OFFSETS/dictionary

- **Veredito proposto:** accept
- **Veredito adjudicado:** **accept** (mantido)
- **Revisor:** independente (Grupo A, Onda A); medições próprias (parse ELF/metadata, RELA, recontagens).
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso (`.so` b63661fa…, `.dat` 1ea14cf5…, `metadata_methods.jsonl` 7d6a73ce…, 120.743 linhas).

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| A1 | `field_offsets.jsonl`: 72.682 linhas; por kind instance 42.159, static-block 6.366, const-placeholder 22.446, instance-zero-placeholder 1.687, thread-static-block 21, sentinel 3; por status real 42.159, static-block 6.366, unknown 24.136, thread-static 21. **72.682 é o número final correto** — os 10.829 da leitura intermediária do coordenador eram leitura parcial do arquivo em construção | PASS |
| A2 | Manifesto: 11.413 arquivos `.cs`, 19.377.262 B, Assembly-CSharp 4.197 — todos exatos, medidos no `diffablecs/` local | PASS |
| A3 | Blob SHA-1: 8/8 arquivos aleatórios conferem com o manifesto (SHA git-blob + tamanho); `LevelMakerSwitcher.cs` = 4ee8fd11… conforme o manifesto. O SHA 823efc15… citado em `base_T023.json` é do snapshot antigo da base, não do HEAD pinado — divergência base-vs-HEAD, não erro do trabalhador | PASS |
| A4 | Entradas da árvore: 11.413 blobs + 944 subárvores abaixo de `DiffableCs` = 12.357 (número da acceptance); + a própria entrada `DiffableCs` = 12.358 (número do trabalhador). Delta de 1 explicado, não ajustado em silêncio | PASS |
| A5 | Tabela `fieldOffsets` localizada por conta própria via RELA: base 0x4235148 confirmada pela aritmética do slot do tdi 629 (0x42364f0 − 629×8); array em 0xb59b5c com 0x10/0x18/0x20. Deltas ELF re-derivados: texto 0x4000, dados 0xc000 | PASS |
| A6 | Cross-check vs metadata, amostra: 12 tipos dos dossiês + String + FixedArray3 + d__38/d__10, todos com offsets conferindo; amostra aleatória de 25 classes (142 exatos) + 25 structs (14 exatos + 22 base +0x10), **0 divergências** | PASS |
| A7 | 4 typedefs unknown confirmados na metadata: tdi 8719 `Values`1` (5 campos), tdi 11468 `SharedStatic`1` (1 campo `_buffer`), tdi 14838 e 16110 (0 campos). A causa (homônimo genérico) se confirma: os campos existem na metadata sob os typedefs genéricos | PASS |
| A8 | 5.508 typedefs sem offset: total, 1.467 com campos e 4.041 com zero campos re-derivados dos `fieldCount` da metadata; dos 1.467, **1.414 são enums** (teste `value__` na metadata; confere com grep independente de `enum` no dump: 1.414) e 53 de outra natureza | PASS |
| A9 | `result.json` não traz chave `counts` no topo — a premissa da tarefa está defasada: as contagens estão completas em `reconciliation`/`typedef_coverage`. Não é defeito | PASS |
| A10 | Chaves duplicadas 96/502: não re-derivadas por conta própria (exigem resolução da cadeia de declarantes); a aritmética fecha (16.855 − 16.449 = 406 = 502 − 96). Registrado como detalhe não re-derivado, não como defeito | PASS (parcial) |

## Defeitos

| # | Severidade | Defeito |
|---|-----------|---------|
| D1 | baixa | `notes.md` troca os números dos typedefs genéricos: "5 campos de Values (tdi 8713, o genérico)" — 8713 é o não-genérico, com 0 campos; os 5 campos estão sob o genérico tdi 8719. Idem SharedStatic: "_buffer (tdi 11469)" — 11469 é o não-genérico, 0 campos; `_buffer` está sob o genérico tdi 11468. A substância (homônimo explica as 6 entradas sem campo na metadata) está correta; os números estão trocados. |
| D2 | baixa | Nota da árvore diz "945 subdiretórios" — o correto é 944 subárvores + a própria entrada `DiffableCs`. O total 12.358 está verificado. |

## Fix-ups prescritos

1. Corrigir em `notes.md` (e onde mais citar): Values genérico = tdi 8719; SharedStatic genérico = tdi 11468.
2. Reescrever a nota da árvore como "11.413 blobs + 944 subárvores = 12.357; + a entrada DiffableCs = 12.358".

## Motivo do veredito

Censo completo re-contado linha a linha (72.682, categorias exatas); manifesto, bytes e blobs verificados; cross-check vs metadata sem divergência em 178 campos amostrados mais os 12 tipos dos dossiês; 4 unknowns e o split 5.508/1.467/4.041/1.414 re-derivados da metadata. Os dois defeitos são de prosa (números trocados num parágrafo e um rótulo de contagem), sem impacto nos artefatos.
