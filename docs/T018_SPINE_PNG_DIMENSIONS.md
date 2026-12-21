# T018: dimensões reais dos PNGs das páginas Spine (#97)

Complementa [T018_SPINE_ATLAS_PAGES](T018_SPINE_ATLAS_PAGES.md),
[T018_SPINE_REGION_BOUNDS](T018_SPINE_REGION_BOUNDS.md) e
[T018_SPINE_REGION_TRIM](T018_SPINE_REGION_TRIM.md), que deixaram em aberto
as dimensões reais dos PNGs.
Base: `80f4ba81c1c6aa46b29861dca661a83d5e09a243` (PR #272 integrado).

O auditor lê, dos mesmos blobs Git, o `size` de cada página declarada nos
atlas renderizáveis e o primeiro chunk do PNG correspondente. Exige assinatura
PNG, IHDR de 13 bytes como primeiro chunk e CRC correto; ponteiro git-lfs,
assinatura ausente ou cabeçalho truncado contam como ilegíveis, não como
aprovados. Os pixels não são decodificados. O relatório registra o SHA-256 do
índice e mapas de SHA-256 dos atlas e dos PNGs.

| Métrica | Resultado |
| --- | ---: |
| Atlas renderizáveis interpretados | 576/576 |
| Páginas declaradas | 2.945 |
| PNG com IHDR legível (todos RGBA 8 bits) | 2.945 |
| Dimensão igual à declarada | 625 |
| PNG 1×1 para página declarada maior | 2.139 |
| Potência de dois vizinha em cada eixo (abaixo ou acima) | 178 |
| Potência de dois fora da vizinhança | 1 |
| Outra dimensão | 2 |
| Ilegíveis ou ausentes | 0 |

## O que os números mostram

- **1×1:** as 2.139 páginas estão em cinco esqueletos: `Baby_Spine` (246 de
  247), `Pet_Cat_Spine` (423 de 424), `Pet_Dog_Spine` (794 de 795),
  `Pet_Horse_Spine` (229 de 230) e `Toddler_Spine` (447 de 448). Em cada um,
  só uma página tem PNG maior que 1×1. É o mesmo padrão registrado para o
  `Avatar_Spine` original em [ATLAS_COMPLETE_PRD](ATLAS_COMPLETE_PRD.md)
  (páginas‑modelo trocadas por SUT). Esta auditoria não lê o APK original,
  então não confirma esse padrão para os cinco esqueletos; também não trata
  essas páginas como arte ausente.
- **Potência de dois vizinha:** 178 páginas, como 942×235 → 1024×256 e
  2011×653 → 2048×512. A proporção muda por eixo. O rótulo descreve só a
  aritmética; não diz qual ferramenta redimensionou a textura.
- **Fora do padrão (3):** `PAZU_BTN2` declara 311×311 e o PNG tem 32×32;
  `PAZU_LOGO` declara 1846×1447 e tem 1848×1448; `TourBus` declara
  2841×1235 e tem 2048×890 (escala quase uniforme de cerca de 0,72). O
  relatório lista essas e as 178 com o tamanho declarado e o real.

Um PNG de tamanho diferente do declarado não prova erro de renderização: o
runtime Spine pode normalizar UVs pelo tamanho da página. Isso não foi testado.
A checagem não valida UVs, transparência, nitidez, carregamento em Unity,
animação ou paridade visual com o original. A #97 permanece aberta.

## Reprodução

```sh
python tools/reconcile_spine_png_dimensions.py --output reports/recon/t018_spine_png_dimensions.json --check
python -m unittest discover -s tools -p 'test_reconcile_spine*.py'
```

Conferência independente usada nesta revisão: `file` sobre os PNGs do
checkout contou os mesmos 2.139 arquivos 1×1 e as dimensões das três exceções.
