# T019: teste de largura do rótulo de desconto AFC

Complementa a [triagem editorial](T019_AFC_PT_EDITORIAL_TRIAGE.md) da
#97. O teste não abre o jogo. Lê os 410 componentes com `percentOff`,
a fonte Mat Saleh Regular do pacote original e o tamanho 43 do dump.
Calcula a largura serializada seguindo as âncoras até um ancestral de
largura fixa. Encontrou 366 caixas de 140 unidades e 44 de 167. O
autoajuste do componente está desativado no dump.

| Segunda linha | Avanço medido com a fonte original | Caixas com largura serializada menor |
| --- | ---: | ---: |
| `OFF` | 69,56 | 0/410 |
| `DE DESCONTO` | 260,70 | 410/410 |
| `DESC.` | 103,42 | 0/410 |

A estimativa usa FreeType/Pillow 13.0.0. A substituição simulada do
marcador com 10%, 50% e 100% preservou o número e as duas linhas.
Não demonstra que o próprio jogo substitui o marcador: a tabela
`pt` tem `###%`, enquanto o texto inicialmente serializado nesses
componentes tem `##%`. Tampouco simula o Canvas, layout em execução,
quebra de linha ou recorte real.

**Recomendação:** testar `###%\nDESC.` na tela em vez de `DE DESCONTO`.
No Unity/Android, compare o original e o candidato no mesmo cartão,
percentual e resolução. Confira que o percentual permanece correto,
não aparece texto literal com cerquilhas e o rótulo não sobrepõe o
preço nem sai da caixa. Não é necessário acionar uma compra. Nenhum
recurso do jogo foi modificado; não houve APK novo ou teste no aparelho.

## Reproduzir

Com `tools/requirements-avatar.txt`, Pillow 13.0.0 e o
`resources.assets` original extraído:

```sh
python tools/probe_afc_discount_layout.py --resources /caminho/resources.assets \
  --output reports/recon/t019_afc_discount_host_probe.json --check
python -m unittest discover -s tools -p 'test_probe_afc_discount_layout.py'
```
