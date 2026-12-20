# T018: aritmética dos retângulos de regiões Spine (#97)

Complementa [T018_SPINE_ATLAS_PAGES](T018_SPINE_ATLAS_PAGES.md).
Base: `129e3d674a25448d20bd5fd066a132821049a077` (PR #270 integrado).
Mesmos blobs do índice e atlas: o relatório registra os hashes.

A checagem compara os campos `bounds` ou `xy` + `size` com o
`size` da página do atlas. Para retângulos sem rotação, exige
coordenadas não negativas, dimensões positivas e limites dentro da página.
Para as marcações de rotação observadas (`true`, `90`), registra
se o retângulo cabe com dimensões diretas e com dimensões trocadas.
Não deduz a implementação do renderizador nem aceita formato desconhecido.

| Métrica | Resultado |
| --- | ---: |
| Atlas renderizáveis interpretados | 576/576 |
| Regiões declaradas | 9.700 |
| Forma bounds / xy + size | 6.550 / 3.150 |
| Sem rotação, dentro dos limites | 9.690/9.690 |
| Com rotação, dentro após troca de largura e altura | 10/10 |
| Com rotação, dentro sem troca | 8/10 |
| Fora dos limites em ambas as orientações (rotacionadas), ou direta (sem rotação) | 0 |
| Atlas não interpretados entre os renderizáveis | 0 |

`Down_Right` e `Strip_Left` do atlas `UI_UGC_Ribbon` excedem os
limites se usados na orientação direta, mas cabem com a dimensão trocada.
O relatório lista as dez regiões rotacionadas. Esse resultado é
compatibilidade aritmética; não prova UVs, recorte efetivo, dimensões reais
dos PNGs, animação ou paridade visual. A #97 permanece aberta.

## Reprodução

```sh
python tools/reconcile_spine_region_bounds.py --output reports/recon/t018_spine_region_bounds.json --check
python -m unittest discover -s tools -p 'test_reconcile_spine*.py'
```
