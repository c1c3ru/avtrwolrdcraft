# T017: referências de imagens aos sprites da amostra

Complementa os PRs #249 e #251 na issue #97. O script cruza o campo
`m_Sprite` do dump versionado de `UnityEngine.UI.Image` com a ordem
da tabela externa registrada nos contratos T042. Confere os hashes dos
níveis entre T042 e T017. Para aceitar um vínculo, exige que tanto o
caminho externo `sharedassets253.assets` quanto o PathID constem na amostra.

| Arquivo | Registros de Image | Vínculos com a amostra | Outro arquivo externo | Ponteiro nulo |
| --- | ---: | ---: | ---: | ---: |
| `level239` | 31 | 0 | 30 | 1 |
| `level253` | 49 | 20 | 25 | 4 |

Em `level253` os 20 vínculos apontam para 15 dos 19 sprites da amostra.
Em `level239` os 30 ponteiros não nulos apontam a outros arquivos,
que este relatório não resolve. O recorte não cobre outros componentes,
prefabs ou substituições em execução e não prova o que aparece na tela.
Unity/Android continuam pendentes.

## Reproduzir

```sh
python tools/reconcile_scene_image_sprite_refs.py --output reports/recon/t017_scene_image_sprite_refs.json --check
python -m unittest discover -s tools -p 'test_reconcile_scene_image_sprite_refs.py'
```
