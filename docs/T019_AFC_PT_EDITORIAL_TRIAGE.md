# T019: triagem editorial dos 73 textos AFC iguais em pt/en

Complementa a [comparação das tabelas](T019_AFC_PT_COMPARISON.md)
da #97. A comparação foi reproduzida no `resources.assets` T001
e os 73 valores foram lidos antes da classificação. O JSON registra
a decisão proposta para cada chave, vinculado ao SHA-256 do relatório.

| Decisão proposta | Chaves | Critério |
| --- | ---: | --- |
| Manter | 24 | Termos já naturais em português, siglas ou nomes reconhecíveis de raças. |
| Confirmar contexto | 48 | Nomes com cara de coleção, códigos e rótulos que podem ser intencionais. Inclui `registerConfirmPlaceholder`, cuja redação depende da tela. |
| Candidata a tradução | 1 | `percentOff`, texto de desconto claramente em inglês. |

`percentOff` aparece em **410 componentes** do dump AFC, todos em
`resources.assets`. O valor no pacote tem o literal `###%` e uma
quebra de linha. É um padrão fora dos marcadores convencionais
procurados no #264. A proposta é `###%\nDE DESCONTO`, mantendo ambos.
Antes de aplicar, confira se a substituição do número e a segunda
linha funcionam com o texto mais longo. Não altera o valor do desconto,
nem implica que compras sejam parte do cliente offline.

As categorias são recomendações editoriais. Nenhum texto do jogo
foi alterado. Unity/Android e o restante da #97 não foram validados.

## Reproduzir

```sh
python tools/verify_afc_pt_editorial_triage.py
python -m unittest discover -s tools -p 'test_verify_afc_pt_editorial_triage.py'
```
